"""Generate a realistic synthetic dataset so the app is demo-able before real data arrives.

Theme: student career outcomes (aptitude + family finances + market demand), mirroring the
style of problem statement common at Indian data hackathons. Deterministic (seeded).

Run: uv run python scripts/make_sample_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
N = 1500
OUT = Path(__file__).resolve().parents[1] / "data" / "sample" / "student_careers.csv"

states = [
    "Tamil Nadu",
    "Karnataka",
    "Maharashtra",
    "Delhi",
    "Uttar Pradesh",
    "Kerala",
    "Telangana",
    "West Bengal",
]
streams = ["Engineering", "Medicine", "Commerce", "Design", "Arts", "Law", "Data Science"]
demand = {
    "Engineering": 0.65,
    "Medicine": 0.7,
    "Commerce": 0.55,
    "Design": 0.6,
    "Arts": 0.4,
    "Law": 0.5,
    "Data Science": 0.85,
}
base_salary = {
    "Engineering": 6.5,
    "Medicine": 8.0,
    "Commerce": 5.0,
    "Design": 5.5,
    "Arts": 3.8,
    "Law": 6.0,
    "Data Science": 9.0,
}
fee = {
    "Engineering": 8,
    "Medicine": 25,
    "Commerce": 3,
    "Design": 7,
    "Arts": 2,
    "Law": 5,
    "Data Science": 6,
}

df = pd.DataFrame(
    {
        "student_id": np.arange(1, N + 1),
        "enrolled_on": pd.to_datetime("2021-06-01")
        + pd.to_timedelta(rng.integers(0, 4 * 365, N), unit="D"),
        "state": rng.choice(states, N, p=[0.18, 0.15, 0.15, 0.1, 0.14, 0.1, 0.1, 0.08]),
        "stream": rng.choice(streams, N, p=[0.3, 0.12, 0.15, 0.08, 0.1, 0.07, 0.18]),
        "gender": rng.choice(["Female", "Male", "Non-binary"], N, p=[0.47, 0.51, 0.02]),
        "logical_aptitude": rng.normal(65, 15, N).clip(0, 100).round(1),
        "verbal_aptitude": rng.normal(62, 14, N).clip(0, 100).round(1),
        "creativity_score": rng.normal(58, 18, N).clip(0, 100).round(1),
        "family_income_lpa": rng.lognormal(1.6, 0.7, N).clip(1, 80).round(1),
    }
)
df["course_fee_lakh"] = (df["stream"].map(fee) * rng.uniform(0.7, 1.4, N)).round(2)
df["affordability_ratio"] = (df["family_income_lpa"] / df["course_fee_lakh"]).round(2)
df["parent_preferred_stream"] = np.where(rng.random(N) < 0.55, df["stream"], rng.choice(streams, N))
df["parent_student_conflict"] = (df["parent_preferred_stream"] != df["stream"]).astype(int)

fit = (
    0.35 * df["logical_aptitude"] / 100
    + 0.2 * df["verbal_aptitude"] / 100
    + 0.15 * df["creativity_score"] / 100
    + 0.3 * df["stream"].map(demand)
)
df["starting_salary_lpa"] = (
    (
        df["stream"].map(base_salary) * (0.6 + fit)
        - 1.2 * df["parent_student_conflict"]
        + rng.normal(0, 1.2, N)
    )
    .clip(1.8)
    .round(2)
)
p_drop = 1 / (
    1
    + np.exp(
        -(
            -2.2
            + 2.0 * (df["affordability_ratio"] < 1.0)
            + 0.9 * df["parent_student_conflict"]
            - 3 * (fit - 0.55)
        )
    )
)
df["dropped_out"] = np.where(rng.random(N) < p_drop, "Yes", "No")

# Realistic mess: a few missing values and duplicates, so the cleaning step has work to do.
for col in ["creativity_score", "family_income_lpa"]:
    df.loc[rng.choice(N, 30, replace=False), col] = np.nan
df = pd.concat([df, df.sample(12, random_state=1)], ignore_index=True)

OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Wrote {len(df):,} rows → {OUT}")
