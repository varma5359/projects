from pathlib import Path

import numpy as np
import pandas as pd

from src.validation import NUMBERS, RULES, validate_encounter_records


def generate(path, seed=29):
    """Generate adult episodes with repeats and informative loss to follow-up."""
    rng = np.random.default_rng(seed)
    rows, links = [], []
    for i in range(1200):
        age = rng.choice(["18-44", "45-64", "65+"])
        sex = rng.choice(["F", "M", "Unknown"], p=[0.49, 0.49, 0.02])
        for j in range(1 + int(i % 5 == 0)):
            start = pd.Timestamp("2024-01-01") + pd.Timedelta(
                days=int(rng.integers(200)) + j * 220
            )
            days = 1 + rng.poisson(4)
            burden = rng.poisson(1 + (age == "65+"))
            prior = rng.poisson(0.8)
            follow = int(rng.random() > 0.05 + 0.04 * burden)
            risk = 1 / (1 + np.exp(3 - 0.35 * burden - 0.3 * prior - 0.08 * days))
            status = rng.choice(
                ["Home", "Support", "Transfer", "Death"], p=[0.7, 0.2, 0.08, 0.02]
            )
            key = f"E{len(rows)}"
            rows.append(
                [
                    key,
                    f"P{i}",
                    start.date(),
                    (start + pd.Timedelta(days=days)).date(),
                    age,
                    sex,
                    rng.choice(["Urgent", "Scheduled"]),
                    days,
                    status,
                    prior,
                    burden if rng.random() > 0.07 else None,
                    int(rng.random() < risk) if follow else None,
                    follow,
                ]
            )
            links.append([key, "AB"[i % 2]])
    d = pd.DataFrame(rows, columns=list(RULES))
    d.loc[0, "length_of_stay_days"] = -1
    d = pd.concat([d, d.iloc[[1]]])
    dictionary = []
    for name, description in {
        **RULES,
        "facility_id": "A|B",
        "facility_type": "General|Regional",
        "region_group": "East|West",
    }.items():
        kind = (
            "integer"
            if name in NUMBERS
            else "ISO date"
            if name.endswith("_date")
            else "text"
        )
        allowed = description if "|" in description else kind
        if name in NUMBERS:
            allowed = "0|1" if name in NUMBERS[-2:] else ">=0"
        note = {"comorbidity_count": "Unknown", "readmitted_30d": "No follow-up"}.get(
            name, "Required"
        )
        dictionary.append(
            [
                name,
                name.replace("_", " ") if "|" in description else description,
                kind,
                allowed,
                note,
            ]
        )
    path.mkdir(parents=True)
    d.to_csv(path / "discharges.csv", index=False)
    pd.DataFrame(links, columns=["encounter_id", "facility_id"]).to_csv(
        path / "encounter_facility.csv", index=False
    )
    pd.DataFrame(
        [["A", "General", "East"], ["B", "Regional", "West"]],
        columns=["facility_id", "facility_type", "region_group"],
    ).to_csv(path / "facility.csv", index=False)
    pd.DataFrame(
        dictionary,
        columns=[
            "field_name",
            "definition",
            "type",
            "allowed_values",
            "missingness_note",
        ],
    ).to_csv(path / "data_dictionary.csv", index=False)


def load_healthcare_data(data_dir):
    """Load the four sources and enforce required headers and link cardinality."""
    tables = {}
    for name, fields in {
        "discharges": list(RULES),
        "facility": ["facility_id", "facility_type", "region_group"],
        "encounter_facility": ["encounter_id", "facility_id"],
        "data_dictionary": [
            "field_name",
            "definition",
            "type",
            "allowed_values",
            "missingness_note",
        ],
    }.items():
        frame = pd.read_csv(Path(data_dir) / f"{name}.csv")
        if not set(fields).issubset(frame):
            raise ValueError(f"Missing {name} fields")
        if name != "discharges" and (
            frame.isna().any().any() or frame[fields[0]].duplicated().any()
        ):
            raise ValueError(f"Invalid {name} dimension")
        tables[name] = frame
    if not set(RULES).issubset(tables["data_dictionary"].field_name):
        raise ValueError("Incomplete discharge dictionary")
    sites = tables["facility"]
    if (
        not sites.facility_type.isin(["General", "Regional"]).all()
        or not sites.region_group.isin(["East", "West"]).all()
    ):
        raise ValueError("Unknown facility category")
    links = tables["encounter_facility"]
    if not links.facility_id.isin(tables["facility"].facility_id).all():
        raise ValueError("Unknown facility")
    if not tables["discharges"].encounter_id.isin(links.encounter_id).all():
        raise ValueError("Encounter without facility")
    return tables


def define_readmission_cohort(discharge_df):
    """Select first valid community discharge before checking outcome availability."""
    d = discharge_df
    eligible = d[
        ~validate_encounter_records(d).any(axis=1)
        & d.discharge_disposition.isin(["Home", "Support"])
    ]
    index = eligible.sort_values(["discharge_date", "encounter_id"]).drop_duplicates(
        "patient_key"
    )
    return index[index.followup_observed.eq(1)].copy()
