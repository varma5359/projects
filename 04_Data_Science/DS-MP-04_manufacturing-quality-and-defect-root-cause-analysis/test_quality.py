import json
import pandas as pd
import pytest
from main import generate, run
from src.intake import normalize_column_names, load_source_file, prepare


def test_contract(tmp_path):
    df = pd.DataFrame(columns=[" X! ", "NEW"])
    assert list(normalize_column_names(df, {"x":"id"})) == ["id","new"]
    with pytest.raises(ValueError):
        normalize_column_names(df,{"x":"new"})
    for payload in ["", "a,b\n1,2,3", "x,x\n1,2"]:
        p = tmp_path/"bad.csv"
        p.write_text(payload)
        with pytest.raises(ValueError):
            load_source_file(p,{})
    config = json.loads(open("config.json").read())
    with pytest.raises(ValueError, match="missing"):
        prepare(df,next(iter(config["tables"])),config,"test")


def test_replay(tmp_path):
    source = tmp_path/"raw"
    source.mkdir()
    revised = generate()[1]
    for name, frame in generate()[1].items():
        pd.testing.assert_frame_equal(frame,revised[name])
        frame.to_csv(source/f"{name}.csv",index=False)
    first = run(source,"config.json",tmp_path/"out")
    second = run(source,"config.json",tmp_path/"out")
    assert first["path"] == second["path"]
    for name, frame in first["results"].items():
        pd.testing.assert_frame_equal(frame,second["results"][name])
    counts = pd.read_csv(first["path"]/"reconciliation.csv")
    assert (counts.input == counts.accepted+counts.rejected+counts.duplicates).all()
    assert counts.duplicates.sum() and counts.rejected.sum()
    bad = pd.read_csv(first["path"]/"quarantine.csv")
    assert bad[["reason","row_number","batch","original"]].notna().all().all()

    tables = first["tables"]
    assert tables["inspection_events"].late.sum()==96
    assert "unknown unit" in bad.reason.str.cat()
    assert "conflicting key" in bad.reason.str.cat()
    assert first["results"]["runs"].outage.sum()==3
    assert tables["sensor_readings"].outlier.sum()==3
    assert first["results"]["units"].shape[0]==48*24


from src.pipeline import normalize_measurement_units, check_times, validate
from src.quality import calculate_quality_metrics, reconcile_production_metrics


def test_temperature_and_time():
    d = pd.DataFrame(dict(unit=["F","C","K"],reading_value=[32,None,10],reason=""))
    out = normalize_measurement_units(d,{"F":(5/9,-160/9),"C":(1,0)})
    assert out.temperature_c.iloc[0]==pytest.approx(0)
    assert out.temperature_c.iloc[1:].isna().all()
    d["stamp"] = pd.to_datetime(["2025-01-01T01:00:00+02:00"]*3,utc=True)
    check_times(d,"stamp",dict(start="2025-01-01",end="2025-02-01"))
    assert d.reason.str.contains("outside").all()


def test_rates():
    runs = pd.DataFrame(dict(run_id=["a","b"],line_id=["1","2"],units_started=[4,0],
        inspected=[4,0],units_inspected=[4,0],units_passed_first_time=[3,0],
        defects=[1,0],units_reworked=[0,0],units_scrapped=[1,0],late_units=[0,0]))
    metrics = calculate_quality_metrics({"runs":runs})
    assert metrics.yield_rate.iloc[0]==.75 and metrics.defect_rate.iloc[0]==.25
    assert pd.isna(metrics.scrap_rate.iloc[1])
    runs.loc[0,"inspected"] = 8
    with pytest.raises(ValueError):
        reconcile_production_metrics({"runs":runs})
