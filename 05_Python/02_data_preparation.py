from pathlib import Path
import pandas as pd

# 1. Locate project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 2. Define file paths
RAW_PATH = PROJECT_ROOT / "02_Dataset" / "Raw" / "Sample_Superstore.csv"

PROCESSED_FOLDER = PROJECT_ROOT / "02_Dataset" / "Processed"
PROCESSED_PATH = PROCESSED_FOLDER / "Superstore_Prepared.csv"

# 3. Load original dataset
df = pd.read_csv(RAW_PATH, encoding="latin1")

print("Original dataset shape:", df.shape)

# 4. Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="raise"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="raise"
)

# 5. Convert Postal Code into text
df["Postal Code"] = df["Postal Code"].astype("string")

# 6. Validate date sequence
invalid_dates = df["Ship Date"] < df["Order Date"]

print("Invalid date sequences:", invalid_dates.sum())

# 7. Check duplicates and missing values
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# 8. Create processed folder if necessary
PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

# 9. Save prepared dataset
df.to_csv(PROCESSED_PATH, index=False)

print("\nPrepared dataset saved successfully!")
print("File location:", PROCESSED_PATH)
print("Prepared dataset shape:", df.shape)

# 10. Display updated data types
print("\nUPDATED DATA TYPES")
print(df[["Order Date", "Ship Date", "Postal Code"]].dtypes)