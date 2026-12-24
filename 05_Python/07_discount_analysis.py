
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

# 3. Analyse discount by sub-category
discount_analysis = df.groupby(
    ["Category", "Sub-Category"]
).agg(
    Average_Discount=("Discount", "mean"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).reset_index()

# 4. Convert average discount into percentage
discount_analysis["Average_Discount"] *= 100

# 5. Sort by highest average discount
discount_analysis = discount_analysis.sort_values(
    by="Average_Discount",
    ascending=False
)

# 6. Display results
print("\nDISCOUNT IMPACT ANALYSIS")
print("=" * 90)

print(
    discount_analysis.to_string(
        index=False,
        formatters={
            "Average_Discount": "{:.2f}%".format,
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format
        }
    )
)

# 7. Save report
OUTPUT_PATH = (
    PROJECT_ROOT
    / "08_Business_Insights"
    / "discount_analysis.csv"
)

discount_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nDiscount analysis saved successfully!")
print("Location:", OUTPUT_PATH)
