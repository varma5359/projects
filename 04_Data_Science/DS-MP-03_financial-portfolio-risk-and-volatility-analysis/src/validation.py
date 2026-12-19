import pandas as pd

from src.cleaning import clean_market_data
from src.schema import flag


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Check market keys, reference currency, calendar and weight intervals."""
    if name in ["portfolio_weights", "market_prices"]:
        ref = tables["asset_reference"].set_index("asset_id")
        flag(d, ~d.asset_id.isin(ref.index), "unknown asset")
    if name == "portfolio_weights":
        flag(
            d,
            ~d.weight.between(0, 1) | (d.effective_from > d.effective_to),
            "allocation",
        )
    if name == "market_prices":
        flag(d, d.currency.ne(d.asset_id.map(ref.currency)), "currency mismatch")
        cal = tables["market_calendar"]
        sessions = cal[cal.is_trading_day == 1].set_index(["exchange", "calendar_date"])
        pairs = pd.MultiIndex.from_arrays(
            [d.asset_id.map(ref.exchange), d.observation_date]
        )
        flag(
            d, pd.Series(~pairs.isin(sessions.index), index=d.index), "outside session"
        )
        return clean_market_data(d, config)
    return d
