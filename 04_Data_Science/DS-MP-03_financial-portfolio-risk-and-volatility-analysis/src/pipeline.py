from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from .intake import execute, flag


def clean_market_data(df: pd.DataFrame, cleaning_config: dict) -> pd.DataFrame:
    """Flag invalid prices and unusually large chronological changes."""
    d = df.sort_values(["asset_id","observation_date"]).copy()
    flag(d,d.adjusted_close.le(0),"nonpositive close")
    move = d.groupby("asset_id").adjusted_close.pct_change(fill_method=None)
    d["jump"] = move.abs() > cleaning_config["jump"]
    return d


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Check market keys, reference currency, calendar and weight intervals."""
    if name in ["portfolio_weights","market_prices"]:
        ref = tables["asset_reference"].set_index("asset_id")
        flag(d,~d.asset_id.isin(ref.index),"unknown asset")
    if name == "portfolio_weights":
        flag(d,~d.weight.between(0,1) | (d.effective_from>d.effective_to),"allocation")
    if name == "market_prices":
        flag(d,d.currency.ne(d.asset_id.map(ref.currency)),"currency mismatch")
        cal = tables["market_calendar"]
        sessions = cal[cal.is_trading_day==1].set_index(["exchange","calendar_date"])
        pairs = pd.MultiIndex.from_arrays([d.asset_id.map(ref.exchange),d.observation_date])
        flag(d,pd.Series(~pairs.isin(sessions.index),index=d.index),"outside session")
        return clean_market_data(d,config)
    return d


def build_market_returns(prices_df: pd.DataFrame, method: str = "simple") -> pd.DataFrame:
    """Use the preceding aligned session only. A missing quote breaks the chain."""
    if method not in ["simple","log"]:
        raise ValueError("Choose simple or log")
    d = prices_df.sort_values(["asset_id","observation_date"]).copy()
    previous = d.groupby("asset_id").adjusted_close.shift()
    ratio = d.adjusted_close / previous.where(previous>0)
    d["return"] = np.log(ratio) if method=="log" else ratio-1
    return d


def path_metrics(series: pd.Series, window: int, annual: int) -> pd.DataFrame:
    """Compound observed returns and include starting capital in peak history."""
    growth = (1+series).cumprod()
    return pd.DataFrame({"return":series,"cumulative":growth-1,
        "drawdown":growth/growth.cummax().clip(lower=1)-1,
        "volatility":series.rolling(window).std()*np.sqrt(annual)})


def calculate_portfolio_risk(returns_df: pd.DataFrame, weights_df: pd.DataFrame,
                             config: dict) -> pd.DataFrame:
    """Daily rebalance at effective weights. Require complete invested returns."""
    results = []
    for portfolio,w in weights_df.groupby("portfolio_id"):
        x = returns_df.merge(w,on="asset_id",how="left")
        x = x[x.observation_date.between(x.effective_from,x.effective_to)]
        dates = pd.Index(returns_df.observation_date.unique()).sort_values()
        totals = x.groupby("observation_date").weight.sum().reindex(dates)
        if x.duplicated(["observation_date","asset_id"]).any() or not np.allclose(totals,1):
            raise ValueError("Overlapping or incomplete effective weights")
        x = x[x.weight>0].copy()
        x["contribution"] = x.weight*x["return"]
        daily = x.groupby("observation_date").contribution.agg(lambda s:s.sum(skipna=False))
        metrics = path_metrics(daily,config["window"],config["annual_days"])
        results.append(metrics.assign(portfolio=portfolio).reset_index())
    return pd.concat(results,ignore_index=True)


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Publish aligned observations, pair counts and alternative risk assumptions."""
    ref = tables["asset_reference"]
    calendar = tables["market_calendar"]
    dates = calendar[calendar.is_trading_day==1].merge(ref,on="exchange")
    grid = dates[["asset_id","calendar_date"]].rename(columns={"calendar_date":"observation_date"})
    keys = ["asset_id","observation_date"]
    d = grid.merge(tables["market_prices"][keys+["adjusted_close"]],how="left",
                   validate="1:1").sort_values(keys)
    d["gap"] = d.adjusted_close.isna()
    if set(d.asset_id)!=set(ref.asset_id) or (1-d.groupby("asset_id").gap.mean()).min()<config["coverage"]:
        raise ValueError("Insufficient market coverage")
    r = build_market_returns(d)
    r["log_return"] = build_market_returns(d,"log")["return"]
    wide = r.pivot(index="observation_date",columns="asset_id",values="return")
    present = wide.notna().astype(int)
    paths = []
    for asset,s in wide.items():
        m = path_metrics(s,config["windows"][-1],config["annual_days"])
        paths.append(m.assign(asset=asset,max_drawdown=m.drawdown.min()).reset_index())
    rows = []
    weights = tables["portfolio_weights"]
    for policy in ["strict","bridge"]:
        sample = r if policy=="strict" else build_market_returns(d[~d.gap])
        if policy=="bridge":
            sample = d[keys].merge(sample,on=keys,how="left")
        for mix in ["scheduled","equal"]:
            w = weights.copy()
            if mix=="equal":
                w["weight"] = 1/w.groupby(["portfolio_id","effective_from"]).weight.transform("size")
            for window in config["windows"]:
                risk = calculate_portfolio_risk(sample,w,dict(config,window=window))
                if policy=="strict" and mix=="scheduled" and window==config["windows"][-1]:
                    primary = risk
                for pid, part in risk.groupby("portfolio"):
                    rows.append(dict(policy=policy,window=window,mix=mix,portfolio=pid,
                        sessions=part["return"].count(),mean_vol=part.volatility.mean(),
                        max_drawdown=part.drawdown.min(),annual_sd=part["return"].std()*np.sqrt(config["annual_days"])))
    primary.pivot(index="observation_date",columns="portfolio",values="drawdown").plot(ylabel="Drawdown fraction")
    plt.tight_layout()
    plt.savefig(folder/"drawdown.png")
    plt.close()
    return dict(returns=r,assets=pd.concat(paths),correlation=wide.corr().reset_index(),
                counts=(present.T@present).reset_index(),risk=primary,sensitivity=pd.DataFrame(rows))


def run_market_data_pipeline(data_dir: Path, config_path: Path, output_dir: Path) -> dict:
    """Process a complete historical market snapshot."""
    return execute(data_dir,config_path,output_dir,validate,analyze)
