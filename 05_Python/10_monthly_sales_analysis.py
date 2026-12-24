
from pathlib import Path
import pandas as pd

# 1. Locate project
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Load dataset
DATA_PATH = (
    PROJECT_ROOT
    / "02_Dataset"
    / "Processed"
    / "Superstore_Analysis_Ready.csv"
)

df = pd.read_csv(DATA_PATH)

# 3. Convert Order Date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# 4. Create monthly period
df["Order Month"] = df["Order Date"].dt.to_period("M")

# 5. Group sales and profit by month
monthly_analysis = df.groupby("Order Month").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# 6. Convert month to readable text
monthly_analysis["Order Month"] = (
    monthly_analysis["Order Month"].astype(str)
)

# 7. Display results
print("\nMONTHLY SALES PERFORMANCE")
print("=" * 75)

print(
    monthly_analysis.to_string(
        index=False,
        formatters={
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format
        }
    )
)

# 8. Save results
OUTPUT_PATH = (
    PROJECT_ROOT
    / "08_Business_Insights"
    / "monthly_sales_analysis.csv"
)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

monthly_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nMonthly analysis saved successfully!")
print("Location:", OUTPUT_PATH)

