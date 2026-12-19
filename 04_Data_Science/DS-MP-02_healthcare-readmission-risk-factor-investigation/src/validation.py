import pandas as pd

RULES = {
    "encounter_id": "Unique inpatient encounter",
    "patient_key": "Synthetic person key",
    "admission_date": "Inpatient start date",
    "discharge_date": "Inpatient end date",
    "age_band": "18-44|45-64|65+",
    "sex_category": "F|M|Unknown",
    "admission_type": "Urgent|Scheduled",
    "length_of_stay_days": "Whole elapsed days",
    "discharge_disposition": "Home|Support|Transfer|Death",
    "prior_admissions_12m": "Prior inpatient count over 12 months",
    "comorbidity_count": "Recorded condition count",
    "readmitted_30d": "Unplanned inpatient return within days 1-30",
    "followup_observed": "Complete 30 day observation",
}


NUMBERS = [
    "length_of_stay_days",
    "prior_admissions_12m",
    "comorbidity_count",
    "readmitted_30d",
    "followup_observed",
]


def validate_encounter_records(df):
    """Return row flags for all episodes, including both sides of duplicate keys."""
    flags = pd.DataFrame(index=df.index)
    flags["duplicate"] = df.encounter_id.duplicated(False)
    flags["missing"] = (
        df.drop(columns=["readmitted_30d", "comorbidity_count"]).isna().any(axis=1)
    )
    for name, rule in RULES.items():
        if "|" in rule:
            flags[name] = ~df[name].isin(rule.split("|"))
    for name in NUMBERS:
        values = pd.to_numeric(df[name], errors="coerce")
        flags[name] = (
            (values.isna() & df[name].notna()) | (values < 0) | (values % 1 > 0)
        )
    elapsed = (
        pd.to_datetime(df.discharge_date, errors="coerce")
        - pd.to_datetime(df.admission_date, errors="coerce")
    ).dt.days
    flags["dates"] = elapsed.ne(df.length_of_stay_days) | elapsed.lt(1)
    flags["outcome"] = (
        ~df.followup_observed.isin([0, 1])
        | (df.followup_observed.eq(1) != df.readmitted_30d.isin([0, 1]))
        | (df.followup_observed.eq(0) & df.readmitted_30d.notna())
    )
    return flags


def audit_missingness(df):
    """Count missing fields overall and by facility."""
    rows = []
    for key, part in [("All", df), *df.groupby("facility_id")]:
        for col in part:
            rows.append(
                [
                    key,
                    col,
                    len(part),
                    part[col].isna().sum(),
                    100 * part[col].isna().mean(),
                ]
            )
    return pd.DataFrame(rows, columns=["site", "field", "rows", "missing", "percent"])
