import csv
import hashlib
import json
import logging
import re
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd


def digest(path: Path) -> str:
    """Identify a source by its bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def discover_customer_data_sources(data_dir: Path, config: dict) -> list:
    """Inventory the configured snapshot and record source arrival proxies."""
    files = []
    for name in config["tables"]:
        path = Path(data_dir)/f"{name}.csv"
        files.append(dict(source=name, file=path.name, sha256=digest(path),
                          arrival=datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat()))
    return files


def load_source_file(file_path: Path, source_config: dict) -> pd.DataFrame:
    """Reject ragged CSVs and repeated headers before pandas can repair them."""
    sep = source_config.get("separator", ",")
    with open(file_path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter=sep, strict=True)
        header = next(reader, [])
        if not header or len(set(header)) != len(header):
            raise ValueError(f"{file_path}: empty or repeated header")
        for n, row in enumerate(reader, 2):
            if len(row) != len(header):
                raise ValueError(f"{file_path}: malformed row {n}")
    frame = pd.read_csv(file_path, sep=sep, dtype="string", keep_default_na=False)
    if frame.empty:
        raise ValueError(f"{file_path}: no rows")
    return frame


def normalize_column_names(df: pd.DataFrame, column_mapping: dict) -> pd.DataFrame:
    """Canonicalize case and punctuation. Never resolve collisions by position."""
    names = [re.sub(r"[^a-z0-9]+", "_", c.strip().lower()).strip("_") for c in df]
    names = [column_mapping.get(c,c) for c in names]
    if len(set(names)) != len(names) or "" in names:
        raise ValueError(f"Ambiguous headers: {names}")
    return df.set_axis(names, axis=1)


def profile_customer_dataset(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    """Profile every source field, including unrecognized optional additions."""
    rows = []
    for col, values in df.items():
        clean = values.dropna()
        numeric = pd.to_numeric(clean, errors="coerce")
        numbers = len(clean)>0 and numeric.notna().all()
        observed = numeric if numbers else clean
        rows.append(dict(source=dataset_name, field=col, rows=len(df), columns=len(df.columns),
            inferred="numeric" if numbers else "text", nulls=values.isna().sum(),
            null_pct=values.isna().mean()*100, distinct=clean.nunique(),
            repeated=clean.duplicated().sum(), minimum=observed.min(), maximum=observed.max(),
            median=numeric.median() if numbers else None,
            p95=numeric.quantile(.95) if numbers else None))
    return pd.DataFrame(rows).set_index("field")


def validate_schema(df: pd.DataFrame, schema_config: dict) -> dict:
    """Report missing and additional columns separately."""
    required = set(schema_config["fields"])
    return {"missing": sorted(required-set(df)), "extra": sorted(set(df)-required)}


def flag(df: pd.DataFrame, mask: pd.Series, reason: str) -> None:
    """Accumulate all row-level quarantine reasons."""
    df.loc[mask.fillna(False), "reason"] += reason + "|"


def quarantine_customer_records(df: pd.DataFrame, validation_results: pd.Series) -> tuple:
    """Partition rows without losing raw payload or audit keys."""
    bad = validation_results.ne("")
    return df.loc[~bad].copy(), df.loc[bad].copy()


def reconcile_pipeline_run(run_metadata: dict, input_df: pd.DataFrame,
                           valid_df: pd.DataFrame, rejected_df: pd.DataFrame) -> dict:
    """Require exact partition and unique accepted keys."""
    counts = dict(source=run_metadata["source"], input=len(input_df), accepted=len(valid_df),
                  rejected=len(rejected_df), duplicates=run_metadata["duplicates"])
    if len(input_df) != len(valid_df)+len(rejected_df)+counts["duplicates"]:
        raise ValueError(f"Unbalanced partition {counts}")
    if valid_df.empty or valid_df.duplicated(run_metadata["key"]).any():
        raise ValueError(f"No valid rows or nonunique key: {counts}")
    return counts


def parse_fields(frame: pd.DataFrame, spec: dict, config: dict, profile: pd.DataFrame) -> None:
    """Convert only contracted fields, preserving unknowns and flagging failed parses."""
    for col in spec["fields"]:
        raw = frame[col]
        if col in spec.get("dates", []):
            parsed = pd.Series(pd.NaT, index=frame.index, dtype="datetime64[ns, UTC]")
            for fmt in config["formats"]:
                parsed = parsed.fillna(pd.to_datetime(raw, format=fmt, utc=True, errors="coerce"))
            frame[col] = parsed
        if col in spec.get("numbers", []):
            text = raw
            if col in spec.get("money", []):
                text = text.str.replace(spec["decimal"], ".", regex=False)
                text = text.where(text.str.fullmatch(r"[+-]?\d+(?:\.\d{1,2})?"))
            frame[col] = pd.to_numeric(text, errors="coerce").astype(float).replace([np.inf,-np.inf],np.nan)
        failed = raw.notna() & frame[col].isna()
        profile.loc[col,"parse_failures"] = failed.sum()
        flag(frame, failed, "parse:"+col)
        if col not in spec.get("nullable", []):
            flag(frame, raw.isna(), "missing:"+col)
        if col in spec.get("allowed", {}):
            invalid = raw.notna() & ~raw.isin(spec["allowed"][col])
            profile.loc[col,"unexpected"] = ",".join(sorted(raw[invalid].unique()))
            flag(frame, invalid, "invalid:"+col)
        if col in spec.get("integers", []):
            flag(frame, frame[col].notna() & frame[col].mod(1).ne(0), "fraction:"+col)


def prepare(raw: pd.DataFrame, name: str, config: dict, batch: str) -> tuple:
    """Profile, validate and mark exact replay versus conflicting identity."""
    spec = config["tables"][name]
    data = normalize_customer_schema(raw,name,config)
    schema = validate_schema(data, spec)
    if schema["missing"]:
        raise ValueError(f"{name}: missing {schema['missing']}")
    mapping = dict(zip(raw.columns, data.columns))
    normalized = data.apply(lambda s: s.str.strip().replace(config["nulls"], pd.NA))
    profile = profile_customer_dataset(normalized,name)
    frame = normalized[spec["fields"]].copy()
    frame["reason"] = ""
    frame["source_file"] = name+".csv"
    frame["batch"] = batch
    frame["row_number"] = np.arange(len(frame))+2
    frame["original"] = [json.dumps(row,sort_keys=True) for row in raw.to_dict("records")]
    parse_fields(frame,spec,config,profile)
    duplicates = raw.duplicated()
    keys = spec["key"]
    conflicts = frame.loc[~duplicates].duplicated(keys, keep=False)
    flag(frame, conflicts.reindex(frame.index,fill_value=False), "conflicting key")
    return frame.loc[~duplicates].copy(), frame[duplicates], profile.reset_index(), mapping


def execute(data_dir: Path, config_path: Path, output_dir: Path, domain, analyze) -> dict:
    """Run one snapshot. Only complete batches receive a success manifest."""
    config = json.loads(Path(config_path).read_text())
    if not config["formats"] or not config["tables"] or not config["version"]:
        raise ValueError("Check formats, contract and version")
    files = discover_customer_data_sources(data_dir,config)
    identity = digest(Path(config_path)) + "".join(f["sha256"] for f in files)
    batch = hashlib.sha256(identity.encode()).hexdigest()[:12]
    root = Path(output_dir)
    folder = root / batch
    folder.mkdir(parents=True,exist_ok=True)
    manifest = dict(batch=batch, version=config["version"], config_hash=digest(Path(config_path)),
                    sources=files, status="running", steps=[])
    status = folder/"manifest.json"
    previous = root/"accepted_schema.json"
    baseline = json.loads(previous.read_text()) if previous.exists() else {}
    schemas, tables, counts, profiles, rejected, repeats = {}, {}, [], [], [], []
    try:
        for name,spec in config["tables"].items():
            raw = load_source_file(Path(data_dir)/f"{name}.csv",spec)
            frame, replay, profile, mapping = prepare(raw,name,config,batch)
            profiles.append(profile)
            repeats.append(replay)
            schemas[name] = mapping
            clean = domain(name,frame,tables,config)
            valid,bad = quarantine_customer_records(clean,clean.reason)
            rejected.append(bad)
            meta = dict(source=name, key=spec["key"],duplicates=len(replay))
            count = reconcile_pipeline_run(meta,raw,valid,bad)
            counts.append(count)
            manifest["steps"].append(count)
            tables[name] = valid
        pd.concat([p.astype(object) for p in profiles]).to_csv(folder/"profile.csv",index=False)
        pd.concat(rejected).to_csv(folder/"quarantine.csv",index=False)
        pd.concat(repeats).to_csv(folder/"duplicates.csv",index=False)
        pd.DataFrame(counts).to_csv(folder/"reconciliation.csv",index=False)
        diff = folder/"schema.json"
        if not diff.exists():
            diff.write_text(json.dumps(dict(old=baseline,new=schemas,
                review_required=schemas!=baseline),indent=2))
        results = analyze(tables, config, folder)
        for name,frame in {**tables,**results}.items():
            frame.to_csv(folder/f"{name}.csv",index=False,float_format="%.10g")
        previous.write_text(json.dumps(schemas,indent=2))
        manifest["status"] = "accepted"
        return dict(path=folder, results=results, tables=tables, manifest=manifest)
    except Exception as error:
        manifest.update(status="failed",error=str(error))
        logging.error("Batch %s stopped: %s",batch,error)
        raise
    finally:
        status.write_text(json.dumps(manifest,indent=2))
        (folder/"run.jsonl").write_text("\n".join(json.dumps(x) for x in
            [*counts,dict(batch=batch,status=manifest["status"])])+"\n")


def normalize_customer_schema(df: pd.DataFrame, source_name: str, config: dict) -> pd.DataFrame:
    """Apply aliases for the selected feed only."""
    return normalize_column_names(df,config['tables'][source_name].get('aliases',{}))
