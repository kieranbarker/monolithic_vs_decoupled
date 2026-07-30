import numpy as np
import pandas as pd

print("🚀 Pre-computing summary metrics for all slider positions...")

# Perform all heavy calculations offline on the backend
records = []
for mult in range(1, 11):
    data = pd.DataFrame(
        {
            "Category": np.random.choice(["A", "B", "C", "D"], size=5_000_000),
            "Value": np.random.randn(5_000_000) * mult,
        }
    )
    summary = data.groupby("Category")["Value"].sum().reset_index()
    summary["Multiplier"] = mult
    records.append(summary)

# Combine and save tiny pre-calculated lookup table (only 40 rows total instead of 5 million!)
pd.concat(records).to_parquet("precalculated_cubes.parquet")
print("✅ Done! Saved tiny pre-aggregated data cube to disk.")
