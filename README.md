\# Retail Business Intelligence: End-to-End Sales Analytics \& KPI Monitoring System



\## Project Overview



Retail Business Intelligence is an end-to-end data analytics project designed to analyze retail sales performance, profitability, customer segments, product categories, and regional business trends.



The project uses Python for data cleaning and exploratory analysis, MySQL for structured data storage and SQL-based analysis, and Power BI for interactive dashboard development.



The objective is to transform raw retail transaction data into meaningful business insights that can support data-driven decision-making.



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Data cleaning, transformation and exploratory data analysis |

| Pandas | Data manipulation and analysis |

| NumPy | Numerical operations |

| Matplotlib | Data visualization |

| Seaborn | Statistical visualization |

| MySQL | Database management and SQL analysis |

| SQL | Business queries and KPI calculations |

| Power BI | Interactive dashboard development |

| DAX | KPI measures and calculations |

| Git \& GitHub | Version control and project hosting |



\## Project Objectives



\- Clean and validate raw retail transaction data.

\- Analyze sales, profit and profitability trends.

\- Identify high-performing and low-performing product categories.

\- Evaluate customer segment and regional performance.

\- Develop an interactive Power BI dashboard.

\- Generate actionable business insights and recommendations.

\## Project Workflow



\### 1. Data Collection

\- Used the Sample Superstore retail dataset.

\- Loaded the raw CSV dataset for analysis.



\### 2. Data Cleaning \& Preparation

\- Inspected dataset structure and data types using Pandas.

\- Checked missing values and duplicate records.

\- Validated order dates, shipping dates and numerical fields.

\- Created additional business-related columns.

\- Exported the cleaned dataset for further analysis.



\### 3. Exploratory Data Analysis (Python)

\- Analyzed sales and profit performance.

\- Performed category and sub-category analysis.

\- Studied discount impact on profitability.

\- Analyzed monthly sales trends.

\- Evaluated regional and customer segment performance.

\- Identified top-performing and loss-making products.



\### 4. SQL Analysis (MySQL)

\- Imported the cleaned dataset into MySQL.

\- Calculated key business KPIs.

\- Analyzed sales, profit, orders and customer performance.

\- Used SQL aggregations and grouping for business analysis.



\### 5. Power BI Dashboard

\- Connected Power BI to the MySQL database.

\- Created DAX measures for business KPIs.

\- Developed interactive charts and slicers.

\- Built a dashboard to monitor sales, profit, customers and regional performance.



\### 6. Business Insights

\- Identified high-performing product categories.

\- Investigated low-profitability categories.

\- Evaluated customer segment profitability.

\- Prepared business recommendations based on analytical findings.

\## Key Business KPIs



The following KPIs were calculated using the complete dataset containing 9,994 transaction records.



| KPI | Result |

|---|---:|

| Total Sales | 2,297,200.86 |

| Total Profit | 286,397.02 |

| Total Orders | 5,009 |

| Total Customers | 793 |

| Units Sold | 37,873 |

| Profit Margin | 12.47% |



\## Key Analytical Findings



\- Technology generated the highest sales and profit among the three product categories.

\- Furniture had the lowest category profit margin at 2.49%.

\- Office Supplies recorded the highest sales volume with 22,906 units sold.

\- Consumer was the largest customer segment by sales.

\- Home Office recorded the highest profit margin among customer segments at 14.03%.

\## Project Folder Structure



```text

retail\\\_sales\\\_intelligence/

│

├── 01\\\_Project\\\_Documentation/

├── 02\\\_Dataset/

│   ├── Raw/

│   └── Processed/

│

├── 03\\\_Excel/

├── 04\\\_SQL/

├── 05\\\_Python/

├── 06\\\_KPI\\\_Monitoring/

├── 07\\\_PowerBI/

├── 08\\\_Business\\\_Insights/

├── 09\\\_Dashboard\\\_Screenshots/

│

├── README.md

└── .gitignore

```

\## Dashboard Preview



!\[Retail Business Intelligence Dashboard](09\_Dashboard\_Screenshots/Retail\_Dashboard.png)



