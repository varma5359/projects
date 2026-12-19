from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


def month(series: pd.Series) -> pd.Series:
    """Return UTC calendar month labels."""
    return series.dt.tz_convert(None).dt.to_period("M")


def build_customer_month_facts(customers: pd.DataFrame, subscriptions: pd.DataFrame,
                               billing: pd.DataFrame, usage: pd.DataFrame) -> pd.DataFrame:
    """Generate a complete signup-to-close grid before joining monthly summaries."""
    d = customers[["customer_id","acquisition_channel","customer_type"]].copy()
    d["cohort"] = month(customers.signup_timestamp)
    end = customers.attrs["last_month"]
    d["month"] = [pd.period_range(c,end,freq="M") for c in d.cohort]
    grid = d.explode("month")
    grid["age"] = grid.month.astype(int)-grid.cohort.astype(int)
    key = ["customer_id","month"]
    amounts = ["billed","gross","reversals","refunds","net"]
    b = billing.assign(month=month(billing.event_timestamp)).groupby(key)[amounts].sum()
    u = usage.assign(month=month(usage.event_timestamp)).groupby(key).quantity.sum(min_count=1)
    periods = subscriptions.sort_values("start_timestamp").copy()
    periods["month"] = month(periods.start_timestamp)
    periods["reactivated"] = periods.customer_id.duplicated()
    reactivations = periods.groupby(key).reactivated.sum()
    periods["month"] = month(periods.end_timestamp)
    churn = periods.groupby(key).size().rename("cancellations")
    out = grid.join(b,on=key,validate="1:1").join(u,on=key,validate="1:1")
    out = out.join(reactivations,on=key).join(churn,on=key)
    # Complete ledger assumption applies only to absence of accepted events.
    zero = amounts+["reactivated","cancellations"]
    out[zero] = out[zero].fillna(0)
    out["payer"] = out.gross>0
    if out.duplicated(key).any() or not np.allclose(out[amounts].sum(),billing[amounts].sum(),rtol=0,atol=.005):
        raise ValueError("Monthly ledger mismatch")
    return out


def calculate_cohort_retention(customer_month_df: pd.DataFrame) -> pd.DataFrame:
    """Paying share of all original signups at each fully observed age."""
    return customer_month_df.groupby(["cohort","age"],as_index=False).agg(
        signups=("customer_id","nunique"),payers=("payer","sum"),net=("net","sum"),
        cancellations=("cancellations","sum"),reactivations=("reactivated","sum")
    ).assign(retention=lambda d:d.payers/d.signups.replace(0,np.nan))


def estimate_customer_value(customer_month_df: pd.DataFrame, assumptions: dict) -> pd.DataFrame:
    """Sum fixed-window observed contribution among mature customers only."""
    window = assumptions["months"]
    d = customer_month_df[customer_month_df.age<window]
    out = d.groupby(["customer_id","acquisition_channel"]).agg(
        observed=("age","nunique"),paid_months=("payer","sum"),net=("net","sum"),
        gross=("gross","sum"),refunds=("refunds","sum")).reset_index()
    out = out[out.observed==window].copy()
    if assumptions.get("require_payment"):
        out = out[out.paid_months>0].copy()
    out["value"] = out.net-assumptions["cost"]*out.gross+out.refunds*assumptions.get("ignore_refunds",0)
    out["repeat"] = out.paid_months>=2
    return out


def summarize(values: pd.DataFrame, minimum: int) -> pd.DataFrame:
    """Customer-level mean t intervals and independent-channel Welch contrast."""
    rows = []
    samples = []
    for key,part in values.groupby("acquisition_channel"):
        x = part.value
        if len(x)<minimum:
            continue
        samples.append(x)
        half = stats.t.ppf(.975,len(x)-1)*x.sem()
        rows.append(dict(channel=key,n=len(x),mean=x.mean(),low=x.mean()-half,high=x.mean()+half,
                         median_net=part.net.median(),p90_net=part.net.quantile(.9),repeat=part.repeat.mean()))
    if len(samples)==2:
        x,y = samples
        ci = stats.ttest_ind(x,y,equal_var=False).confidence_interval()
        rows.append(dict(channel="Organic minus Partner",n=len(x)+len(y),mean=x.mean()-y.mean(),
                         low=ci.low,high=ci.high))
    return pd.DataFrame(rows)


def analyze(tables: dict, config: dict, folder: Path) -> dict:
    """Compare contribution scenarios and chart retention with censored cells blank."""
    customers = tables["customers"].copy()
    customers.attrs["last_month"] = pd.Period(config["close"],freq="M")-1
    facts = build_customer_month_facts(customers,tables["subscriptions"],
                                        tables["billing_events"],tables["product_usage"])
    retention = calculate_cohort_retention(facts)
    scenarios = {"base":{},"high_cost":{"cost":.45},"no_refunds":{"ignore_refunds":1},
                 "short":{"months":2},"paid":{"require_payment":True}}
    segments = []
    for name,changes in scenarios.items():
        assumptions = {"months":3,"cost":config["cost"],**changes}
        values = estimate_customer_value(facts,assumptions)
        if name=="base":
            primary = values
        segments.append(summarize(values,config["min_segment"]).assign(scenario=name))
    retention.pivot(index="age",columns="cohort",values="retention").plot(
        marker="o",ylabel="Share of original signups paying",ylim=(0,1.05))
    plt.tight_layout()
    plt.savefig(folder/"retention.png")
    plt.close()
    return dict(customer_month=facts,retention=retention,observed=primary,segments=pd.concat(segments))
