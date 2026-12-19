from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.risk_metrics import (
    build_market_returns,
    calculate_portfolio_risk,
    path_metrics,
)


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Publish aligned observations, pair counts and alternative risk assumptions."""
    ref = tables["asset_reference"]
    calendar = tables["market_calendar"]
    dates = calendar[calendar.is_trading_day == 1].merge(ref, on="exchange")
    grid = dates[["asset_id", "calendar_date"]].rename(
        columns={"calendar_date": "observation_date"}
    )
    keys = ["asset_id", "observation_date"]
    d = grid.merge(
        tables["market_prices"][keys + ["adjusted_close"]], how="left", validate="1:1"
    ).sort_values(keys)
    d["gap"] = d.adjusted_close.isna()
    if (
        set(d.asset_id) != set(ref.asset_id)
        or (1 - d.groupby("asset_id").gap.mean()).min() < config["coverage"]
    ):
        raise ValueError("Insufficient market coverage")
    r = build_market_returns(d)
    r["log_return"] = build_market_returns(d, "log")["return"]
    wide = r.pivot(index="observation_date", columns="asset_id", values="return")
    present = wide.notna().astype(int)
    paths = []
    for asset, s in wide.items():
        m = path_metrics(s, config["windows"][-1], config["annual_days"])
        paths.append(m.assign(asset=asset, max_drawdown=m.drawdown.min()).reset_index())
    rows = []
    weights = tables["portfolio_weights"]
    for policy in ["strict", "bridge"]:
        sample = r if policy == "strict" else build_market_returns(d[~d.gap])
        if policy == "bridge":
            sample = d[keys].merge(sample, on=keys, how="left")
        for mix in ["scheduled", "equal"]:
            w = weights.copy()
            if mix == "equal":
                w["weight"] = 1 / w.groupby(
                    ["portfolio_id", "effective_from"]
                ).weight.transform("size")
            for window in config["windows"]:
                risk = calculate_portfolio_risk(sample, w, dict(config, window=window))
                if (
                    policy == "strict"
                    and mix == "scheduled"
                    and window == config["windows"][-1]
                ):
                    primary = risk
                for pid, part in risk.groupby("portfolio"):
                    rows.append(
                        dict(
                            policy=policy,
                            window=window,
                            mix=mix,
                            portfolio=pid,
                            sessions=part["return"].count(),
                            mean_vol=part.volatility.mean(),
                            max_drawdown=part.drawdown.min(),
                            annual_sd=part["return"].std()
                            * np.sqrt(config["annual_days"]),
                        )
                    )
    primary.pivot(
        index="observation_date", columns="portfolio", values="drawdown"
    ).plot(ylabel="Drawdown fraction")
    plt.tight_layout()
    plt.savefig(folder / "drawdown.png")
    plt.close()
    if primary["return"].count() == 0:
        raise ValueError("No complete return sessions")
    return dict(
        returns=r,
        assets=pd.concat(paths),
        correlation=wide.corr().reset_index(),
        counts=(present.T @ present).reset_index(),
        risk=primary,
        sensitivity=pd.DataFrame(rows),
    )


def publish(root: Path, batch: str, tables: dict, results: dict) -> None:
    """Keep accepted source tables separate from derived analytical results."""
    for directory, frames in [
        (root / "data/processed" / batch, tables),
        (root / "outputs" / batch, results),
    ]:
        directory.mkdir(parents=True, exist_ok=True)
        for name, frame in frames.items():
            frame.to_csv(directory / f"{name}.csv", index=False, float_format="%.10g")
