"""Starter scaffold for customer-level RFM analysis. Complete the TODOs."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)

customers = pd.read_csv(DATA / "customers.csv", parse_dates=["signup_date"])
transactions = pd.read_csv(
    DATA / "transactions.csv",
    parse_dates=["transaction_date"],
)

print("Customers:", customers.shape)
print("Transactions:", transactions.shape)
print(transactions.isna().sum())

# TODO 1: Check unique transaction IDs and unmatched customer IDs.
# TODO 2: Document the transaction grain and any cleaning decisions.
# TODO 3: Choose and explain a fixed analysis reference date.
REFERENCE_DATE = pd.Timestamp("2025-10-01")

# TODO 4: Aggregate transaction lines to one row per customer.
# Required feature ideas: most recent purchase date, transaction count,
# total net spend and total quantity.
customer_features = pd.DataFrame()

# TODO 5: Calculate recency in days and inspect feature distributions.
# TODO 6: Define transparent RFM scores or business-rule segments.
# TODO 7: Merge segment labels to the customer profile table.
# TODO 8: Save a customer-level output and create at least two charts.

# Example output locations:
# customer_features.to_csv(OUTPUT / "customer_segments.csv", index=False)
# plt.savefig(OUTPUT / "segment_comparison.png", dpi=150, bbox_inches="tight")
