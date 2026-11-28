import pandas as pd

# ── Step 1: Load ──────────────────────────────────────────────
df = pd.read_csv("data/retail_sales.csv")
print("Shape:", df.shape)
print(df.head())
print(df.dtypes)

# ── Step 2: Explore ───────────────────────────────────────────
print("\nColumns:", df.columns.tolist())
print("\nRegions:", df["region"].unique())
print("\nMissing values:")
print(df.isnull().sum())

# ── Step 3: Filter ────────────────────────────────────────────
south = df[df["region"] == "South"]
print(f"\nSouth region: {len(south)} rows")

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(f"Big South orders (>$1000): {len(big_south)} rows")

# ── Step 4: Top 10 by revenue ─────────────────────────────────
top10 = df.sort_values("revenue", ascending=False).head(10)
print("\nTop 10 orders by revenue:")
print(top10[["region", "product", "revenue"]])

# ── Step 5: Add a calculated column ──────────────────────────
df["per_unit"] = df["revenue"] / df["quantity"]
print("\nWith per_unit column:")
print(df.head())

# ── Step 6: Save ──────────────────────────────────────────────
df.to_csv("data/explored.csv", index=False)
print("\nSaved to data/explored.csv")