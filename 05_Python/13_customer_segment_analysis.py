from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "02_Dataset" / "Processed" / "Superstore_Analysis_Ready.csv"

df = pd.read_csv(DATA_PATH)

segment_analysis = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique"),
    Total_Customers=("Customer ID", "nunique"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

segment_analysis["Profit_Margin"] = (
    segment_analysis["Total_Profit"] /
    segment_analysis["Total_Sales"]
) * 100

segment_analysis = segment_analysis.sort_values(
    by="Total_Sales", ascending=False
)

print("\nCUSTOMER SEGMENT ANALYSIS\n")
print(segment_analysis.to_string(index=False))

OUTPUT_PATH = PROJECT_ROOT / "08_Business_Insights" / "customer_segment_analysis.csv"

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

segment_analysis.to_csv(OUTPUT_PATH, index=False)

print("\nCustomer segment analysis saved successfully!")
print(f"File location: {OUTPUT_PATH}")