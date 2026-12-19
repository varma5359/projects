import pandas as pd


def profile_customer_dataset(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    """Profile every source field, including unrecognized optional additions."""
    rows = []
    for col, values in df.items():
        clean = values.dropna()
        numeric = pd.to_numeric(clean, errors="coerce")
        numbers = len(clean) > 0 and numeric.notna().all()
        observed = numeric if numbers else clean
        rows.append(
            dict(
                source=dataset_name,
                field=col,
                rows=len(df),
                columns=len(df.columns),
                inferred="numeric" if numbers else "text",
                nulls=values.isna().sum(),
                null_pct=values.isna().mean() * 100,
                distinct=clean.nunique(),
                repeated=clean.duplicated().sum(),
                minimum=observed.min(),
                maximum=observed.max(),
                median=numeric.median() if numbers else None,
                p95=numeric.quantile(0.95) if numbers else None,
            )
        )
    return pd.DataFrame(rows).set_index("field")
