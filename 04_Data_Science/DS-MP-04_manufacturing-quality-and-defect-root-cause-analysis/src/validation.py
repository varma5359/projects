import pandas as pd

from src.cleaning import clean_inspection_events, clean_sensor_readings
from src.schema_mapping import flag, validate_schema


def validate_production_schema(df: pd.DataFrame, schema_config: dict) -> dict:
    """Check headers and report domain violations against a feed specification."""
    report = validate_schema(df, schema_config)
    report["invalid"] = {}
    for col, values in schema_config.get("allowed", {}).items():
        if col in df:
            report["invalid"][col] = int((~df[col].isin(values)).sum())
    for col in schema_config.get("numbers", []):
        if col in df:
            report["invalid"][col] = int(
                (df[col].notna() & pd.to_numeric(df[col], errors="coerce").isna()).sum()
            )
    return report


def check_times(d: pd.DataFrame, col: str, config: dict) -> None:
    """Window by UTC event time. Late arrivals restate the original window."""
    flag(
        d,
        ~d[col].between(
            pd.Timestamp(config["start"], tz="UTC"),
            pd.Timestamp(config["end"], tz="UTC"),
            inclusive="left",
        ),
        "outside period",
    )
    if "received_at" in d:
        lag = d.received_at - d[col]
        flag(d, lag < pd.Timedelta(0), "negative delay")
        d["late"] = lag > pd.Timedelta(hours=config["delay_hours"])


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Validate reference ownership, component balances and chronology."""
    keys = ["machine_id", "line_id", "product_id"]
    if name == "reference_data":
        flag(d, d.valid_min >= d.valid_max, "reference range")
        return d
    ref = tables["reference_data"]
    if name == "production_runs":
        check_times(d, "production_timestamp", config)
        owned = pd.MultiIndex.from_frame(d[keys]).isin(
            pd.MultiIndex.from_frame(ref[keys])
        )
        flag(d, pd.Series(~owned, index=d.index), "unknown equipment combination")
        flag(
            d,
            d.filter(regex="^units_").lt(0).any(axis=1)
            | (d.units_inspected > d.units_started)
            | (
                d.units_passed_first_time + d.units_reworked + d.units_scrapped
                != d.units_inspected
            ),
            "production balance",
        )
    if name == "inspection_events":
        check_times(d, "inspection_timestamp", config)
        runs = tables["production_runs"][["run_id", "production_timestamp", *keys]]
        d = d.merge(runs, on="run_id", how="left", validate="m:1")
        flag(d, d.machine_id.isna(), "unknown run")
        age = d.inspection_timestamp - d.production_timestamp
        flag(
            d,
            ~age.between(pd.Timedelta(0), pd.Timedelta(hours=12), inclusive="left"),
            "outside shift",
        )
        codes = keys + ["defect_code"]
        valid = pd.MultiIndex.from_frame(d[codes]).isin(
            pd.MultiIndex.from_frame(ref[codes])
        )
        flag(d, pd.Series(~valid, index=d.index), "unregistered defect")
        d = clean_inspection_events(d, config)
    if name == "sensor_readings":
        check_times(d, "event_timestamp", config)
        limits = ref[["machine_id", "valid_min", "valid_max"]].drop_duplicates()
        d = d.merge(limits, on="machine_id", how="left", validate="m:1")
        flag(d, d.valid_min.isna(), "missing machine limits")
        d = clean_sensor_readings(d, config)
    return d


def reconcile_production_metrics(fact_tables: dict) -> None:
    """Fail publication on missing unit events or inflated run totals."""
    r = fact_tables["runs"]
    if (
        r.run_id.duplicated().any()
        or r.units_inspected.ne(r.inspected).any()
        or r.units_passed_first_time.ne(r.inspected - r.defects).any()
    ):
        raise ValueError("First inspection counts disagree with production")
