from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy import stats


def build_quality_fact_tables(runs: pd.DataFrame, inspections: pd.DataFrame,
                             readings: pd.DataFrame) -> dict:
    """Choose first inspection per unit. Aggregate sensors before joining runs."""
    units = inspections.sort_values(["inspection_timestamp","inspection_id"]).drop_duplicates(
        ["run_id","unit_id"])
    labels = ["line_id","shift_id","machine_id","product_id"]
    units = units.drop(columns=labels,errors="ignore").merge(runs[["run_id",*labels]],validate="m:1")
    windows = readings.assign(hour=readings.event_timestamp.dt.floor("h")).groupby(
        ["machine_id","hour"]).agg(samples=("temperature_c","count"),
        average=("temperature_c","mean"),extremes=("outlier","sum")).reset_index()
    counts = units.groupby("run_id").agg(inspected=("unit_id","size"), defects=("defect_flag","sum"),
        late_units=("late","sum"),missing_measurements=("measurement_a",lambda s:s.isna().sum()))
    run = runs.join(counts,on="run_id",validate="1:1").assign(hour=runs.production_timestamp.dt.floor("h"))
    run = run.merge(windows,how="left",on=["machine_id","hour"],validate="1:1")
    run["outage"] = run.samples.eq(0)
    run["unknown_window"] = run.samples.isna()
    return dict(runs=run,units=units,windows=windows)


def reconcile_production_metrics(fact_tables: dict) -> None:
    """Fail publication on missing unit events or inflated run totals."""
    r = fact_tables["runs"]
    if (r.run_id.duplicated().any() or r.units_inspected.ne(r.inspected).any()
            or r.units_passed_first_time.ne(r.inspected-r.defects).any()):
        raise ValueError("First inspection counts disagree with production")


def calculate_quality_metrics(fact_tables: dict) -> pd.DataFrame:
    """Pool numerators and denominators across runs before computing line rates."""
    r = fact_tables["runs"]
    totals = r.groupby("line_id")[["inspected","units_started","units_passed_first_time",
        "defects","units_reworked","units_scrapped","late_units"]].sum()
    n = totals.inspected.replace(0,np.nan)
    return totals.assign(yield_rate=totals.units_passed_first_time/n,defect_rate=totals.defects/n,
        rework_rate=totals.units_reworked/n,scrap_rate=totals.units_scrapped/totals.units_started.replace(0,np.nan)
        ).reset_index()


def summarize(facts: dict, config: dict, folder: Path) -> dict:
    """Compare run-level paired measurement means and report Pareto shares."""
    units = facts["units"]
    defects = units[units.defect_flag==1]
    charts = []
    for field in ["product_id","line_id","machine_id","shift_id"]:
        counts = defects.groupby([field,"defect_code"]).size().rename("events").reset_index()
        counts["inspected"] = counts[field].map(units[field].value_counts())
        counts = counts.sort_values("events",ascending=False)
        counts["cumulative_share"] = counts.groupby(field).events.cumsum()/counts.groupby(field).events.transform("sum")
        charts.append(counts.rename(columns={field:"level"}).assign(dimension=field))
    rows = []
    for col in ["measurement_a","measurement_b"]:
        pairs = units.groupby(["run_id","defect_flag"])[col].mean().unstack().reindex(columns=[0,1])
        delta = (pairs[1]-pairs[0]).dropna()
        size = units.groupby("run_id").size()
        delta = delta[size.reindex(delta.index)>=config["min_units"]]
        row = dict(measure=col,runs=len(delta))
        if len(delta)>=3 and delta.std()>0:
            low,high = stats.t.interval(.95,len(delta)-1,loc=delta.mean(),scale=delta.sem())
            row.update(difference=delta.mean(),low=low,high=high,p=stats.ttest_1samp(delta,0).pvalue)
        rows.append(row)
    run = facts["runs"]
    trend = run.groupby(["production_timestamp","line_id"]).defects.sum().unstack()
    fig,axes = plt.subplots(2,1,figsize=(9,6))
    trend.plot(ax=axes[0],ylabel="First defects per shift")
    units.boxplot(column="measurement_a",by="defect_flag",ax=axes[1])
    fig.suptitle("")
    fig.tight_layout()
    fig.savefig(folder/"variation.png")
    plt.close(fig)
    outage = run.groupby(["outage","unknown_window"]).agg(runs=("run_id","size"),
             defects=("defects","sum"),n=("inspected","sum")).reset_index()
    return dict(**facts,metrics=calculate_quality_metrics(facts),pareto=pd.concat(charts),
                contrast=pd.DataFrame(rows),outages=outage)
