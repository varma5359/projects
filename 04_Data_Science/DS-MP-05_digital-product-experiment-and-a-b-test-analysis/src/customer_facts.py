import numpy as np
import pandas as pd


def month(series: pd.Series) -> pd.Series:
    """Return UTC calendar month labels."""
    return series.dt.tz_convert(None).dt.to_period("M")


def build_customer_month_facts(
    customers: pd.DataFrame,
    subscriptions: pd.DataFrame,
    billing: pd.DataFrame,
    usage: pd.DataFrame,
) -> pd.DataFrame:
    """Generate a complete signup-to-close grid before joining monthly summaries."""
    d = customers[["customer_id", "acquisition_channel", "customer_type"]].copy()
    d["cohort"] = month(customers.signup_timestamp)
    end = customers.attrs.get("last_month")
    if end is None:
        raise ValueError("Set customers.attrs['last_month'] to the last complete month")
    d["month"] = [pd.period_range(c, end, freq="M") for c in d.cohort]
    grid = d.explode("month")
    grid["age"] = grid.month.astype(int) - grid.cohort.astype(int)
    key = ["customer_id", "month"]
    amounts = ["billed", "gross", "reversals", "refunds", "net"]
    b = billing.assign(month=month(billing.event_timestamp)).groupby(key)[amounts].sum()
    u = (
        usage.assign(month=month(usage.event_timestamp))
        .groupby(key)
        .quantity.sum(min_count=1)
    )
    periods = subscriptions.sort_values("start_timestamp").copy()
    periods["month"] = month(periods.start_timestamp)
    periods["reactivated"] = periods.customer_id.duplicated()
    reactivations = periods.groupby(key).reactivated.sum()
    periods["month"] = month(periods.end_timestamp)
    churn = periods.groupby(key).size().rename("cancellations")
    out = grid.join(b, on=key, validate="1:1").join(u, on=key, validate="1:1")
    out = out.join(reactivations, on=key).join(churn, on=key)
    # Complete ledger assumption applies only to absence of accepted events.
    zero = amounts + ["reactivated", "cancellations"]
    out[zero] = out[zero].fillna(0)
    out["payer"] = out.gross > 0
    if out.duplicated(key).any() or not np.allclose(
        out[amounts].sum(), billing[amounts].sum(), rtol=0, atol=0.005
    ):
        raise ValueError("Monthly ledger mismatch")
    return out
