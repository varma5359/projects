from pathlib import Path
import numpy as np
import pandas as pd
from .intake import execute, flag, validate_schema
from .economics import analyze


def validate_customer_contract(df: pd.DataFrame, source_name: str, schema_config: dict) -> dict:
    """Report structural and categorical contract violations."""
    spec = schema_config["tables"][source_name]
    report = validate_schema(df,spec)
    report["invalid"] = {c:int((~df[c].isin(values)).sum())
                         for c,values in spec.get("allowed",{}).items() if c in df}
    return report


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
    amounts = d.amount.astype("string").str.replace(spec["decimal"],".",regex=False)
    valid = amounts.str.fullmatch(r"\d+(?:\.\d{1,2})?")
    d["amount"] = pd.to_numeric(amounts.where(valid),errors="coerce")
    flag(d,d.amount.isna(),"invalid amount")
    flag(d,d.event_type.eq("failed")!=d.status.eq("failed"),"event status mismatch")
    flag(d,d.received_at<d.event_timestamp,"receipt precedes event")
    d["late"] = d.received_at.dt.strftime("%Y-%m")>d.event_timestamp.dt.strftime("%Y-%m")
    return d


def reconcile_billing_events(events_df: pd.DataFrame, reconciliation_config: dict) -> pd.DataFrame:
    """Audit unique notifications, single-charge invoices and cumulative reversals."""
    d = events_df.copy()
    flag(d,d.event_id.duplicated(False),"duplicate notification")
    keys = ["customer_id","invoice_id"]
    groups = d.groupby(keys)
    d["gross"] = d.amount.where(d.event_type=="payment",0)
    d["billed"] = d.amount.where(d.event_type=="invoice",0)
    d["net"] = d.amount*d.event_type.map(reconciliation_config["signs"])
    d["reversals"] = d.gross-d.net
    d["refunds"] = d.amount.where(d.event_type=="refund",0)
    posted = d.event_type.eq("payment")
    paid_at = d.event_timestamp.where(posted).groupby([d.customer_id,d.invoice_id]).transform("min")
    flag(d,(d.reversals>0)&(d.event_timestamp<paid_at),"early reversal")
    invalid = ((groups.billed.transform("sum")<groups.gross.transform("sum")) |
               (groups.gross.transform("sum").round(2)<groups.reversals.transform("sum").round(2)) |
               (groups.event_type.transform(lambda s:(s=="invoice").sum())!=1) |
               (groups.event_type.transform(lambda s:(s=="payment").sum())>1))
    flag(d,invalid,"unbalanced invoice")
    flag(d,d.reason.ne("").groupby([d.customer_id,d.invoice_id]).transform("any"),"invoice held")
    return d


def validate(name: str, d: pd.DataFrame, tables: dict, config: dict) -> pd.DataFrame:
    """Enforce customer links, plan periods, status transitions and billing rules."""
    d = normalize_customer_identifiers(d,config["tables"][name])
    close = pd.Timestamp(config["close"],tz="UTC")
    if name=="plan_reference":
        flag(d,(d.list_price<0)|(d.effective_to<=d.effective_from),"plan period or price")
        return d
    if name=="customers":
        flag(d,d.signup_timestamp>=close,"incomplete cohort")
        return d
    signup = d.customer_id.map(tables["customers"].set_index("customer_id").signup_timestamp)
    flag(d,signup.isna(),"unknown customer")
    if name=="subscriptions":
        flag(d,(d.start_timestamp<signup)|(d.end_timestamp<=d.start_timestamp)|
             (d.subscription_status.eq("Cancelled")!=d.end_timestamp.notna()),"invalid period")
        plans = tables["plan_reference"]
        linked = d.merge(plans,on="plan_id",how="left")
        applicable = linked[linked.start_timestamp.between(linked.effective_from,linked.effective_to,inclusive="left")]
        flag(d,d.subscription_id.map(applicable.subscription_id.value_counts()).ne(1),"plan version")
        ordered = d[d.reason==""].sort_values("start_timestamp")
        prior_end = ordered.end_timestamp.fillna(close).groupby(ordered.customer_id).shift()
        if (ordered.start_timestamp<prior_end).any():
            raise ValueError("Overlapping subscription periods")
        return d
    flag(d,(d.event_timestamp<signup)|(d.event_timestamp>=close),"outside customer window")
    if name=="product_usage":
        flag(d,d.quantity<0,"negative usage")
        return d
    d = clean_billing_events(d,config)
    periods = tables["subscriptions"]
    joined = d.merge(periods,on="customer_id",how="left")
    matches = joined.event_timestamp.between(joined.start_timestamp,
                                             joined.end_timestamp.fillna(close),inclusive="left")
    flag(d,d.event_type.isin(["invoice","payment","failed"]) &
         ~d.event_id.isin(joined.loc[matches,"event_id"]),"outside subscription")
    return reconcile_billing_events(d,config)


def run_customer_analytics_pipeline(data_dir: Path, config_path: Path, output_dir: Path) -> dict:
    """Publish reconciled economics for a full subscription snapshot."""
    return execute(data_dir,config_path,output_dir,validate,analyze)
