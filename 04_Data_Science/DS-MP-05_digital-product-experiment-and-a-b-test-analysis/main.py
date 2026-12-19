import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.pipeline import run_customer_analytics_pipeline as run
from src.schema_mapping import load_config


def generate(seed: int = 42) -> tuple:
    """Construct immutable baseline and revised source snapshots."""
    rng = np.random.default_rng(seed)
    specs = load_config("config")["tables"]

    def table(name, rows):
        return pd.DataFrame(rows, columns=specs[name]["fields"])

    customers, subs, bills, usage = [], [], [], []
    plans = table(
        "plan_reference",
        [
            ["A", "Basic", 20, "USD", "2025-01-01", "2026-01-01"],
            ["B", "Plus", 40, "USD", "2025-01-01", "2026-01-01"],
        ],
    )

    def bill(invoice, customer, event, stamp, amount, delay=0):
        status = "failed" if event == "failed" else "posted"
        bills.append(
            [
                f"E{len(bills)}",
                invoice,
                customer,
                event,
                stamp,
                amount,
                "USD",
                status,
                stamp + pd.Timedelta(days=delay),
            ]
        )

    for i in range(180):
        key = f"{i:05}"
        channel = "Organic" if i % 2 == 0 else "Partner"
        start = pd.Timestamp(2025, 1 + i // 30, 1)
        customers.append(
            [key, start, channel, "US", "Personal" if i % 3 else "Business"]
        )
        plan, rate = ("A", 20) if i % 3 else ("B", 40)
        months = 7 - start.month
        duration = min(
            months, int(rng.geometric(0.15 if channel == "Organic" else 0.3))
        )
        if i == 0:
            duration = months
        periods = [(0, duration)]
        if duration + 1 < months and i % 4 == 0:
            periods.append((duration + 1, months))
        for first, last in periods:
            end = start + pd.DateOffset(months=last) if last < months else None
            subs.append(
                [
                    f"S{len(subs)}",
                    key,
                    plan,
                    start + pd.DateOffset(months=first),
                    end,
                    "Cancelled" if end else "Active",
                    "Monthly",
                ]
            )
            for j in range(first, last):
                t = start + pd.DateOffset(months=j)
                inv = f"{key}-{j}"
                bill(inv, key, "invoice", t, rate)
                failed = i > 0 and rng.random() < 0.06
                bill(inv, key, "failed" if failed else "payment", t, rate)
                if not failed and i % 17 == 1:
                    bill(inv, key, "refund", t, 5)
                if not failed and i % 29 == 3:
                    bill(inv, key, "chargeback", t, rate)
                usage.append(
                    [
                        f"U{len(usage)}",
                        key,
                        t,
                        "Visit",
                        None if i % 19 == 0 else rng.poisson(3),
                    ]
                )
    stamp = pd.Timestamp("2025-02-10")
    bills.extend(
        [
            bills[0],
            ["Bad", "X", "unknown", "payment", stamp, "bad", "EUR", "posted", stamp],
            ["Conflict", "X", "00001", "payment", stamp, 7, "USD", "posted", stamp],
            ["Conflict", "X", "00001", "payment", stamp, 9, "USD", "posted", stamp],
        ]
    )
    base = dict(
        customers=table("customers", customers),
        subscriptions=table("subscriptions", subs),
        plan_reference=plans,
        billing_events=table("billing_events", list(bills)),
        product_usage=table("product_usage", usage),
    )
    bill("00000-1", "00000", "refund", stamp, 12, 55)
    bill("00000-0", "00000", "credit_note", stamp, 4)
    changed = table("billing_events", bills).rename(
        columns={"customer_id": "client_id"}
    )
    changed["amount"] = changed.amount.map(
        lambda x: f"{x},00" if isinstance(x, int) else x
    )
    return base, dict(base, billing_events=changed)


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
    comparison = old["retention"].merge(
        new["retention"], on=["cohort", "age"], suffixes=("_before", "_after")
    )
    delta = comparison.net_after - comparison.net_before
    assert np.isclose(delta.sum(), -16) and (delta != 0).sum() == 1
    assert comparison.payers_before.equals(comparison.payers_after)
    comparison["correction"] = delta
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
