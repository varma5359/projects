from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from src.cohort_analysis import calculate_cohort_retention
from src.customer_facts import build_customer_month_facts
from src.customer_value import estimate_customer_value, summarize


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Compare contribution scenarios and chart retention with censored cells blank."""
    customers = tables["customers"].copy()
    customers.attrs["last_month"] = pd.Period(config["close"], freq="M") - 1
    facts = build_customer_month_facts(
        customers,
        tables["subscriptions"],
        tables["billing_events"],
        tables["product_usage"],
    )
    retention = calculate_cohort_retention(facts)
    scenarios = {
        "base": {},
        "high_cost": {"cost": 0.45},
        "no_refunds": {"ignore_refunds": 1},
        "short": {"months": 2},
        "paid": {"require_payment": True},
    }
    segments = []
    for name, changes in scenarios.items():
        assumptions = {"months": 3, "cost": config["cost"], **changes}
        values = estimate_customer_value(facts, assumptions)
        if name == "base":
            primary = values
        segments.append(summarize(values, config["min_segment"]).assign(scenario=name))
    retention.pivot(index="age", columns="cohort", values="retention").plot(
        marker="o", ylabel="Share of original signups paying", ylim=(0, 1.05)
    )
    plt.tight_layout()
    plt.savefig(folder / "retention.png")
    plt.close()
    return dict(
        customer_month=facts,
        retention=retention,
        observed=primary,
        segments=pd.concat(segments),
    )


def publish(root: Path, batch: str, tables: dict, results: dict) -> None:
    """Keep accepted source tables separate from derived analytical results."""
    for directory, frames in [
        (root / "data/processed" / batch, tables),
        (root / "outputs" / batch, results),
    ]:
        directory.mkdir(parents=True, exist_ok=True)
        for name, frame in frames.items():
            frame.to_csv(directory / f"{name}.csv", index=False, float_format="%.10g")
