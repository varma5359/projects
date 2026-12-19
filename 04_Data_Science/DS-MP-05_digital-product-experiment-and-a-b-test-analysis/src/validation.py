import pandas as pd

from src.billing_reconciliation import reconcile_billing_events
from src.cleaning import clean_billing_events, normalize_customer_identifiers
from src.schema_mapping import flag, validate_schema


def validate_customer_contract(
    df: pd.DataFrame, source_name: str, schema_config: dict
) -> dict:
    """Report structural and categorical contract violations."""
    spec = schema_config["tables"][source_name]
    report = validate_schema(df, spec)
    report["invalid"] = {
        c: int((~df[c].isin(values)).sum())
        for c, values in spec.get("allowed", {}).items()
        if c in df
    }
    return report


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Enforce customer links, plan periods, status transitions and billing rules."""
    d = normalize_customer_identifiers(d, config["tables"][name])
    close = pd.Timestamp(config["close"], tz="UTC")
    if name == "plan_reference":
        flag(
            d,
            (d.list_price < 0) | (d.effective_to <= d.effective_from),
            "plan period or price",
        )
        return d
    if name == "customers":
        flag(d, d.signup_timestamp >= close, "incomplete cohort")
        return d
    signup = d.customer_id.map(
        tables["customers"].set_index("customer_id").signup_timestamp
    )
    flag(d, signup.isna(), "unknown customer")
    if name == "subscriptions":
        flag(
            d,
            (d.start_timestamp < signup)
            | (d.end_timestamp <= d.start_timestamp)
            | (d.subscription_status.eq("Cancelled") != d.end_timestamp.notna()),
            "invalid period",
        )
        plans = tables["plan_reference"]
        linked = d.merge(plans, on="plan_id", how="left")
        applicable = linked[
            linked.start_timestamp.between(
                linked.effective_from, linked.effective_to, inclusive="left"
            )
        ]
        flag(
            d,
            d.subscription_id.map(applicable.subscription_id.value_counts()).ne(1),
            "plan version",
        )
        ordered = d[d.reason == ""].sort_values("start_timestamp")
        prior_end = (
            ordered.end_timestamp.fillna(close).groupby(ordered.customer_id).shift()
        )
        if (ordered.start_timestamp < prior_end).any():
            raise ValueError("Overlapping subscription periods")
        return d
    flag(
        d,
        (d.event_timestamp < signup) | (d.event_timestamp >= close),
        "outside customer window",
    )
    if name == "product_usage":
        flag(d, d.quantity < 0, "negative usage")
        return d
    d = clean_billing_events(d, config)
    periods = tables["subscriptions"]
    joined = d.merge(periods, on="customer_id", how="left")
    matches = joined.event_timestamp.between(
        joined.start_timestamp, joined.end_timestamp.fillna(close), inclusive="left"
    )
    flag(
        d,
        d.event_type.isin(["invoice", "payment", "failed"])
        & ~d.event_id.isin(joined.loc[matches, "event_id"]),
        "outside subscription",
    )
    return reconcile_billing_events(d, config)


def quarantine_customer_records(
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
