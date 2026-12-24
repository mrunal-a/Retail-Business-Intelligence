from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "08_Business_Insights" / "monthly_sales_analysis.csv"

df = pd.read_csv(DATA_PATH)

df["Order Month"] = pd.to_datetime(df["Order Month"])

# Monthly Sales Trend
plt.figure(figsize=(12, 5))
plt.plot(df["Order Month"], df["Total_Sales"], marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(
    PROJECT_ROOT / "08_Business_Insights" / "monthly_sales_trend.png"
)
plt.close()

# Monthly Profit Trend
plt.figure(figsize=(12, 5))
plt.plot(df["Order Month"], df["Total_Profit"], marker="o")

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(
    PROJECT_ROOT / "08_Business_Insights" / "monthly_profit_trend.png"
)
plt.close()


print("Monthly sales and profit charts saved successfully!")