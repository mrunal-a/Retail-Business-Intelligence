from pathlib import Path
import pandas as pd

# Locate project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Locate dataset
DATA_PATH = PROJECT_ROOT / "02_Dataset" / "Raw" / "Sample_Superstore.csv"

# Check whether the file exists
print("Dataset path:", DATA_PATH)
print("File exists:", DATA_PATH.exists())

# Read dataset
df = pd.read_csv(DATA_PATH, encoding="latin1")

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# Column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Dataset information
print("\nDATASET INFORMATION")
df.info()

# STEP 6: DATA QUALITY ASSESSMENT

# 1. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 2. Check duplicate rows
print("\nDUPLICATE RECORDS")
print("Total duplicates:", df.duplicated().sum())

# 3. Check numerical statistics
print("\nNUMERICAL SUMMARY")
print(df.describe())

# 4. Check unique values in important columns
print("\nUNIQUE VALUE COUNTS")

columns_to_check = [
    "Order ID",
    "Customer ID",
    "Product ID",
    "Category",
    "Region",
    "Segment"
]

for column in columns_to_check:
    print(column, ":", df[column].nunique())

# 5. Validate date columns
print("\nDATE VALIDATION")

for column in ["Order Date", "Ship Date"]:
    converted_dates = pd.to_datetime(
        df[column],
        errors="coerce"
    )

    print(column)
    print("Invalid dates:", converted_dates.isna().sum())
    print("Earliest date:", converted_dates.min())
    print("Latest date:", converted_dates.max())

    # STEP 8: AUTOMATED DATA QUALITY REPORT

quality_report = pd.DataFrame({
    "Check": [
        "Total Rows",
        "Total Columns",
        "Missing Values",
        "Duplicate Rows",
        "Invalid Order Dates",
        "Invalid Ship Dates"
    ],

    "Result": [
        df.shape[0],
        df.shape[1],
        df.isnull().sum().sum(),
        df.duplicated().sum(),
        pd.to_datetime(df["Order Date"], errors="coerce").isna().sum(),
        pd.to_datetime(df["Ship Date"], errors="coerce").isna().sum()
    ]
})

print("\nAUTOMATED DATA QUALITY REPORT")
print(quality_report)

# Save report
REPORT_PATH = (
    PROJECT_ROOT
    / "01_Project_Documentation"
    / "data_quality_summary.csv"
)

quality_report.to_csv(REPORT_PATH, index=False)

print("\nQuality report saved successfully!")
print(REPORT_PATH)

# STEP 10: BUSINESS RULE VALIDATION

print("\nBUSINESS RULE VALIDATION")

# 1. Check sales values
print("\nSALES VALIDATION")
print("Zero sales:", (df["Sales"] == 0).sum())
print("Negative sales:", (df["Sales"] < 0).sum())

# 2. Check quantity values
print("\nQUANTITY VALIDATION")
print("Zero quantity:", (df["Quantity"] == 0).sum())
print("Negative quantity:", (df["Quantity"] < 0).sum())

# 3. Check discount values
print("\nDISCOUNT VALIDATION")
print("Negative discounts:", (df["Discount"] < 0).sum())
print("Discounts above 100%:", (df["Discount"] > 1).sum())

# 4. Check profit values
print("\nPROFIT VALIDATION")
print("Negative profit records:", (df["Profit"] < 0).sum())
print("Zero profit records:", (df["Profit"] == 0).sum())

# 5. Check date sequence
print("\nDATE SEQUENCE VALIDATION")

order_dates = pd.to_datetime(df["Order Date"], errors="coerce")
ship_dates = pd.to_datetime(df["Ship Date"], errors="coerce")

invalid_sequence = ship_dates < order_dates

print("Ship date before order date:", invalid_sequence.sum())

# Display examples if any date sequence issue exists
if invalid_sequence.any():
    print(df.loc[invalid_sequence, ["Order ID", "Order Date", "Ship Date"]].head())

# 6. Check categorical values
print("\nCATEGORY VALIDATION")

for column in ["Category", "Region", "Segment", "Ship Mode"]:
    print(f"\n{column}:")
    print(df[column].value_counts())

    