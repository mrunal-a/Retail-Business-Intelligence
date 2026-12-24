USE retail_sales_db;

LOAD DATA LOCAL INFILE
'C:/Users/akolk/retail_sales_intelligence/02_Dataset/Processed/Superstore_Analysis_Ready.csv'
INTO TABLE superstore
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    `Row ID`,
    `Order ID`,
    `Order Date`,
    `Ship Date`,
    `Ship Mode`,
    `Customer ID`,
    `Customer Name`,
    `Segment`,
    `Country`,
    `City`,
    `State`,
    `Postal Code`,
    `Region`,
    `Product ID`,
    `Category`,
    `Sub-Category`,
    `Product Name`,
    `Sales`,
    `Quantity`,
    `Discount`,
    `Profit`,
    `Order Year`,
    `Order Month`,
    `Order Month Name`,
    `Shipping Days`
);

SELECT
    ROUND(SUM(`Sales`), 2) AS Total_Sales,
    ROUND(SUM(`Profit`), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(
        (SUM(`Profit`) / SUM(`Sales`)) * 100,
        2
    ) AS Profit_Margin_Percentage
FROM superstore;
