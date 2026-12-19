import numpy as np
import pandas as pd


def build_quality_fact_tables(
    runs: pd.DataFrame, inspections: pd.DataFrame, readings: pd.DataFrame
) -> dict:
    """Choose first inspection per unit. Aggregate sensors before joining runs."""
    if runs.run_id.duplicated().any() or not inspections.run_id.isin(runs.run_id).all():
        raise ValueError("Missing or ambiguous run identity")
    units = inspections.sort_values(
        ["inspection_timestamp", "inspection_id"]
    ).drop_duplicates(["run_id", "unit_id"])
    labels = ["line_id", "shift_id", "machine_id", "product_id"]
    units = units.drop(columns=labels, errors="ignore").merge(
        runs[["run_id", *labels]], validate="m:1"
    )
    windows = (
        readings.assign(hour=readings.event_timestamp.dt.floor("h"))
        .groupby(["machine_id", "hour"])
        .agg(
            samples=("temperature_c", "count"),
            average=("temperature_c", "mean"),
            extremes=("outlier", "sum"),
        )
        .reset_index()
    )
    counts = units.groupby("run_id").agg(
        inspected=("unit_id", "size"),
        defects=("defect_flag", "sum"),
        late_units=("late", "sum"),
        missing_measurements=("measurement_a", lambda s: s.isna().sum()),
    )
    run = runs.join(counts, on="run_id", validate="1:1").assign(
        hour=runs.production_timestamp.dt.floor("h")
    )
    run = run.merge(windows, how="left", on=["machine_id", "hour"], validate="1:1")
    run["outage"] = run.samples.eq(0)
    run["unknown_window"] = run.samples.isna()
    return dict(runs=run, units=units, windows=windows)


def calculate_quality_metrics(fact_tables: dict) -> pd.DataFrame:
    """Pool numerators and denominators across runs before computing line rates."""
    r = fact_tables["runs"]
    totals = r.groupby("line_id")[
        [
            "inspected",
            "units_started",
            "units_passed_first_time",
            "defects",
            "units_reworked",
            "units_scrapped",
            "late_units",
        ]
    ].sum()
    n = totals.inspected.replace(0, np.nan)
    return totals.assign(
        yield_rate=totals.units_passed_first_time / n,
        defect_rate=totals.defects / n,
        rework_rate=totals.units_reworked / n,
        scrap_rate=totals.units_scrapped / totals.units_started.replace(0, np.nan),
    ).reset_index()
