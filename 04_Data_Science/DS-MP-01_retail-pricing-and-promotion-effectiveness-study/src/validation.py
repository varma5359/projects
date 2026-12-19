import numpy as np
import pandas as pd

from src.data_loader import FIELDS


def validate_retail_data(tables):
    """Profile raw tables and count blocking errors. No automatic repairs."""
    rows = []
    for name, df in tables.items():
        key = FIELDS[name].split()[0]
        bad = df.isna().any(axis=1)
        for col in df.filter(regex="date$"):
            bad |= pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce").isna()
        if "channel" in df:
            bad |= ~df.channel.isin(["Store", "Web"]) | ~df.product_id.isin(
                tables["products"].product_id
            )
        if name == "sales":
            gross = df.units * df.unit_price
            bad |= (
                ~df.date.isin(tables["calendar"].date)
                | (df.units < 0)
                | (df.units % 1 != 0)
                | (df.unit_price <= 0)
                | (df.unit_cost < 0)
                | ~df.discount_amount.between(0, gross)
                | ~np.isclose(
                    gross - df.discount_amount, df.net_sales, atol=0.005, rtol=0
                )
            )
        if name == "calendar":
            bad |= (
                ~df.month.between(1, 12)
                | ~df.week.between(1, 53)
                | ~df.quarter.between(1, 4)
                | ~df.holiday_flag.isin([0, 1])
            )
        if name == "promotions":
            keys = ["product_id", "store_id", "channel"]
            supported = pd.MultiIndex.from_frame(tables["sales"][keys])
            bad |= ~pd.MultiIndex.from_frame(df[keys]).isin(supported)
            bad |= ~df.start_date.isin(tables["calendar"].date) | ~df.end_date.isin(
                tables["calendar"].date
            )
            bad |= (df.start_date > df.end_date) | ~df.planned_discount_pct.between(
                0, 1
            )
        if name == "products":
            bad |= ~df.category.isin(["Food", "Home"]) | ~df.brand_tier.isin(
                ["Premium", "Value"]
            )
            bad |= ~df.active_flag.isin([0, 1])
        rows.append(
            dict(
                source=name,
                rows=len(df),
                unique=df[key].nunique(),
                duplicates=df[key].duplicated().sum(),
                missing=df.isna().sum().sum(),
                invalid=bad.sum(),
            )
        )
    return pd.DataFrame(rows)
