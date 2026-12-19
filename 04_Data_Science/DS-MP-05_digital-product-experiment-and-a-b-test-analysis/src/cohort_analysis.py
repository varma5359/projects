import numpy as np
import pandas as pd


def calculate_cohort_retention(customer_month_df: pd.DataFrame) -> pd.DataFrame:
    """Paying share of all original signups at each fully observed age."""
    if customer_month_df.duplicated(["customer_id", "age"]).any():
        raise ValueError("Duplicate customer age")
    denominators = (
        customer_month_df[customer_month_df.age == 0]
        .groupby("cohort")
        .customer_id.nunique()
    )
    observed = (
        customer_month_df.groupby(["cohort", "age"]).customer_id.nunique().reset_index()
    )
    if observed.customer_id.ne(observed.cohort.map(denominators)).any():
        raise ValueError("Incomplete signup denominator")
    return (
        customer_month_df.groupby(["cohort", "age"], as_index=False)
        .agg(
            signups=("customer_id", "nunique"),
            payers=("payer", "sum"),
            net=("net", "sum"),
            cancellations=("cancellations", "sum"),
            reactivations=("reactivated", "sum"),
        )
        .assign(retention=lambda d: d.payers / d.signups.replace(0, np.nan))
    )
