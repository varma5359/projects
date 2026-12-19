import pandas as pd
import pytest

from src.data_loader import generate, load_retail_data
from src.feature_engineering import prepare_daily_product_sales
from src.reporting import save_analysis_outputs
from src.statistics import compare_promotion_groups
from src.validation import validate_retail_data


def test_panel(tmp_path):
    tables = generate()
    save_analysis_outputs(tables, tmp_path)
    loaded = load_retail_data(tmp_path)
    assert tables["sales"].equals(generate()["sales"])
    d = prepare_daily_product_sales(loaded)
    assert len(d) == 41 * 56 * 2
    assert d.net_sales.sum() == loaded["sales"].net_sales.sum()
    assert d.margin.iloc[0] == d.units.iloc[0] * 4 - d.discount_amount.iloc[0]
    assert compare_promotion_groups(d.iloc[:1], ["category"]).low.isna().all()
    assert compare_promotion_groups(d.iloc[:0], ["category"]).empty
    assert (
        compare_promotion_groups(d[d.holiday_flag == 0], ["category"]).days.sum()
        == 2 * 41 * 54 * 2
    )
    loaded["calendar"] = loaded["calendar"].iloc[1:]
    assert validate_retail_data(loaded).invalid.sum() > 0


def test_blocking_errors(tmp_path):
    t = generate()
    t["sales"].loc[0, ["units", "date", "product_id"]] = [-1, "bad", None]
    with pytest.raises(ValueError):
        prepare_daily_product_sales(t)
    pd.DataFrame({"bad": [1]}).to_csv(tmp_path / "sales.csv")
    with pytest.raises(ValueError):
        load_retail_data(tmp_path)


def test_join_guard():
    t = generate()
    extra = t["promotions"].iloc[[0]].assign(promotion_id=-1)
    t["promotions"] = pd.concat([t["promotions"], extra])
    with pytest.raises(pd.errors.MergeError):
        prepare_daily_product_sales(t)


def test_sample_and_orphan():
    t = load_retail_data("data/sample")
    assert len(prepare_daily_product_sales(t)) == 112
    t["promotions"].loc[0, "store_id"] = "orphan"
    assert validate_retail_data(t).invalid.sum() == 1
