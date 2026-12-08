"""Starter scaffold for campaign metrics and experiment analysis."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)
campaigns = pd.read_csv(DATA / "campaigns.csv", parse_dates=["start_date", "end_date"])
exposures = pd.read_csv(DATA / "exposures.csv", parse_dates=["exposure_date"])
orders = pd.read_csv(DATA / "orders.csv", parse_dates=["order_date"])
# TODO: validate keys; aggregate exposures and orders to campaign grain;
# calculate CPA and ROAS with explicit denominators; define the experiment
# unit and outcome; calculate group rates and uncertainty; document limits.
print(campaigns.shape, exposures.shape, orders.shape)
