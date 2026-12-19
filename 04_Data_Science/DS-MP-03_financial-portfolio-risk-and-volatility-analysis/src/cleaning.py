import numpy as np
import pandas as pd

from src.schema import flag


def parse_fields(
    frame: pd.DataFrame, spec: dict, config: dict, profile: pd.DataFrame
) -> None:
    """Convert only contracted fields, preserving unknowns and flagging failed parses."""
    for col in spec["fields"]:
        raw = frame[col]
        if col in spec.get("dates", []):
            parsed = pd.Series(pd.NaT, index=frame.index, dtype="datetime64[ns, UTC]")
            for fmt in config["formats"]:
                parsed = parsed.fillna(
                    pd.to_datetime(raw, format=fmt, utc=True, errors="coerce")
                )
            frame[col] = parsed
        if col in spec.get("numbers", []):
            text = raw
            if col in spec.get("money", []):
                text = text.str.replace(spec["decimal"], ".", regex=False)
                text = text.where(text.str.fullmatch(r"[+-]?\d+(?:\.\d{1,2})?"))
            frame[col] = (
                pd.to_numeric(text, errors="coerce")
                .astype(float)
                .replace([np.inf, -np.inf], np.nan)
            )
        failed = raw.notna() & frame[col].isna()
        if col in spec.get("dates", []) and frame[col].notna().any():
            profile.loc[col, "minimum"] = str(frame[col].min())
            profile.loc[col, "maximum"] = str(frame[col].max())
            profile.loc[col, "inferred"] = "UTC datetime"
        profile.loc[col, "parse_failures"] = failed.sum()
        flag(frame, failed, "parse:" + col)
        if col not in spec.get("nullable", []):
            flag(frame, raw.isna(), "missing:" + col)
        if col in spec.get("allowed", {}):
            invalid = raw.notna() & ~raw.isin(spec["allowed"][col])
            profile.loc[col, "unexpected"] = ",".join(sorted(raw[invalid].unique()))
            flag(frame, invalid, "invalid:" + col)
        if col in spec.get("integers", []):
            flag(frame, frame[col].mod(1).ne(0), "fraction:" + col)


def clean_market_data(df: pd.DataFrame, cleaning_config: dict) -> pd.DataFrame:
    """Flag invalid prices and unusually large chronological changes."""
    d = df.sort_values(["asset_id", "observation_date"]).copy()
    flag(d, d.adjusted_close.le(0), "nonpositive close")
    move = d.groupby("asset_id").adjusted_close.pct_change(fill_method=None)
    d["jump"] = move.abs() > cleaning_config["jump"]
    return d
