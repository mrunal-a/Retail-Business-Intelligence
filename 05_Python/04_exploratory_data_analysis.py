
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

# 3. Calculate business KPIs

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_orders = df["Order ID"].nunique()

total_customers = df["Customer ID"].nunique()

profit_margin = (total_profit / total_sales) * 100

# 4. Display KPI results

print("=" * 45)
print("       RETAIL BUSINESS PERFORMANCE")
print("=" * 45)

print(f"Total Sales       : ${total_sales:,.2f}")
print(f"Total Profit      : ${total_profit:,.2f}")
print(f"Total Orders      : {total_orders:,}")
print(f"Total Customers   : {total_customers:,}")
print(f"Profit Margin     : {profit_margin:.2f}%")

print("=" * 45)
