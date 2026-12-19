import pandas as pd
import pytest

from src.ingestion import load_source_file
from src.pipeline import prepare
from src.quality_metrics import calculate_quality_metrics
from src.schema_mapping import load_config, normalize_column_names
from src.unit_conversion import normalize_measurement_units
from src.validation import check_times, reconcile_production_metrics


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


def test_temperature_and_time():
    d = pd.DataFrame(
        dict(unit=["F", "C", "K"], reading_value=[32, None, 10], reason="")
    )
    out = normalize_measurement_units(d, {"F": (5 / 9, -160 / 9), "C": (1, 0)})
    assert out.temperature_c.iloc[0] == pytest.approx(0)
    assert out.temperature_c.iloc[1:].isna().all()
    d["stamp"] = pd.to_datetime(["2025-01-01T01:00:00+02:00"] * 3, utc=True)
    check_times(d, "stamp", dict(start="2025-01-01", end="2025-02-01"))
    assert d.reason.str.contains("outside").all()


def test_rates():
    runs = pd.DataFrame(
        dict(
            run_id=["a", "b"],
            line_id=["1", "2"],
            units_started=[4, 0],
            inspected=[4, 0],
            units_inspected=[4, 0],
            units_passed_first_time=[3, 0],
            defects=[1, 0],
            units_reworked=[0, 0],
            units_scrapped=[1, 0],
            late_units=[0, 0],
        )
    )
    metrics = calculate_quality_metrics({"runs": runs})
    assert metrics.yield_rate.iloc[0] == 0.75 and metrics.defect_rate.iloc[0] == 0.25
    assert pd.isna(metrics.scrap_rate.iloc[1])
    runs.loc[0, "inspected"] = 8
    with pytest.raises(ValueError):
        reconcile_production_metrics({"runs": runs})


def test_review_and_retest():
    from src.cleaning import clean_inspection_events
    from src.schema_mapping import load_config

    d = pd.DataFrame(
        dict(
            defect_flag=[0, 1],
            defect_code=["OK", "Dent"],
            measurement_a=[100, None],
            measurement_b=[10, 10],
            reason="",
        )
    )
    flagged = clean_inspection_events(d, load_config("config"))
    assert flagged.measurement_review.tolist() == [True, False]
    assert flagged.missing_measurement.tolist() == [False, True]
    assert flagged.measurement_a.iloc[0] == 100
