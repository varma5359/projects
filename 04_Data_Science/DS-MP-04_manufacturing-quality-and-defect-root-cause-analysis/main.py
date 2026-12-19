import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.pipeline import run_quality_pipeline as run
from src.schema_mapping import load_config


def generate(seed: int = 42) -> tuple:
    """Construct immutable baseline and revised source snapshots."""
    rng = np.random.default_rng(seed)
    specs = load_config("config")["tables"]

    def table(name, rows):
        return pd.DataFrame(rows, columns=specs[name]["fields"])

    runs, checks, sensors, refs = [], [], [], []
    for line in range(1, 4):
        machine, product = f"M{line}", f"P{line % 2}"
        for code in ["OK", "Dent", "Scratch"]:
            refs.append([machine, f"L{line}", product, code, "C", 15, 35])
        for j in range(16):
            start = pd.Timestamp("2025-01-02 06:00:00") + pd.Timedelta(hours=12 * j)
            shift = "Day" if j % 2 == 0 else "Night"
            run = f"R{line}-{j}"
            defects = 0
            for unit in range(24):
                t = start + pd.Timedelta(minutes=10 + unit)
                bad = int(rng.random() < 0.07 + 0.05 * line)
                defects += bad
                code = rng.choice(["Dent", "Scratch"]) if bad else "OK"
                checks.append(
                    [
                        f"I{len(checks)}",
                        run,
                        str(unit),
                        t,
                        bad,
                        code,
                        rng.normal(20 + 0.35 * bad, 0.4),
                        rng.normal(10, 0.2),
                        t,
                    ]
                )
            runs.append(
                [
                    run,
                    start,
                    f"L{line}",
                    machine,
                    shift,
                    product,
                    f"B{j}",
                    24,
                    24,
                    24 - defects,
                    defects // 2,
                    defects - defects // 2,
                ]
            )
            for k in range(3):
                t = start + pd.Timedelta(minutes=15 * k)
                value = (
                    None
                    if j == 4
                    else 48
                    if j == 10 and k == 1
                    else round(rng.normal(23, 2), 2)
                )
                sensors.append(
                    [f"S{len(sensors)}", machine, t, "Temperature", value, "C", t]
                )
    sensors.extend([sensors[0], ["Bad", "M1", start, "Temperature", 30, "K", start]])
    checks.extend(
        [
            ["Unknown", "Missing", "0", start, 1, "Wrong", 21, 9, start],
            ["Conflict", "R1-0", "0", start, 0, "OK", 21, 9, start],
            ["Conflict", "R1-0", "0", start, 0, "OK", 22, 9, start],
        ]
    )
    revision = dict(
        production_runs=table("production_runs", runs),
        reference_data=table("reference_data", refs),
        inspection_events=table("inspection_events", checks),
        sensor_readings=table("sensor_readings", sensors),
    )
    base = {
        name: frame[
            ~frame.get("machine_id", frame.get("run_id")).str.startswith(("M3", "R3"))
        ].copy()
        for name, frame in revision.items()
    }
    s = revision["sensor_readings"]
    change = s.machine_id == "M3"
    s.loc[change, "reading_value"] = s.loc[change, "reading_value"] * 1.8 + 32
    s.loc[change, "unit"] = "F"
    revision["sensor_readings"] = s.rename(columns={"machine_id": "equipment_code"})
    ins = revision["inspection_events"]
    late = ins.run_id.str.startswith("R3") & (ins.index % 4 == 0)
    ins.loc[late, "received_at"] += pd.Timedelta(hours=5)
    return base, revision


def main():
    """Reprocess complete snapshots and preserve the change comparison."""
    outputs = []
    for label, tables in zip(["baseline", "revision"], generate()):
        raw = Path("data/raw") / label
        if not raw.exists():
            raw.mkdir(parents=True)
            for name, frame in tables.items():
                frame.to_csv(raw / f"{name}.csv", index=False)
        result = run(raw, "config", ".")
        print(label, result["path"])
        outputs.append(result)
    old, new = [out["results"] for out in outputs]
    comparison = old["metrics"].merge(
        new["metrics"], on="line_id", how="outer", suffixes=("_before", "_after")
    )
    pd.testing.assert_frame_equal(
        old["metrics"], new["metrics"].iloc[:2].reset_index(drop=True)
    )
    comparison.to_csv("reports/change.csv", index=False)
    Path("outputs/batches.json").write_text(
        json.dumps(
            {
                label: out["manifest"]["batch"]
                for label, out in zip(["baseline", "revision"], outputs)
            },
            indent=2,
        )
    )
    print(comparison.head().to_string(index=False))


if __name__ == "__main__":
    main()
