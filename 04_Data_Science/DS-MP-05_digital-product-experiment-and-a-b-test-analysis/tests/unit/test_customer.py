import pandas as pd
import pytest

from src.billing_reconciliation import reconcile_billing_events
from src.cleaning import normalize_customer_identifiers
from src.cohort_analysis import calculate_cohort_retention
from src.customer_value import estimate_customer_value, summarize
from src.ingestion import load_source_file
from src.pipeline import prepare
from src.schema_mapping import load_config, normalize_column_names


def test_contract(tmp_path):
    df = pd.read_csv("tests/fixtures/headers.csv")
    assert list(normalize_column_names(df, {"x": "id"})) == ["id", "new"]
    with pytest.raises(ValueError):
        normalize_column_names(df, {"x": "new"})
    for payload in ["", "a,b\n1,2,3", "x,x\n1,2"]:
        p = tmp_path / "bad.csv"
        p.write_text(payload)
        with pytest.raises(ValueError):
            load_source_file(p, {})
    config = load_config("config")
    with pytest.raises(ValueError, match="missing"):
        prepare(df, next(iter(config["tables"])), config, "test")


def test_invoice():
    d = pd.DataFrame(
        {
            "customer_id": [" 001 "] * 3,
            "invoice_id": "I",
            "event_id": ["a", "b", "c"],
            "event_type": ["invoice", "payment", "refund"],
            "amount": [10, 10, 11],
            "event_timestamp": pd.to_datetime(
                ["2025-01-01", "2025-01-02", "2025-02-01"]
            ),
            "reason": "",
        }
    )
    d = normalize_customer_identifiers(d, {"key": ["event_id"]})
    assert d.customer_id.iloc[0] == "001"
    cfg = load_config("config")
    assert reconcile_billing_events(d, cfg).reason.ne("").all()
    d.loc[2, "amount"] = 8
    paid = reconcile_billing_events(d, cfg)
    assert paid.net.sum() == 2 and paid.net.iloc[2] == -8


def test_cohort():
    d = pd.DataFrame(
        dict(
            customer_id=["01", "02", "01"],
            cohort="Jan",
            age=[0, 0, 1],
            acquisition_channel="Partner",
            net=[10, 0, -2],
            gross=[10, 0, 0],
            refunds=[0, 0, 2],
            cancellations=0,
            reactivated=0,
            payer=[True, False, False],
        )
    )
    assert calculate_cohort_retention(d.iloc[:2]).retention.iloc[0] == 0.5
    value = estimate_customer_value(d, {"months": 2, "cost": 0.2})
    assert value.value.tolist() == [6]
    assert summarize(value, 20).empty


def test_incomplete_grid_and_early_payment():
    partial = pd.DataFrame(
        dict(customer_id=["A", "B", "A"], cohort="Jan", age=[0, 0, 1])
    )
    with pytest.raises(ValueError, match="denominator"):
        calculate_cohort_retention(partial)
    d = pd.DataFrame(
        dict(
            customer_id="01",
            invoice_id="I",
            event_id=["A", "B"],
            event_type=["invoice", "payment"],
            event_timestamp=pd.to_datetime(["2025-02-01", "2025-01-01"]),
            amount=10,
            reason="",
        )
    )
    assert reconcile_billing_events(d, load_config("config")).reason.ne("").all()
