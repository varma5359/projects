import numpy as np
import pandas as pd

from src.validation import validate_retail_data

KEY = ["product_id", "store_id", "channel", "date"]


def prepare_daily_product_sales(tables):
    """Roll transactions up before joining unique dimensions and campaign days."""
    audit = validate_retail_data(tables)
    if audit.invalid.sum() or audit.duplicates.sum():
        raise ValueError(audit.to_string())
    s = tables["sales"]
    amounts = ["gross", "discount_amount", "net_sales", "cost", "units"]
    lines = s.assign(gross=s.unit_price * s.units, cost=s.unit_cost * s.units)
    daily = lines.groupby(KEY, as_index=False)[amounts].sum()
    for name, key in [("products", "product_id"), ("calendar", "date")]:
        daily = daily.merge(tables[name], on=key, validate="m:1")
    promos = tables["promotions"].copy()
    promos["date"] = [
        pd.date_range(a, b).strftime("%Y-%m-%d").tolist()
        for a, b in zip(promos.start_date, promos.end_date)
    ]
    daily = daily.merge(promos.explode("date"), how="left", on=KEY, validate="1:1")
    if not np.allclose(lines[amounts].sum(), daily[amounts].sum(), atol=0.005, rtol=0):
        raise ValueError("Daily totals did not reconcile")
    return calculate_promotion_metrics(daily)


def calculate_promotion_metrics(df):
    """Add realized rates and scheduled exposure at daily grain."""
    d = df.copy()
    d["net_sales"] = d.gross - d.discount_amount
    d["discount_pct"] = d.discount_amount / d.gross.replace(0, np.nan)
    d["margin"] = d.net_sales - d.cost
    d["promoted"] = d.promotion_id.notna()
    d["cluster"] = np.where(
        d.store_id.str.endswith("W"),
        "Digital",
        np.where(d.store_id < "S21", "Central", "Outer"),
    )
    return d
