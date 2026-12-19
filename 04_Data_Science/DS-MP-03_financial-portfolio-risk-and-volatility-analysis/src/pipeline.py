import hashlib
import json
import logging
from pathlib import Path

import numpy as np
import pandas as pd

from src.cleaning import parse_fields
from src.ingestion import discover_input_files, load_source_file
from src.profiling import profile_dataset
from src.reconciliation import reconcile_pipeline_run, split_valid_and_quarantined
from src.reporting import analyze, publish
from src.schema import load_config, normalize_column_names, validate_schema
from src.validation import validate


def prepare(raw: pd.DataFrame, name: str, config: dict, batch: str) -> tuple:
    """Profile, validate and mark exact replay versus conflicting identity."""
    spec = config["tables"][name]
    data = normalize_column_names(raw, spec.get("aliases", {}))
    schema = validate_schema(data, spec)
    if schema["missing"]:
        raise ValueError(f"{name}: missing {schema['missing']}")
    mapping = dict(zip(raw.columns, data.columns))
    normalized = data.apply(lambda s: s.str.strip().replace(config["nulls"], pd.NA))
    profile = profile_dataset(normalized, name)
    frame = normalized[spec["fields"]].copy()
    frame["reason"] = ""
    frame["source_file"] = name + ".csv"
    frame["batch"] = batch
    frame["row_number"] = np.arange(len(frame)) + 2
    frame["original"] = [
        json.dumps(row, sort_keys=True) for row in raw.to_dict("records")
    ]
    parse_fields(frame, spec, config, profile)
    duplicates = raw.duplicated()
    keys = spec["key"]
    conflicts = frame.loc[~duplicates].duplicated(keys, keep=False)
    if (conflicts & frame.loc[~duplicates, keys].notna().all(axis=1)).any():
        raise ValueError(f"{name}: conflicting key {keys}")
    return (
        frame.loc[~duplicates].copy(),
        frame[duplicates],
        profile.reset_index(),
        mapping,
    )


def execute(
    data_dir: Path, config_path: Path, output_dir: Path, domain, analyze
) -> dict:
    """Run one snapshot. Only complete batches receive a success manifest."""
    config = load_config(config_path)
    config_hash = hashlib.sha256(
        json.dumps(config, sort_keys=True).encode()
    ).hexdigest()
    if not config["formats"] or not config["tables"] or not config["version"]:
        raise ValueError("Check formats, contract and version")
    files = discover_input_files(data_dir, config)
    identity = config_hash + "".join(f["sha256"] for f in files)
    batch = hashlib.sha256(identity.encode()).hexdigest()[:12]
    root = Path(output_dir)
    folder = root / "reports" / batch
    quarantine = root / "data/quarantine" / batch
    logs = root / "logs" / batch
    for target in [quarantine, logs]:
        target.mkdir(parents=True, exist_ok=True)
    folder.mkdir(parents=True, exist_ok=True)
    manifest = dict(
        batch=batch,
        version=config["version"],
        config_hash=config_hash,
        sources=files,
        status="running",
        steps=[],
    )
    status = logs / "manifest.json"
    previous = root / "logs" / "accepted_schema.json"
    baseline = json.loads(previous.read_text()) if previous.exists() else {}
    schemas, tables, counts, profiles, rejected, repeats = {}, {}, [], [], [], []
    try:
        for name, spec in config["tables"].items():
            raw = load_source_file(Path(data_dir) / f"{name}.csv", spec)
            frame, replay, profile, mapping = prepare(raw, name, config, batch)
            manifest.setdefault("transformations", []).append(
                dict(
                    source=name,
                    loaded=len(raw),
                    normalized=len(raw),
                    after_exact_replays=len(frame),
                    replays=len(replay),
                )
            )
            profiles.append(profile)
            repeats.append(replay)
            schemas[name] = mapping
            clean = domain(name, frame, tables, config)
            valid, bad = split_valid_and_quarantined(clean, clean.reason)
            rejected.append(bad)
            meta = dict(source=name, key=spec["key"], duplicates=len(replay))
            count = reconcile_pipeline_run(meta, raw, valid, bad)
            counts.append(count)
            manifest["steps"].append(count)
            tables[name] = valid
        pd.concat([p.astype(object) for p in profiles]).to_csv(
            folder / "profile.csv", index=False
        )
        pd.concat(rejected).to_csv(quarantine / "quarantine.csv", index=False)
        pd.concat(repeats).to_csv(quarantine / "duplicates.csv", index=False)
        pd.DataFrame(counts).to_csv(folder / "reconciliation.csv", index=False)
        diff = folder / "schema.json"
        if not diff.exists():
            diff.write_text(
                json.dumps(
                    dict(
                        old=baseline, new=schemas, review_required=schemas != baseline
                    ),
                    indent=2,
                )
            )
        results = analyze(tables, config, folder)
        publish(root, batch, tables, results)
        previous.write_text(json.dumps(schemas, indent=2))
        manifest["status"] = "accepted"
        return dict(
            path=folder,
            quarantine=quarantine,
            results=results,
            tables=tables,
            manifest=manifest,
        )
    except Exception as error:
        manifest.update(status="failed", error=str(error))
        logging.error("Batch %s stopped: %s", batch, error)
        raise
    finally:
        status.write_text(json.dumps(manifest, indent=2))
        (logs / "run.jsonl").write_text(
            "\n".join(
                json.dumps(x)
                for x in [*counts, dict(batch=batch, status=manifest["status"])]
            )
            + "\n"
        )


def run_market_data_pipeline(
    data_dir: Path, config_path: Path, output_dir: Path
) -> dict:
    """Process a complete historical market snapshot."""
    return execute(data_dir, config_path, output_dir, validate, analyze)
