from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats

FIELDS = {
    "sales": "transaction_id date store_id channel product_id units unit_price discount_amount net_sales unit_cost",
    "products": "product_id category brand_tier launch_date active_flag",
    "promotions": "promotion_id product_id store_id channel start_date end_date promotion_type planned_discount_pct",
    "calendar": "date week month quarter holiday_flag season"
}
KEY = ["product_id", "store_id", "channel", "date"]


def load_retail_data(data_dir):
    """Read CSVs and enforce header contracts before any joins."""
    tables = {}
    for name, fields in FIELDS.items():
        df = pd.read_csv(Path(data_dir) / f"{name}.csv")
        missing = set(fields.split()) - set(df)
        if missing:
            raise ValueError(f"{name} missing {missing}")
        tables[name] = df
    return tables


def validate_retail_data(tables):
    """Profile raw tables and count blocking errors. No automatic repairs."""
    rows = []
    for name, df in tables.items():
        key = FIELDS[name].split()[0]
        bad = df.isna().any(axis=1)
        for col in df.filter(regex="date$"):
            bad |= pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce").isna()
        if "channel" in df:
            bad |= ~df.channel.isin(["Store", "Web"]) | ~df.product_id.isin(tables["products"].product_id)
        if name == "sales":
            gross = df.units * df.unit_price
            bad |= (~df.date.isin(tables["calendar"].date) | (df.units < 0) | (df.units % 1 != 0)
                    | (df.unit_price <= 0) | (df.unit_cost < 0) | ~df.discount_amount.between(0, gross)
                    | ~np.isclose(gross - df.discount_amount, df.net_sales, atol=.005, rtol=0))
        if name == "promotions":
            bad |= (df.start_date > df.end_date) | ~df.planned_discount_pct.between(0, 1)
        if name == "products":
            bad |= ~df.active_flag.isin([0, 1])
        rows.append(dict(source=name, rows=len(df), unique=df[key].nunique(),
                         duplicates=df[key].duplicated().sum(), missing=df.isna().sum().sum(),
                         invalid=bad.sum()))
    return pd.DataFrame(rows)


def prepare_daily_product_sales(tables):
    """Roll transactions up before joining unique dimensions and campaign days."""
    audit = validate_retail_data(tables)
    if audit.invalid.sum() or audit.duplicates.sum():
        raise ValueError(audit.to_string())
    s = tables["sales"]
    amounts = ["gross", "discount_amount", "net_sales", "cost", "units"]
    lines = s.assign(gross=s.unit_price*s.units, cost=s.unit_cost*s.units)
    daily = lines.groupby(KEY, as_index=False)[amounts].sum()
    for name, key in [("products", "product_id"), ("calendar", "date")]:
        daily = daily.merge(tables[name], on=key, validate="m:1")
    promos = tables["promotions"].copy()
    promos["date"] = [pd.date_range(a, b).strftime("%Y-%m-%d").tolist()
                      for a, b in zip(promos.start_date, promos.end_date)]
    daily = daily.merge(promos.explode("date"), how="left", on=KEY, validate="1:1")
    if not np.allclose(lines[amounts].sum(), daily[amounts].sum(), atol=.005, rtol=0):
        raise ValueError("Daily totals did not reconcile")
    return calculate_promotion_metrics(daily)


def calculate_promotion_metrics(df):
    """Add realized rates and scheduled exposure at daily grain."""
    d = df.copy()
    d["net_sales"] = d.gross - d.discount_amount
    d["discount_pct"] = d.discount_amount / d.gross.replace(0, np.nan)
    d["margin"] = d.net_sales - d.cost
    d["promoted"] = d.promotion_id.notna()
    d["cluster"] = np.where(d.store_id.str.endswith("W"), "Digital",
                            np.where(d.store_id < "S21", "Central", "Outer"))
    return d


def compare_promotion_groups(df, group_cols):
    """Estimate within-product/season contrasts, averaging pairs within store."""
    results = []
    for group, part in df.groupby(group_cols):
        for metric in ["units", "margin"]:
            pairs = part.groupby(["store_id", "product_id", "season", "promoted"])[metric].mean()
            both = pairs.unstack().reindex(columns=[False, True]).dropna()
            delta = (both[True] - both[False]).groupby(level=0).mean()
            n = len(delta)
            low = high = p = np.nan
            if n >= 3 and delta.std() > 0:
                low, high = stats.t.interval(.95, n-1, loc=delta.mean(), scale=delta.sem())
                p = stats.ttest_1samp(delta, 0).pvalue
            results.append(dict(zip(group_cols, group), metric=metric, days=len(part),
                                exposed=part.promoted.sum(), pairs=len(both), stores=n,
                                difference=delta.mean(), low=low, high=high, p=p,
                                skew=delta.skew(), test="store paired t" if n >= 3 else "insufficient"))
    return pd.DataFrame(results)


def build_category_summary(df):
    """Report denominators, mean units and ratio of totals by segment."""
    out = df.groupby(["category", "channel", "promoted"]).agg(
        days=("date", "size"), mean_units=("units", "mean"), net=("net_sales", "sum"),
        margin=("margin", "sum")).reset_index()
    return out.assign(margin_rate=out.margin / out.net.replace(0, np.nan))


def save_analysis_outputs(results, output_dir):
    """Write named frames as deterministic CSV reports."""
    path = Path(output_dir)
    path.mkdir(exist_ok=True, parents=True)
    for name, frame in results.items():
        frame.to_csv(path / f"{name}.csv", index=False, float_format="%.8g")
