from pathlib import Path
import numpy as np
import pandas as pd
from .intake import execute, flag, validate_schema
from .quality import build_quality_fact_tables, reconcile_production_metrics, summarize


def validate_production_schema(df: pd.DataFrame, schema_config: dict) -> dict:
    """Check headers and report domain violations against a feed specification."""
    report = validate_schema(df,schema_config)
    report["invalid"] = {}
    for col, values in schema_config.get("allowed",{}).items():
        if col in df:
            report["invalid"][col] = int((~df[col].isin(values)).sum())
    for col in schema_config.get("numbers",[]):
        if col in df:
            report["invalid"][col] = int((df[col].notna() & pd.to_numeric(df[col],errors="coerce").isna()).sum())
    return report


def normalize_measurement_units(df: pd.DataFrame, unit_config: dict) -> pd.DataFrame:
    """Apply registered scale and offset without modifying the source reading."""
    d = df.copy()
    d["temperature_c"] = np.nan
    for unit,(scale,offset) in unit_config.items():
        mask = d.unit.eq(unit)
        d.loc[mask,"temperature_c"] = d.loc[mask,"reading_value"]*scale+offset
    flag(d,~d.unit.isin(unit_config),"unknown unit")
    return d


def clean_sensor_readings(df: pd.DataFrame, range_config: dict) -> pd.DataFrame:
    """Retain extreme readings and distinguish observed from unavailable samples."""
    d = normalize_measurement_units(df,range_config["units"])
    d["outlier"] = d.temperature_c.notna() & ~d.temperature_c.between(d.valid_min,d.valid_max)
    d["missing_reading"] = d.temperature_c.isna()
    return d


def clean_inspection_events(df: pd.DataFrame, cleaning_config: dict) -> pd.DataFrame:
    """Keep measurement gaps and audit inconsistent outcomes."""
    d = df.copy()
    flag(d,d.defect_flag.eq(0) != d.defect_code.eq("OK"),"flag and code disagree")
    d["missing_measurement"] = d[["measurement_a","measurement_b"]].isna().any(axis=1)
    return d


def check_times(d: pd.DataFrame, col: str, config: dict) -> None:
    """Window by UTC event time. Late arrivals restate the original window."""
    flag(d,~d[col].between(pd.Timestamp(config["start"],tz="UTC"),
                           pd.Timestamp(config["end"],tz="UTC"),inclusive="left"),"outside period")
    if "received_at" in d:
        lag = d.received_at-d[col]
        flag(d,lag<pd.Timedelta(0),"negative delay")
        d["late"] = lag>pd.Timedelta(hours=config["delay_hours"])


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Validate reference ownership, component balances and chronology."""
    keys = ["machine_id","line_id","product_id"]
    if name=="reference_data":
        flag(d,d.valid_min>=d.valid_max,"reference range")
        return d
    ref = tables["reference_data"]
    if name=="production_runs":
        check_times(d,"production_timestamp",config)
        owned = pd.MultiIndex.from_frame(d[keys]).isin(pd.MultiIndex.from_frame(ref[keys]))
        flag(d,pd.Series(~owned,index=d.index),"unknown equipment combination")
        flag(d,d.filter(regex="^units_").lt(0).any(axis=1) |
             (d.units_inspected>d.units_started) |
             (d.units_passed_first_time+d.units_reworked+d.units_scrapped!=d.units_inspected),
             "production balance")
    if name=="inspection_events":
        check_times(d,"inspection_timestamp",config)
        runs = tables["production_runs"][["run_id","production_timestamp",*keys]]
        d = d.merge(runs,on="run_id",how="left",validate="m:1")
        flag(d,d.machine_id.isna(),"unknown run")
        age = d.inspection_timestamp-d.production_timestamp
        flag(d,~age.between(pd.Timedelta(0),pd.Timedelta(hours=12),inclusive="left"),"outside shift")
        codes = keys+["defect_code"]
        valid = pd.MultiIndex.from_frame(d[codes]).isin(pd.MultiIndex.from_frame(ref[codes]))
        flag(d,pd.Series(~valid,index=d.index),"unregistered defect")
        d = clean_inspection_events(d,config)
    if name=="sensor_readings":
        check_times(d,"event_timestamp",config)
        limits = ref[["machine_id","valid_min","valid_max"]].drop_duplicates()
        d = d.merge(limits,on="machine_id",how="left",validate="m:1")
        flag(d,d.valid_min.isna(),"missing machine limits")
        d = clean_sensor_readings(d,config)
    return d


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Check unit coverage before aggregating independent facts."""
    facts = build_quality_fact_tables(tables["production_runs"],tables["inspection_events"],
                                      tables["sensor_readings"])
    reconcile_production_metrics(facts)
    return summarize(facts,config,folder)


def run_quality_pipeline(data_dir: Path, config_path: Path, output_dir: Path) -> dict:
    """Rebuild one immutable plant snapshot."""
    return execute(data_dir,config_path,output_dir,validate,analyze)
