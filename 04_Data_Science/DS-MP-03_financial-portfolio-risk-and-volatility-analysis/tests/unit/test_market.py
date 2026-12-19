import numpy as np
import pandas as pd
import pytest

from main import generate
from src.cleaning import clean_market_data
from src.ingestion import load_source_file
from src.pipeline import prepare
from src.risk_metrics import (
    build_market_returns,
    calculate_portfolio_risk,
    path_metrics,
)
from src.schema import load_config, normalize_column_names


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


def test_risk():
    p = pd.DataFrame(
        dict(
            asset_id=["A"] * 5,
            observation_date=range(5),
            adjusted_close=[100, 110, 88, None, 95],
            reason="",
        )
    )
    r = build_market_returns(p)
    assert np.allclose(r["return"][1:3], [0.1, -0.2])
    assert r["return"].isna().sum() == 3
    assert clean_market_data(p, {"jump": 0.15}).jump.sum() == 1
    m = path_metrics(r["return"], 2, 1)
    assert m.drawdown.min() == pytest.approx(-0.2)
    assert m.volatility.iloc[2] == pytest.approx(0.3 / np.sqrt(2))
    w = pd.DataFrame(
        dict(
            portfolio_id=["F"],
            asset_id=["A"],
            weight=[0.8],
            effective_from=[0],
            effective_to=[4],
        )
    )
    with pytest.raises(ValueError):
        calculate_portfolio_risk(r, w, dict(window=2, annual_days=252))


def test_price_contract():
    config = load_config("config")
    p = generate()[0]["market_prices"].astype("string")
    p.loc[1, "observation_date"] = p.loc[0, "observation_date"]
    with pytest.raises(ValueError, match="conflicting"):
        prepare(p, "market_prices", config, "test")
