"""Generate a neutral synthetic dataset so the app is demo-able before real data arrives.

Deliberately domain-neutral (retail orders), so nothing in the template resembles a likely
problem statement. Hackathon rules often forbid bringing a pre-built project. Delete it with
`make strip-sample` once real data is in data/raw/.

Planted signal (so Explore/Predict have something to find):
  - discounts raise units sold but also the return rate
  - Electronics has the highest order value, Grocery the lowest
  - express delivery lowers returns; late deliveries raise them

Run: uv run python scripts/make_sample_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
N = 2000
OUT = Path(__file__).resolve().parents[1] / "data" / "sample" / "retail_orders.csv"

regions = ["North", "South", "East", "West", "Central"]
categories = ["Electronics", "Fashion", "Grocery", "Home", "Beauty", "Sports"]
base_price = {
    "Electronics": 9000,
    "Fashion": 1500,
    "Grocery": 400,
    "Home": 2500,
    "Beauty": 700,
    "Sports": 2000,
}
base_return = {
    "Electronics": 0.06,
    "Fashion": 0.18,
    "Grocery": 0.02,
    "Home": 0.08,
    "Beauty": 0.07,
    "Sports": 0.09,
}

df = pd.DataFrame(
    {
        "order_id": np.arange(100001, 100001 + N),
        "order_date": pd.to_datetime("2024-01-01")
        + pd.to_timedelta(rng.integers(0, 730, N), unit="D"),
        "region": rng.choice(regions, N, p=[0.24, 0.26, 0.18, 0.2, 0.12]),
        "category": rng.choice(categories, N, p=[0.15, 0.25, 0.2, 0.15, 0.12, 0.13]),
        "channel": rng.choice(["App", "Web", "Store"], N, p=[0.5, 0.3, 0.2]),
        "delivery": rng.choice(["Standard", "Express"], N, p=[0.75, 0.25]),
        "customer_rating": rng.normal(4.0, 0.6, N).clip(1, 5).round(1),
    }
)
df["discount_pct"] = rng.choice([0, 5, 10, 20, 30, 40], N, p=[0.35, 0.15, 0.2, 0.15, 0.1, 0.05])
df["unit_price"] = (df["category"].map(base_price) * rng.lognormal(0, 0.35, N)).round(0)
month_boost = 1 + 0.35 * df["order_date"].dt.month.isin([10, 11]).astype(float)  # festive season
df["units"] = (rng.poisson(1.5, N) + 1 + (df["discount_pct"] / 15).round() * month_boost).astype(
    int
)
df["order_value"] = (df["unit_price"] * df["units"] * (1 - df["discount_pct"] / 100)).round(2)
df["delivery_days"] = np.where(
    df["delivery"] == "Express", rng.integers(1, 3, N), rng.integers(2, 9, N)
)

logit = (
    np.log(df["category"].map(base_return) / (1 - df["category"].map(base_return)))
    + 0.035 * df["discount_pct"]
    + 0.18 * (df["delivery_days"] - 3).clip(0)
    - 0.6 * (df["customer_rating"] - 4)
)
df["returned"] = np.where(rng.random(N) < 1 / (1 + np.exp(-logit)), "Yes", "No")

# Realistic mess so the cleaning step has work to do.
for col in ["customer_rating", "delivery_days"]:
    df.loc[rng.choice(N, 40, replace=False), col] = np.nan
df = pd.concat([df, df.sample(15, random_state=1)], ignore_index=True)

OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Wrote {len(df):,} rows → {OUT}")
