import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.pipeline import run_market_data_pipeline as run
from src.schema import load_config


def generate(seed: int = 42) -> tuple:
    """Construct immutable baseline and revised source snapshots."""
    rng = np.random.default_rng(seed)
    specs = load_config("config")["tables"]

    def table(name, rows):
        return pd.DataFrame(rows, columns=specs[name]["fields"])

    days = pd.date_range("2025-01-01", periods=120)
    assets = table(
        "asset_reference", [[a, "Index " + a, "Equity", "USD", "SIM"] for a in "ABC"]
    )
    calendar = table(
        "market_calendar", [["SIM", t.date(), int(t.weekday() < 5)] for t in days]
    )
    weights = table(
        "portfolio_weights",
        [
            ["Core", a, w, start, end]
            for start, end, mix in [
                ("2025-01-01", "2025-02-28", [0.5, 0.3, 0.2]),
                ("2025-03-01", "2025-04-30", [0.3, 0.3, 0.4]),
            ]
            for a, w in zip("ABC", mix)
        ],
    )
    rows = []
    for a in "ABC":
        level = 100
        for j, t in enumerate(days[days.weekday < 5]):
            level *= 1 + rng.normal(0.0003, 0.013)
            if a == "B" and j == 33:
                level *= 0.79
            if a == "C" and j in [12, 13, 14]:
                continue
            rows.append(
                [t.date(), a, round(level, 4), "USD", "P1" if a == "A" else "P2"]
            )
    rows.extend(
        [
            rows[0],
            ["2025-01-04", "A", 34, "USD", "P1"],
            ["2025-01-20", "C", "bad", "USD", "P2"],
            ["2025-01-18", "Z", 0, "EUR", "P1"],
        ]
    )
    prices = table("market_prices", rows)
    base = dict(
        asset_reference=assets,
        market_calendar=calendar,
        portfolio_weights=weights,
        market_prices=prices,
    )
    revised = prices.rename(
        columns={"observation_date": "session_date", "asset_id": "ticker"}
    )
    revised["session_date"] = pd.to_datetime(
        revised.session_date.astype(str)
    ).dt.strftime("%d/%m/%Y")
    revised.insert(0, "adjusted_volume", rng.integers(100, 500, len(prices)))
    revised.iloc[-4] = revised.iloc[0]
    return base, dict(base, market_prices=revised)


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
    comparison = old["sensitivity"].merge(
        new["sensitivity"],
        on=["portfolio", "policy", "window", "mix"],
        suffixes=("_before", "_after"),
    )
    pd.testing.assert_frame_equal(old["risk"], new["risk"])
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
