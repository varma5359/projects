import numpy as np
import pandas as pd
from scipy import stats


def compare_promotion_groups(df, group_cols):
    """Estimate within-product/season contrasts, averaging pairs within store."""
    results = []
    for group, part in df.groupby(group_cols):
        for metric in ["units", "margin"]:
            pairs = part.groupby(["store_id", "product_id", "season", "promoted"])[
                metric
            ].mean()
            both = pairs.unstack().reindex(columns=[False, True]).dropna()
            delta = (both[True] - both[False]).groupby(level=0).mean()
            n = len(delta)
            low = high = p = np.nan
            if n >= 3 and delta.std() > 0:
                low, high = stats.t.interval(
                    0.95, n - 1, loc=delta.mean(), scale=delta.sem()
                )
                p = stats.ttest_1samp(delta, 0).pvalue
            results.append(
                dict(
                    zip(group_cols, group),
                    metric=metric,
                    days=len(part),
                    exposed=part.promoted.sum(),
                    pairs=len(both),
                    stores=n,
                    difference=delta.mean(),
                    low=low,
                    high=high,
                    p=p,
                    skew=delta.skew(),
                    test="store paired t" if n >= 3 else "insufficient",
                )
            )
    return pd.DataFrame(results)


def build_category_summary(df):
    """Report denominators, mean units and ratio of totals by segment."""
    out = (
        df.groupby(["category", "channel", "promoted"])
        .agg(
            days=("date", "size"),
            mean_units=("units", "mean"),
            net=("net_sales", "sum"),
            margin=("margin", "sum"),
        )
        .reset_index()
    )
    return out.assign(margin_rate=out.margin / out.net.replace(0, np.nan))
