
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

# 3. Group data category-wise
category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# 4. Calculate profit margin
category_analysis["Profit_Margin"] = (
    category_analysis["Total_Profit"]
    / category_analysis["Total_Sales"]
) * 100

# 5. Sort categories by sales
category_analysis = category_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

# 6. Display results
print("\nCATEGORY-WISE BUSINESS PERFORMANCE")
print("=" * 75)

print(
    category_analysis.to_string(
        index=False,
        formatters={
            "Total_Sales": "{:,.2f}".format,
            "Total_Profit": "{:,.2f}".format,
            "Profit_Margin": "{:.2f}%".format
        }
    )
)

# 7. Save analysis results
OUTPUT_PATH = (
    PROJECT_ROOT
    / "08_Business_Insights"
    / "category_analysis.csv"
)

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

category_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nCategory analysis saved successfully!")
print("Location:", OUTPUT_PATH)
