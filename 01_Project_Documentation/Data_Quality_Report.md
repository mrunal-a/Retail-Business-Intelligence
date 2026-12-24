# Data Quality Assessment Report

## 1. Dataset Information

- Dataset: Sample Superstore
- Total Records: 9994
- Total Columns: 21
- Source: Kaggle Sample Superstore dataset

## 2. Quality Checks

| Quality Check | Result | Status |
|---|---|---|
| Missing Values | Pending | Pending |
| Duplicate Records | Pending | Pending |
| Data Types | Reviewed | Pending |
| Invalid Dates | Pending | Pending |
| Numerical Outliers | Pending | Pending |
## 3. Observations

1. Dataset contains 9,994 rows and 21 columns.
2. No missing values were detected.
3. No fully duplicated records were detected.
4. No invalid order or shipment dates were detected.
5. No zero or negative sales values were detected.
6. No zero or negative quantity values were detected.
7. No discounts below 0 or above 100% were detected.
8. 1,871 records have negative profit.
9. 65 records have zero profit.
10. Shipment dates are not earlier than order dates.

## 4. Cleaning Decisions

1. Preserve the original raw dataset.
2. Convert Order Date and Ship Date to datetime.
3. Review Postal Code data type because it is an identifier.
4. Preserve negative-profit records because they represent
   potentially genuine business losses.
5. Do not delete zero-profit records without a business reason.
6. Save prepared data separately from raw data.