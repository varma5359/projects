import pandas as pd

from src.schema_mapping import flag


def reconcile_billing_events(
    events_df: pd.DataFrame, reconciliation_config: dict
) -> pd.DataFrame:
    """Audit unique notifications, single-charge invoices and cumulative reversals."""
    d = events_df.copy()
    flag(d, d.event_id.duplicated(False), "duplicate notification")
    keys = ["customer_id", "invoice_id"]
    groups = d.groupby(keys)
    d["gross"] = d.amount.where(d.event_type == "payment", 0)
    d["billed"] = d.amount.where(d.event_type == "invoice", 0)
    d["net"] = d.amount * d.event_type.map(reconciliation_config["signs"])
    d["reversals"] = d.gross - d.net
    d["refunds"] = d.amount.where(d.event_type == "refund", 0)
    issued_at = (
        d.event_timestamp.where(d.event_type.eq("invoice"))
        .groupby([d.customer_id, d.invoice_id])
        .transform("min")
    )
    flag(d, d.event_timestamp < issued_at, "activity before invoice")
    posted = d.event_type.eq("payment")
    paid_at = (
        d.event_timestamp.where(posted)
        .groupby([d.customer_id, d.invoice_id])
        .transform("min")
    )
    flag(d, (d.reversals > 0) & (d.event_timestamp < paid_at), "early reversal")
    flag(d, (d.reversals > 0) & paid_at.isna(), "no collection to reverse")
    invalid = (
        (groups.billed.transform("sum") < groups.gross.transform("sum"))
        | (
            groups.gross.transform("sum").round(2)
            < groups.reversals.transform("sum").round(2)
        )
        | (groups.event_type.transform(lambda s: (s == "invoice").sum()) != 1)
        | (groups.event_type.transform(lambda s: (s == "payment").sum()) > 1)
    )
    flag(d, invalid, "unbalanced invoice")
    flag(
        d,
        d.reason.ne("").groupby([d.customer_id, d.invoice_id]).transform("any"),
        "invoice held",
    )
    return d
