import pandas as pd

from main import generate, run


def test_replay(tmp_path):
    source = tmp_path / "raw"
    source.mkdir()
    revised = generate()[1]
    for name, frame in generate()[1].items():
        pd.testing.assert_frame_equal(frame, revised[name])
        frame.to_csv(source / f"{name}.csv", index=False)
    first = run(source, "config", tmp_path / "out")
    second = run(source, "config", tmp_path / "out")
    assert first["path"] == second["path"]
    for name, frame in first["results"].items():
        pd.testing.assert_frame_equal(frame, second["results"][name])
    counts = pd.read_csv(first["path"] / "reconciliation.csv")
    assert (counts.input == counts.accepted + counts.rejected + counts.duplicates).all()
    assert counts.duplicates.sum() and counts.rejected.sum()
    bad = pd.read_csv(first["quarantine"] / "quarantine.csv")
    assert bad[["reason", "row_number", "batch", "original"]].notna().all().all()

    bills = first["tables"]["billing_events"]
    assert len(first["tables"]["product_usage"]) == 469
    assert bills.late.sum() == 1
    assert bills.customer_id.str.len().eq(5).all()
    assert bills[bills.event_type == "failed"].net.sum() == 0
    assert bills[bills.event_type == "credit_note"].net.sum() == -4
    assert "conflicting key" in bad.reason.str.cat()
    facts = first["results"]["customer_month"]
    assert not facts.duplicated(["customer_id", "month"]).any()
    assert facts.quantity.isna().any() and facts.quantity.eq(0).any()
    assert facts.reactivated.sum() > 0
    assert facts.net.sum() == bills.net.sum()
    assert len(first["results"]["observed"]) == 120
