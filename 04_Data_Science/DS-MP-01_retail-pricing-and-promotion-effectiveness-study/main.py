from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from retail import (FIELDS, load_retail_data, validate_retail_data, prepare_daily_product_sales,
                    compare_promotion_groups, build_category_summary, save_analysis_outputs)


def generate(seed=17):
    """Create a balanced panel with intermittent discounts and holiday peaks."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2025-01-06", periods=56)
    calendar = [[str(t.date()), int(t.isocalendar().week), t.month, t.quarter,
                 int(t.day == 14), "Early" if i < 28 else "Late"] for i, t in enumerate(dates)]
    products = [["P1", "Food", "Value", "2024-01-01", 1], ["P2", "Home", "Premium", "2024-04-01", 1]]
    sales, promos = [], []
    for store in [f"S{i:02}" for i in range(1, 41)] + ["W"]:
        channel = "Web" if store == "W" else "Store"
        for product, category, *_ in products:
            price, cost = (10, 6) if category == "Food" else (50, 35)
            base = rng.uniform(10, 21) * (2 if channel == "Web" else 1)
            for date, _, _, _, holiday, season in calendar:
                rate = rng.choice([0, .1, .25], p=[.65, .2, .15])
                if rate:
                    promos.append([len(promos), product, store, channel, date, date, "Sale", rate])
                units = rng.poisson(base*(1 + rate*1.7 + .4*holiday + .1*(season == "Late")))
                for qty in [units//2, units-units//2]:
                    discount = qty*price*rate
                    sales.append([len(sales), date, store, channel, product, qty, price,
                                  discount, qty*price-discount, cost])
    return {name: pd.DataFrame(rows, columns=FIELDS[name].split())
            for name, rows in zip(FIELDS, [sales, products, promos, calendar])}


def main():
    """Generate once, then read the immutable panel and write reports."""
    raw = Path("data/raw")
    if not raw.exists():
        save_analysis_outputs(generate(), raw)
    tables = load_retail_data(raw)
    quality = validate_retail_data(tables)
    save_analysis_outputs({"quality": quality}, "reports")
    d = prepare_daily_product_sales(tables)
    weekly = d.groupby(["week", "category", "cluster"]).units.sum().reset_index()
    bands = d.groupby(["category", "discount_pct"]).agg(days=("units", "size"),
              mean_units=("units", "mean"), mean_margin=("margin", "mean")).reset_index()
    groups = ["category", "channel"]
    results = dict(daily=d, weekly=weekly, segments=build_category_summary(d), bands=bands,
                   effects=compare_promotion_groups(d, groups),
                   clusters=compare_promotion_groups(d, ["category", "cluster"]),
                   seasons=compare_promotion_groups(d, ["category", "season"]),
                   no_holiday=compare_promotion_groups(d[d.holiday_flag == 0], groups))
    save_analysis_outputs(results, "reports")
    sns.barplot(data=bands, x="category", y="mean_margin", hue="discount_pct", errorbar=None)
    plt.ylabel("Mean daily gross margin (USD)")
    plt.tight_layout()
    plt.savefig("reports/margin.png")
    print(results["effects"].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
