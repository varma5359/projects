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

    tables = first["tables"]
    assert tables["inspection_events"].late.sum() == 96
    assert "unknown unit" in bad.reason.str.cat()
    assert "conflicting key" in bad.reason.str.cat()
    assert first["results"]["runs"].outage.sum() == 3
    assert tables["sensor_readings"].outlier.sum() == 3
    assert first["results"]["units"].shape[0] == 48 * 24
