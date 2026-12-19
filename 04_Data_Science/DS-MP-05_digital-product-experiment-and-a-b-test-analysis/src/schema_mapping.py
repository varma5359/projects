import json
import re
from pathlib import Path

import pandas as pd


def normalize_column_names(df: pd.DataFrame, column_mapping: dict) -> pd.DataFrame:
    """Canonicalize case and punctuation. Never resolve collisions by position."""
    names = [re.sub(r"[^a-z0-9]+", "_", c.strip().lower()).strip("_") for c in df]
    names = [column_mapping.get(c, c) for c in names]
    if len(set(names)) != len(names) or "" in names:
        raise ValueError(f"Ambiguous headers: {names}")
    return df.set_axis(names, axis=1)


def normalize_customer_schema(
    df: pd.DataFrame, source_name: str, config: dict
) -> pd.DataFrame:
    """Apply aliases for the selected feed only."""
    return normalize_column_names(df, config["tables"][source_name].get("aliases", {}))


def validate_schema(df: pd.DataFrame, schema_config: dict) -> dict:
    """Report missing and additional columns separately."""
    required = set(schema_config["fields"])
    return {"missing": sorted(required - set(df)), "extra": sorted(set(df) - required)}


def flag(df: pd.DataFrame, mask: pd.Series, reason: str) -> None:
    """Accumulate all row-level quarantine reasons."""
    df.loc[mask.fillna(False), "reason"] += reason + "|"


def load_config(config_path: Path) -> dict:
    """Read the source contracts and rules in dependency order."""
    root = Path(config_path)
    config = json.loads((root / "cleaning_rules/events.json").read_text())
    config.update(json.loads((root / "metric_rules/value.json").read_text()))
    config["tables"] = {}
    for name in config["sources"]:
        spec = json.loads((root / "schemas" / f"{name}.json").read_text())
        mapping = root / "source_mappings" / f"{name}.json"
        if mapping.exists():
            spec["aliases"] = json.loads(mapping.read_text())
        required = set(spec["fields"])
        if (
            not set(spec["key"]) <= required
            or not set(spec.get("aliases", {}).values()) <= required
        ):
            raise ValueError(f"Invalid key or alias in {name}")
        config["tables"][name] = spec
    return config
