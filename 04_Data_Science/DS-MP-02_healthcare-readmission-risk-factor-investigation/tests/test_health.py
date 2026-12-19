import pandas as pd
import pytest

from src.cohort import define_readmission_cohort, generate, load_healthcare_data
from src.statistics import build_adjusted_association_model, calculate_readmission_rate
from src.validation import validate_encounter_records


def test_rates():
    d = pd.DataFrame({"readmitted_30d": [1] * 5 + [0] * 15})
    assert calculate_readmission_rate(d).rate.iloc[0] == 0.25
    for n in [0, 19]:
        assert calculate_readmission_rate(d.iloc[:n]).suppressed.iloc[0]


def test_selection(tmp_path):
    generate(tmp_path / "a")
    generate(tmp_path / "b")
    d = load_healthcare_data(tmp_path / "a")["discharges"]
    assert d.equals(load_healthcare_data(tmp_path / "b")["discharges"])
    flags = validate_encounter_records(d)
    assert flags.duplicate.sum() == 2 and flags.dates.sum() == 1
    person = d.iloc[[2, 3]].copy()
    person["patient_key"] = "same"
    person["discharge_disposition"] = "Home"
    person = person.sort_values("discharge_date")
    person["followup_observed"] = [0, 1]
    person["readmitted_30d"] = [None, 1]
    assert define_readmission_cohort(person).empty
    cohort = define_readmission_cohort(d)
    assert cohort.patient_key.is_unique
    assert calculate_readmission_rate(
        cohort.query("discharge_disposition=='Home'")
    ).n.iloc[0] < len(cohort)
    with pytest.raises(ValueError):
        build_adjusted_association_model(cohort.iloc[:2])
    d.loc[2, "encounter_id"] = "unlinked"
    d.to_csv(tmp_path / "a/discharges.csv", index=False)
    with pytest.raises(ValueError):
        load_healthcare_data(tmp_path / "a")
