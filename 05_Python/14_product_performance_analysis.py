from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "02_Dataset" / "Processed" / "Superstore_Analysis_Ready.csv"

df = pd.read_csv(DATA_PATH)

product_analysis = df.groupby(
    ["Product ID", "Product Name"]
).agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order ID", "nunique")
).reset_index()

# Top 10 products by sales
top_sales = product_analysis.nlargest(10, "Total_Sales")

# Top 10 products by profit
top_profit = product_analysis.nlargest(10, "Total_Profit")

# Bottom 10 products by profit
bottom_profit = product_analysis.nsmallest(10, "Total_Profit")

print("\nTOP 10 PRODUCTS BY SALES\n")
print(top_sales.to_string(index=False))

print("\nTOP 10 PRODUCTS BY PROFIT\n")
print(top_profit.to_string(index=False))

print("\nBOTTOM 10 PRODUCTS BY PROFIT\n")
print(bottom_profit.to_string(index=False))

OUTPUT_PATH = PROJECT_ROOT / "08_Business_Insights"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

top_sales.to_csv(OUTPUT_PATH / "top_products_by_sales.csv", index=False)
top_profit.to_csv(OUTPUT_PATH / "top_products_by_profit.csv", index=False)
bottom_profit.to_csv(OUTPUT_PATH / "bottom_products_by_profit.csv", index=False)

print("\nProduct performance analysis completed successfully!")