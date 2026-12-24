
from pathlib import Path
import pandas as pd

# 1. Locate project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Load dataset
DATA_PATH = (
    PROJECT_ROOT
    / "02_Dataset"
    / "Processed"
    / "Superstore_Analysis_Ready.csv"
)

df = pd.read_csv(DATA_PATH)

# 3. Group data by category and sub-category
subcategory_analysis = df.groupby(
    ["Category", "Sub-Category"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# 4. Calculate profit margin
subcategory_analysis["Profit_Margin"] = (
    subcategory_analysis["Total_Profit"]
    / subcategory_analysis["Total_Sales"]
) * 100

# 5. Sort by profit from lowest to highest
subcategory_analysis = subcategory_analysis.sort_values(
    by="Total_Profit",
    ascending=True
)

# 6. Display results
print("\nSUB-CATEGORY BUSINESS PERFORMANCE")
print("=" * 95)

print(
    subcategory_analysis.to_string(
        index=False,
        formatters={
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format,
            "Profit_Margin": "{:.2f}%".format
        }
    )
)

# 7. Save results
OUTPUT_PATH = (
    PROJECT_ROOT
    / "08_Business_Insights"
    / "subcategory_analysis.csv"
)

subcategory_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nSub-category analysis saved successfully!")
print("Location:", OUTPUT_PATH)
