from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.data_loader import generate, load_retail_data
from src.feature_engineering import prepare_daily_product_sales
from src.reporting import save_analysis_outputs
from src.statistics import build_category_summary, compare_promotion_groups
from src.validation import validate_retail_data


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
    bands = (
        d.groupby(["category", "discount_pct"])
        .agg(
            days=("units", "size"),
            mean_units=("units", "mean"),
            mean_margin=("margin", "mean"),
        )
        .reset_index()
    )
    groups = ["category", "channel"]
    save_analysis_outputs({"daily": d, "weekly": weekly}, "data/processed")
    s = tables["sales"]
    rec = pd.DataFrame(
        {
            "measure": ["units", "discount", "net", "margin"],
            "source": [
                s.units.sum(),
                s.discount_amount.sum(),
                s.net_sales.sum(),
                (s.net_sales - s.units * s.unit_cost).sum(),
            ],
            "daily": [
                d.units.sum(),
                d.discount_amount.sum(),
                d.net_sales.sum(),
                d.margin.sum(),
            ],
        }
    )
    rec["difference"] = rec.daily - rec.source
    coverage = pd.DataFrame(
        [
            dict(
                lines=len(s),
                daily_keys=len(d),
                products_linked=d.category.notna().sum(),
                calendar_linked=d.week.notna().sum(),
                campaigns=len(tables["promotions"]),
                matched=d.promotion_id.nunique(),
                exposed_days=d.promoted.sum(),
            )
        ]
    )
    save_analysis_outputs({"reconciliation": rec, "coverage": coverage}, "outputs")
    results = dict(
        segments=build_category_summary(d),
        bands=bands,
        effects=compare_promotion_groups(d, groups),
        clusters=compare_promotion_groups(d, ["category", "cluster"]),
        seasons=compare_promotion_groups(d, ["category", "season"]),
        no_holiday=compare_promotion_groups(d[d.holiday_flag == 0], groups),
    )
    save_analysis_outputs(results, "reports")
    sns.barplot(
        data=bands, x="category", y="mean_margin", hue="discount_pct", errorbar=None
    )
    plt.ylabel("Mean daily gross margin (USD)")
    plt.tight_layout()
    plt.savefig("reports/margin.png")
    print(results["effects"].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
