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

import numpy as np
from src.pipeline import build_market_returns, path_metrics, calculate_portfolio_risk, clean_market_data


def test_risk():
    p = pd.DataFrame(dict(asset_id=["A"]*5, observation_date=range(5),
                          adjusted_close=[100,110,88,None,95],reason=""))
    r = build_market_returns(p)
    assert np.allclose(r["return"][1:3],[.1,-.2])
    assert r["return"].isna().sum()==3
    assert clean_market_data(p,{"jump":.15}).jump.sum()==1
    m = path_metrics(r["return"],2,1)
    assert m.drawdown.min()==pytest.approx(-.2)
    assert m.volatility.iloc[2]==pytest.approx(.3/np.sqrt(2))
    w = pd.DataFrame(dict(portfolio_id=["F"],asset_id=["A"],weight=[.8],effective_from=[0],effective_to=[4]))
    with pytest.raises(ValueError):
        calculate_portfolio_risk(r,w,dict(window=2,annual_days=252))


def test_price_contract():
    config = json.loads(open("config.json").read())
    p = generate()[0]["market_prices"].astype("string")
    p.loc[1,"observation_date"] = p.loc[0,"observation_date"]
    with pytest.raises(ValueError,match="conflicting"):
        prepare(p,"market_prices",config,"test")
