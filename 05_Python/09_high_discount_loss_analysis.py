
from pathlib import Path
import pandas as pd

# 1. Locate project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Load analysis-ready dataset
DATA_PATH = (
    PROJECT_ROOT
    / "02_Dataset"
    / "Processed"
    / "Superstore_Analysis_Ready.csv"
)

df = pd.read_csv(DATA_PATH)

# 3. Select transactions with discount >= 40%
high_discount_df = df[df["Discount"] >= 0.40].copy()

# 4. Group by category and sub-category
loss_analysis = high_discount_df.groupby(
    ["Category", "Sub-Category"]
).agg(
    Transaction_Rows=("Order ID", "count"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Average_Discount=("Discount", "mean")
).reset_index()

# 5. Calculate profit margin
loss_analysis["Profit_Margin"] = (
    loss_analysis["Total_Profit"]
    / loss_analysis["Total_Sales"]
) * 100

# 6. Sort from lowest profit to highest
loss_analysis = loss_analysis.sort_values(
    by="Total_Profit",
    ascending=True
)

# 7. Display results
print("\nHIGH-DISCOUNT LOSS ANALYSIS")
print("=" * 90)

print(
    loss_analysis.to_string(
        index=False,
        formatters={
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format,
            "Average_Discount": "{:.2%}".format,
            "Profit_Margin": "{:.2f}%".format
        }
    )
)

# 8. Save analysis
OUTPUT_PATH = (
    PROJECT_ROOT
    / "08_Business_Insights"
    / "high_discount_loss_analysis.csv"
)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

loss_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nHigh-discount analysis saved successfully!")
print("Location:", OUTPUT_PATH)
