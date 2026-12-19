import numpy as np
import pandas as pd

from src.schema_mapping import flag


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
            flag(frame, frame[col].notna() & frame[col].mod(1).ne(0), "fraction:" + col)


def normalize_customer_identifiers(df: pd.DataFrame, id_config: dict) -> pd.DataFrame:
    """Trim identifier edges only. Never infer identity from similar values."""
    out = df.copy()
    for key in id_config["key"] + ["customer_id"]:
        if key in out:
            out[key] = out[key].astype("string").str.strip()
    return out


def clean_billing_events(df: pd.DataFrame, cleaning_config: dict) -> pd.DataFrame:
    """Parse source amounts and distinguish event dates from late receipt."""
    d = df.copy()
    spec = cleaning_config["tables"]["billing_events"]
    amounts = d.amount.astype("string").str.replace(spec["decimal"], ".", regex=False)
    valid = amounts.str.fullmatch(r"\d+(?:\.\d{1,2})?")
    d["amount"] = pd.to_numeric(amounts.where(valid), errors="coerce")
    flag(d, d.amount.isna(), "invalid amount")
    flag(d, d.event_type.eq("failed") != d.status.eq("failed"), "event status mismatch")
    flag(d, d.received_at < d.event_timestamp, "receipt precedes event")
    d["late"] = d.received_at.dt.strftime("%Y-%m") > d.event_timestamp.dt.strftime(
        "%Y-%m"
    )
    return d
