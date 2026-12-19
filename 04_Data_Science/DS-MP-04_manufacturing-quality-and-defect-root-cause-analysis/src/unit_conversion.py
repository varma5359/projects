import numpy as np
import pandas as pd

from src.schema_mapping import flag


def normalize_measurement_units(df: pd.DataFrame, unit_config: dict) -> pd.DataFrame:
    """Apply registered scale and offset without modifying the source reading."""
    d = df.copy()
    d["temperature_c"] = np.nan
    for unit, (scale, offset) in unit_config.items():
        mask = d.unit.eq(unit)
        d.loc[mask, "temperature_c"] = d.loc[mask, "reading_value"] * scale + offset
    flag(d, ~d.unit.isin(unit_config), "unknown unit")
    return d
