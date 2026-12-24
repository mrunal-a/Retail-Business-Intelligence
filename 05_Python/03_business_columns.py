
from pathlib import Path
import pandas as pd

# 1. Locate project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Define input and output paths
INPUT_PATH = PROJECT_ROOT / "02_Dataset" / "Processed" / "Superstore_Prepared.csv"

OUTPUT_PATH = PROJECT_ROOT / "02_Dataset" / "Processed" / "Superstore_Analysis_Ready.csv"

# 3. Load prepared dataset
df = pd.read_csv(INPUT_PATH)

# 4. Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# 5. Create business-analysis columns
df["Order Year"] = df["Order Date"].dt.year

df["Order Month"] = df["Order Date"].dt.month

df["Order Month Name"] = df["Order Date"].dt.strftime("%B")

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# 6. Display sample results
print("New columns created successfully!")

print("\nSample data:")
print(
    df[
        [
            "Order Date",
            "Order Year",
            "Order Month",
            "Order Month Name",
            "Ship Date",
            "Shipping Days"
        ]
    ].head(10)
)

# 7. Save analysis-ready dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nAnalysis-ready dataset saved!")
print("File location:", OUTPUT_PATH)
print("Final dataset shape:", df.shape)
