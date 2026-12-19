import pandas as pd


def split_valid_and_quarantined(
    df: pd.DataFrame, validation_results: pd.Series
) -> tuple:
    """Partition rows without losing raw payload or audit keys."""
    bad = validation_results.ne("")
    return df.loc[~bad].copy(), df.loc[bad].copy()


def reconcile_pipeline_run(
    run_metadata: dict,
    input_df: pd.DataFrame,
    valid_df: pd.DataFrame,
    rejected_df: pd.DataFrame,
) -> dict:
    """Require exact partition and unique accepted keys."""
    counts = dict(
        source=run_metadata["source"],
        input=len(input_df),
        accepted=len(valid_df),
        rejected=len(rejected_df),
        duplicates=run_metadata["duplicates"],
    )
    if len(input_df) != len(valid_df) + len(rejected_df) + counts["duplicates"]:
        raise ValueError(f"Unbalanced partition {counts}")
    if valid_df.empty or valid_df.duplicated(run_metadata["key"]).any():
        raise ValueError(f"No valid rows or nonunique key: {counts}")
    return counts
