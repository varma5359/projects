import numpy as np
import pandas as pd


def build_market_returns(
    prices_df: pd.DataFrame, method: str = "simple"
) -> pd.DataFrame:
    """Use the preceding aligned session only. A missing quote breaks the chain."""
    if method not in ["simple", "log"]:
        raise ValueError("Choose simple or log")
    d = prices_df.sort_values(["asset_id", "observation_date"]).copy()
    previous = d.groupby("asset_id").adjusted_close.shift()
    ratio = d.adjusted_close / previous.where(previous > 0)
    d["return"] = np.log(ratio) if method == "log" else ratio - 1
    return d


def path_metrics(series: pd.Series, window: int, annual: int) -> pd.DataFrame:
    """Compound observed returns and include starting capital in peak history."""
    growth = (1 + series).cumprod()
    return pd.DataFrame(
        {
            "return": series,
            "cumulative": growth - 1,
            "drawdown": growth / growth.cummax().clip(lower=1) - 1,
            "volatility": series.rolling(window).std() * np.sqrt(annual),
        }
    )


def calculate_portfolio_risk(
    returns_df: pd.DataFrame, weights_df: pd.DataFrame, config: dict
) -> pd.DataFrame:
    """Daily rebalance at effective weights. Require complete invested returns."""
    results = []
    if weights_df.empty or returns_df.empty:
        raise ValueError("Missing portfolio or return observations")
    for portfolio, w in weights_df.groupby("portfolio_id"):
        x = returns_df.merge(w, on="asset_id", how="left")
        x = x[x.observation_date.between(x.effective_from, x.effective_to)]
        dates = pd.Index(returns_df.observation_date.unique()).sort_values()
        totals = x.groupby("observation_date").weight.sum().reindex(dates)
        if x.duplicated(["observation_date", "asset_id"]).any() or not np.allclose(
            totals, 1
        ):
            raise ValueError("Overlapping or incomplete effective weights")
        x = x[x.weight > 0].copy()
        x["contribution"] = x.weight * x["return"]
        daily = x.groupby("observation_date").contribution.agg(
            lambda s: s.sum(skipna=False)
        )
        metrics = path_metrics(daily, config["window"], config["annual_days"])
        results.append(metrics.assign(portfolio=portfolio).reset_index())
    return pd.concat(results, ignore_index=True)
