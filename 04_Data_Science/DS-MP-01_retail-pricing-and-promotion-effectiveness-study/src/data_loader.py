from pathlib import Path

import numpy as np
import pandas as pd

FIELDS = {
    "sales": "transaction_id date store_id channel product_id units unit_price discount_amount net_sales unit_cost",
    "products": "product_id category brand_tier launch_date active_flag",
    "promotions": "promotion_id product_id store_id channel start_date end_date promotion_type planned_discount_pct",
    "calendar": "date week month quarter holiday_flag season",
}


def generate(seed=17):
    """Create a balanced panel with intermittent discounts and holiday peaks."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2025-01-06", periods=56)
    calendar = [
        [
            str(t.date()),
            int(t.isocalendar().week),
            t.month,
            t.quarter,
            int(t.day == 14),
            "Early" if i < 28 else "Late",
        ]
        for i, t in enumerate(dates)
    ]
    products = [
        ["P1", "Food", "Value", "2024-01-01", 1],
        ["P2", "Home", "Premium", "2024-04-01", 1],
    ]
    sales, promos = [], []
    for store in [f"S{i:02}" for i in range(1, 41)] + ["W"]:
        channel = "Web" if store == "W" else "Store"
        for product, category, *_ in products:
            price, cost = (10, 6) if category == "Food" else (50, 35)
            base = rng.uniform(10, 21) * (2 if channel == "Web" else 1)
            for date, _, _, _, holiday, season in calendar:
                rate = rng.choice([0, 0.1, 0.25], p=[0.65, 0.2, 0.15])
                if rate:
                    promos.append(
                        [len(promos), product, store, channel, date, date, "Sale", rate]
                    )
                units = rng.poisson(
                    base * (1 + rate * 1.7 + 0.4 * holiday + 0.1 * (season == "Late"))
                )
                for qty in [units // 2, units - units // 2]:
                    discount = qty * price * rate
                    sales.append(
                        [
                            len(sales),
                            date,
                            store,
                            channel,
                            product,
                            qty,
                            price,
                            discount,
                            qty * price - discount,
                            cost,
                        ]
                    )
    return {
        name: pd.DataFrame(rows, columns=FIELDS[name].split())
        for name, rows in zip(FIELDS, [sales, products, promos, calendar])
    }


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
