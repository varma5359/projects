import json
import pandas as pd
import pytest
from main import generate, run
from src.intake import normalize_column_names, load_source_file, prepare


def test_contract(tmp_path):
    df = pd.DataFrame(columns=[" X! ", "NEW"])
    assert list(normalize_column_names(df, {"x":"id"})) == ["id","new"]
    with pytest.raises(ValueError):
        normalize_column_names(df,{"x":"new"})
    for payload in ["", "a,b\n1,2,3", "x,x\n1,2"]:
        p = tmp_path/"bad.csv"
        p.write_text(payload)
        with pytest.raises(ValueError):
            load_source_file(p,{})
    config = json.loads(open("config.json").read())
    with pytest.raises(ValueError, match="missing"):
        prepare(df,next(iter(config["tables"])),config,"test")


def test_replay(tmp_path):
    source = tmp_path/"raw"
    source.mkdir()
    revised = generate()[1]
    for name, frame in generate()[1].items():
        pd.testing.assert_frame_equal(frame,revised[name])
        frame.to_csv(source/f"{name}.csv",index=False)
    first = run(source,"config.json",tmp_path/"out")
    second = run(source,"config.json",tmp_path/"out")
    assert first["path"] == second["path"]
    for name, frame in first["results"].items():
        pd.testing.assert_frame_equal(frame,second["results"][name])
    counts = pd.read_csv(first["path"]/"reconciliation.csv")
    assert (counts.input == counts.accepted+counts.rejected+counts.duplicates).all()
    assert counts.duplicates.sum() and counts.rejected.sum()
    bad = pd.read_csv(first["path"]/"quarantine.csv")
    assert bad[["reason","row_number","batch","original"]].notna().all().all()

    bills = first["tables"]["billing_events"]
    assert len(first["tables"]["product_usage"])==469
    assert bills.late.sum()==1
    assert bills.customer_id.str.len().eq(5).all()
    assert bills[bills.event_type=="failed"].net.sum()==0
    assert bills[bills.event_type=="credit_note"].net.sum()==-4
    assert "conflicting key" in bad.reason.str.cat()
    facts = first["results"]["customer_month"]
    assert not facts.duplicated(["customer_id","month"]).any()
    assert facts.quantity.isna().any() and facts.quantity.eq(0).any()
    assert facts.reactivated.sum()>0
    assert facts.net.sum()==bills.net.sum()
    assert len(first["results"]["observed"])==120


from src.pipeline import reconcile_billing_events, normalize_customer_identifiers
from src.economics import estimate_customer_value, calculate_cohort_retention, summarize


def test_invoice():
    d = pd.DataFrame({"customer_id":[" 001 "]*3,"invoice_id":"I","event_id":["a","b","c"],
        "event_type":["invoice","payment","refund"],"amount":[10,10,11],
        "event_timestamp":pd.to_datetime(["2025-01-01","2025-01-02","2025-02-01"]),"reason":""})
    d = normalize_customer_identifiers(d,{"key":["event_id"]})
    assert d.customer_id.iloc[0]=="001"
    cfg = json.loads(open("config.json").read())
    assert reconcile_billing_events(d,cfg).reason.ne("").all()
    d.loc[2,"amount"] = 8
    paid = reconcile_billing_events(d,cfg)
    assert paid.net.sum()==2 and paid.net.iloc[2]==-8


def test_cohort():
    d = pd.DataFrame(dict(customer_id=["01","02","01"],cohort="Jan",age=[0,0,1],
            acquisition_channel="Partner",net=[10,0,-2],gross=[10,0,0],refunds=[0,0,2],
            cancellations=0,reactivated=0,payer=[True,False,False]))
    assert calculate_cohort_retention(d.iloc[:2]).retention.iloc[0]==.5
    value = estimate_customer_value(d,{"months":2,"cost":.2})
    assert value.value.tolist()==[6]
    assert summarize(value,20).empty
