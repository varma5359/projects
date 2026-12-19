from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from src.cohort import define_readmission_cohort, generate, load_healthcare_data
from src.reporting import export_healthcare_report
from src.statistics import (
    build_adjusted_association_model,
    calculate_readmission_rate,
    compare_risk_factors,
)
from src.validation import audit_missingness, validate_encounter_records


def main():
    """Audit source attrition and publish retrospective person-level evidence."""
    raw = Path("data/raw")
    if not raw.exists():
        generate(raw)
    t = load_healthcare_data(raw)
    d = (
        t["discharges"]
        .merge(t["encounter_facility"], validate="m:1")
        .merge(t["facility"], validate="m:1")
    )
    flags = validate_encounter_records(d)
    valid = d[~flags.any(axis=1)]
    community = valid[valid.discharge_disposition.isin(["Home", "Support"])]
    cohort = define_readmission_cohort(d)
    cohort["stay"] = cohort.length_of_stay_days.gt(5).map({True: "6+", False: "1-5"})
    cohort["burden"] = (
        pd.cut(cohort.comorbidity_count, [-1, 0, 2, 100], labels=["0", "1-2", "3+"])
        .astype("string")
        .fillna("Unknown")
    )
    flow = pd.DataFrame(
        {
            "stage": ["source", "linked", "valid", "community", "index", "observed"],
            "count": [
                len(t["discharges"]),
                len(d),
                len(valid),
                len(community),
                community.patient_key.nunique(),
                len(cohort),
            ],
        }
    )
    rates = compare_risk_factors(
        cohort, ["age_band", "stay", "discharge_disposition", "burden", "facility_id"]
    )
    model = build_adjusted_association_model(cohort)
    overall = calculate_readmission_rate(cohort)
    home = calculate_readmission_rate(cohort[cohort.discharge_disposition == "Home"])
    processed = Path("data/processed")
    processed.mkdir(parents=True, exist_ok=True)
    cohort.drop(
        columns=["encounter_id", "patient_key", "admission_date", "discharge_date"]
    ).to_csv(processed / "index_cohort.csv", index=False)
    export_healthcare_report(
        dict(
            flow=flow,
            flags=flags.sum().reset_index(name="rows"),
            missingness=audit_missingness(d),
            overall=overall,
            rates=rates,
            adjusted=model,
            home_only=home,
        ),
        "reports",
    )
    visible = rates[~rates.suppressed]
    plt.figure(figsize=(8, 6))
    plt.errorbar(
        visible.rate,
        visible.factor + " / " + visible.level,
        xerr=[visible.rate - visible.low, visible.high - visible.rate],
        fmt="o",
    )
    plt.xlabel("Observed 30-day proportion and 95% Wilson interval")
    plt.tight_layout()
    plt.savefig("reports/rates.png")
    print(flow, overall, home, model.round(4).to_string(index=False), sep="\n")


if __name__ == "__main__":
    main()
