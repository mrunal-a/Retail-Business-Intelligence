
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

# 3. Group records by actual discount level
discount_level_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order ID", "nunique"),
    Transaction_Rows=("Order ID", "count")
).reset_index()

# 4. Calculate profit margin
discount_level_analysis["Profit_Margin"] = (
    discount_level_analysis["Total_Profit"]
    / discount_level_analysis["Total_Sales"]
) * 100

# 5. Convert discount into percentage for display
discount_level_analysis["Discount"] *= 100

# 6. Display results
print("\nPROFITABILITY BY DISCOUNT LEVEL")
print("=" * 90)

print(
    discount_level_analysis.to_string(
        index=False,
        formatters={
            "Discount": "{:.0f}%".format,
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
    / "discount_level_analysis.csv"
)

discount_level_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nDiscount level analysis saved successfully!")
print("Location:", OUTPUT_PATH)