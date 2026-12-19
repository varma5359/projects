from pathlib import Path
import numpy as np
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
    "followup_observed": "Complete 30 day observation"
}
NUMBERS = ["length_of_stay_days", "prior_admissions_12m", "comorbidity_count",
           "readmitted_30d", "followup_observed"]


def generate(path, seed=29):
    """Generate adult episodes with repeats and informative loss to follow-up."""
    rng = np.random.default_rng(seed)
    rows, links = [], []
    for i in range(1200):
        age = rng.choice(["18-44", "45-64", "65+"])
        sex = rng.choice(["F", "M", "Unknown"], p=[.49, .49, .02])
        for j in range(1 + int(i % 5 == 0)):
            start = pd.Timestamp("2024-01-01") + pd.Timedelta(days=int(rng.integers(200))+j*220)
            days = 1+rng.poisson(4)
            burden = rng.poisson(1+(age == "65+"))
            prior = rng.poisson(.8)
            follow = int(rng.random() > .05+.04*burden)
            risk = 1/(1+np.exp(3-.35*burden-.3*prior-.08*days))
            status = rng.choice(["Home", "Support", "Transfer", "Death"], p=[.7,.2,.08,.02])
            key = f"E{len(rows)}"
            rows.append([key, f"P{i}", start.date(), (start+pd.Timedelta(days=days)).date(),
                         age, sex, rng.choice(["Urgent","Scheduled"]), days, status, prior,
                         burden if rng.random()>.07 else None,
                         int(rng.random()<risk) if follow else None, follow])
            links.append([key, "AB"[i%2]])
    d = pd.DataFrame(rows, columns=list(RULES))
    d.loc[0, "length_of_stay_days"] = -1
    d = pd.concat([d, d.iloc[[1]]])
    dictionary = []
    for name, description in {**RULES, "facility_id":"A|B", "facility_type":"General|Regional",
                              "region_group":"East|West"}.items():
        kind = "integer" if name in NUMBERS else "ISO date" if name.endswith("_date") else "text"
        allowed = description if "|" in description else kind
        if name in NUMBERS:
            allowed = "0|1" if name in NUMBERS[-2:] else ">=0"
        note = {"comorbidity_count":"Unknown", "readmitted_30d":"No follow-up"}.get(name,"Required")
        dictionary.append([name, name.replace("_"," ") if "|" in description else description,
                           kind, allowed, note])
    path.mkdir(parents=True)
    d.to_csv(path/"discharges.csv", index=False)
    pd.DataFrame(links, columns=["encounter_id","facility_id"]).to_csv(path/"encounter_facility.csv", index=False)
    pd.DataFrame([["A","General","East"],["B","Regional","West"]],
                 columns=["facility_id","facility_type","region_group"]).to_csv(path/"facility.csv", index=False)
    pd.DataFrame(dictionary, columns=["field_name","definition","type","allowed_values","missingness_note"]
                 ).to_csv(path/"data_dictionary.csv", index=False)


def load_healthcare_data(data_dir):
    """Load the four sources and enforce required headers and link cardinality."""
    tables = {}
    for name, fields in {"discharges":list(RULES), "facility":["facility_id","facility_type","region_group"],
            "encounter_facility":["encounter_id","facility_id"],
            "data_dictionary":["field_name","definition","type","allowed_values","missingness_note"]}.items():
        frame = pd.read_csv(Path(data_dir)/f"{name}.csv")
        if not set(fields).issubset(frame):
            raise ValueError(f"Missing {name} fields")
        if name != "discharges" and (frame.isna().any().any() or frame[fields[0]].duplicated().any()):
            raise ValueError(f"Invalid {name} dimension")
        tables[name] = frame
    links = tables["encounter_facility"]
    if not links.facility_id.isin(tables["facility"].facility_id).all():
        raise ValueError("Unknown facility")
    if not tables["discharges"].encounter_id.isin(links.encounter_id).all():
        raise ValueError("Encounter without facility")
    return tables


def validate_encounter_records(df):
    """Return row flags for all episodes, including both sides of duplicate keys."""
    flags = pd.DataFrame(index=df.index)
    flags["duplicate"] = df.encounter_id.duplicated(False)
    flags["missing"] = df.drop(columns=["readmitted_30d","comorbidity_count"]).isna().any(axis=1)
    for name, rule in RULES.items():
        if "|" in rule:
            flags[name] = ~df[name].isin(rule.split("|"))
    for name in NUMBERS:
        values = pd.to_numeric(df[name], errors="coerce")
        flags[name] = (values.isna() & df[name].notna()) | (values < 0) | (values % 1 > 0)
    elapsed = (pd.to_datetime(df.discharge_date, errors="coerce") -
               pd.to_datetime(df.admission_date, errors="coerce")).dt.days
    flags["dates"] = elapsed.ne(df.length_of_stay_days) | elapsed.lt(1)
    flags["outcome"] = (~df.followup_observed.isin([0,1]) |
        (df.followup_observed.eq(1) != df.readmitted_30d.isin([0,1])) |
        (df.followup_observed.eq(0) & df.readmitted_30d.notna()))
    return flags


def define_readmission_cohort(discharge_df):
    """Select first valid community discharge before checking outcome availability."""
    d = discharge_df
    eligible = d[~validate_encounter_records(d).any(axis=1) &
                 d.discharge_disposition.isin(["Home","Support"])]
    index = eligible.sort_values(["discharge_date","encounter_id"]).drop_duplicates("patient_key")
    return index[index.followup_observed.eq(1)].copy()


def audit_missingness(df):
    """Count missing fields overall and by facility."""
    rows = []
    for key, part in [("All",df), *df.groupby("facility_id")]:
        for col in part:
            rows.append([key,col,len(part),part[col].isna().sum(),100*part[col].isna().mean()])
    return pd.DataFrame(rows, columns=["site","field","rows","missing","percent"])
