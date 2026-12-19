import pandas as pd
from scipy import stats


def estimate_customer_value(
    customer_month_df: pd.DataFrame, assumptions: dict
) -> pd.DataFrame:
    """Sum fixed-window observed contribution among mature customers only."""
    window = assumptions["months"]
    if window < 1 or customer_month_df.duplicated(["customer_id", "age"]).any():
        raise ValueError("Expected a positive window and unique monthly observations")
    d = customer_month_df[customer_month_df.age < window]
    out = (
        d.groupby(["customer_id", "acquisition_channel"])
        .agg(
            observed=("age", "nunique"),
            paid_months=("payer", "sum"),
            net=("net", "sum"),
            gross=("gross", "sum"),
            refunds=("refunds", "sum"),
        )
        .reset_index()
    )
    out = out[out.observed == window].copy()
    if assumptions.get("require_payment"):
        out = out[out.paid_months > 0].copy()
    out["value"] = (
        out.net
        - assumptions["cost"] * out.gross
        + out.refunds * assumptions.get("ignore_refunds", 0)
    )
    out["repeat"] = out.paid_months >= 2
    return out


def summarize(values: pd.DataFrame, minimum: int) -> pd.DataFrame:
    """Customer-level mean t intervals and independent-channel Welch contrast."""
    rows = []
    samples = []
    for key, part in values.groupby("acquisition_channel"):
        x = part.value
        if len(x) < minimum:
            continue
        samples.append(x)
        half = stats.t.ppf(0.975, len(x) - 1) * x.sem()
        rows.append(
            dict(
                channel=key,
                n=len(x),
                mean=x.mean(),
                low=x.mean() - half,
                high=x.mean() + half,
                median_net=part.net.median(),
                p90_net=part.net.quantile(0.9),
                repeat=part.repeat.mean(),
            )
        )
    if len(samples) == 2:
        x, y = samples
        ci = stats.ttest_ind(x, y, equal_var=False).confidence_interval()
        rows.append(
            dict(
                channel="Organic minus Partner",
                n=len(x) + len(y),
                mean=x.mean() - y.mean(),
                low=ci.low,
                high=ci.high,
            )
        )
    return pd.DataFrame(rows)
