\# RetailIQ – End-to-End Retail Analytics Platform



\## Project Overview



RetailIQ is an end-to-end retail analytics project designed to analyze sales, profitability, customer performance, product performance, regional trends, and discount behavior.



The project demonstrates a complete analytics workflow using Python, PostgreSQL, SQL, and Power BI.



\## Business Problem



Retail management needed a centralized solution to understand:



\- Overall sales and profitability

\- Regional business performance

\- Product category and sub-category performance

\- High-value customers

\- Monthly sales trends

\- The relationship between discounts and profitability



\## Analytics Workflow



Raw CSV Data  

↓  

Python ETL and Data Cleaning  

↓  

PostgreSQL Database  

↓  

SQL Business Analysis  

↓  

Power BI Executive Dashboard



\## Technologies Used



\- Python

\- Pandas

\- PostgreSQL

\- SQL

\- SQLAlchemy

\- Power BI

\- DAX



\## Dataset



The project uses the Sample Superstore dataset containing 9,994 retail transaction records.



The dataset includes:



\- Orders

\- Customers

\- Products

\- Sales

\- Profit

\- Discounts

\- Regions

\- Shipping information



\## Data Preparation



Python was used to:



\- Standardize column names

\- Convert date columns

\- Calculate shipping days

\- Calculate profit margin

\- Create revenue categories

\- Create monthly reporting fields

\- Load the cleaned dataset into PostgreSQL



\## SQL Analysis



SQL was used to analyze:



\- Profit by region

\- Profit by category

\- Profit by sub-category

\- Discount impact on profitability

\- Top customers by profit

\- Monthly sales and profit trends



\## Key Business Insights



\- The West region generated the highest overall profit.

\- Technology was the most profitable product category.

\- Tables were the largest loss-making sub-category.

\- Discounts above approximately 20% were associated with negative average profit.

\- Tamara Chand was the most profitable customer.

\- Sales showed strong seasonal peaks toward the end of the year.



\## Dashboard



!\[RetailIQ Executive Dashboard](images/dashboard.png)



The Power BI dashboard includes:



\- Total Sales

\- Total Profit

\- Profit Margin

\- Total Orders

\- Average Discount

\- Monthly Sales Trend

\- Profit by Region

\- Profit by Category

\- Profit by Sub-Category

\- Top 10 Customers

\- Interactive filters



\## Project Structure



```text

RetailIQ/

├── data/

├── src/

├── sql/

├── powerbi/

├── images/

└── README.md


## Conclusion

RetailIQ demonstrates how raw transactional data can be transformed into a structured analytics solution that supports business decision-making through automated ETL, SQL analysis, and interactive dashboards.

