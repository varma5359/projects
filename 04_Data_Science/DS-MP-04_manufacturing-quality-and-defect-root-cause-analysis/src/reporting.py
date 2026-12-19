from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

from src.quality_metrics import build_quality_fact_tables, calculate_quality_metrics
from src.validation import reconcile_production_metrics


def summarize(facts: dict, config: dict, folder: Path) -> dict:
    """Compare run-level paired measurement means and report Pareto shares."""
    units = facts["units"]
    defects = units[units.defect_flag == 1]
    charts = []
    for field in ["product_id", "line_id", "machine_id", "shift_id"]:
        counts = (
            defects.groupby([field, "defect_code"])
            .size()
            .rename("events")
            .reset_index()
        )
        counts["inspected"] = counts[field].map(units[field].value_counts())
        counts = counts.sort_values("events", ascending=False)
        counts["cumulative_share"] = counts.groupby(
            field
        ).events.cumsum() / counts.groupby(field).events.transform("sum")
        charts.append(counts.rename(columns={field: "level"}).assign(dimension=field))
    rows = []
    for col in ["measurement_a", "measurement_b"]:
        pairs = (
            units.groupby(["run_id", "defect_flag"])[col]
            .mean()
            .unstack()
            .reindex(columns=[0, 1])
        )
        delta = (pairs[1] - pairs[0]).dropna()
        size = units.groupby("run_id").size()
        delta = delta[size.reindex(delta.index) >= config["min_units"]]
        row = dict(measure=col, runs=len(delta))
        if len(delta) >= 3 and delta.std() > 0:
            low, high = stats.t.interval(
                0.95, len(delta) - 1, loc=delta.mean(), scale=delta.sem()
            )
            row.update(
                difference=delta.mean(),
                low=low,
                high=high,
                p=stats.ttest_1samp(delta, 0).pvalue,
            )
        rows.append(row)
    run = facts["runs"]
    trend = run.groupby(["production_timestamp", "line_id"]).defects.sum().unstack()
    fig, axes = plt.subplots(2, 1, figsize=(9, 6))
    trend.plot(ax=axes[0], ylabel="First defects per shift")
    units.boxplot(column="measurement_a", by="defect_flag", ax=axes[1])
    fig.suptitle("")
    fig.tight_layout()
    fig.savefig(folder / "variation.png")
    plt.close(fig)
    outage = (
        run.groupby(["outage", "unknown_window"])
        .agg(
            runs=("run_id", "size"), defects=("defects", "sum"), n=("inspected", "sum")
        )
        .reset_index()
    )
    trend.reset_index().to_csv(folder / "shift_trend.csv", index=False)
    return dict(
        **facts,
        metrics=calculate_quality_metrics(facts),
        pareto=pd.concat(charts),
        contrast=pd.DataFrame(rows),
        outages=outage,
    )


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Check unit coverage before aggregating independent facts."""
    facts = build_quality_fact_tables(
        tables["production_runs"],
        tables["inspection_events"],
        tables["sensor_readings"],
    )
    reconcile_production_metrics(facts)
    return summarize(facts, config, folder)


def publish(root: Path, batch: str, tables: dict, results: dict) -> None:
    """Keep accepted source tables separate from derived analytical results."""
    for directory, frames in [
        (root / "data/processed" / batch, tables),
        (root / "outputs" / batch, results),
    ]:
        directory.mkdir(parents=True, exist_ok=True)
        for name, frame in frames.items():
            frame.to_csv(directory / f"{name}.csv", index=False, float_format="%.10g")
