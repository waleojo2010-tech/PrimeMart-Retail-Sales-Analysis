# PrimeMart Retail Sales Analysis (2025)

## Project Overview

This project analyses PrimeMart retail sales data for 2025 using Python, Pandas and Matplotlib.

The objective is to inspect, clean, validate, analyse and visualise retail transactions to identify useful business insights.

## Project Objectives

- Inspect and clean the raw dataset.
- Identify missing values, duplicates and suspicious financial entries.
- Examine product and branch performance.
- Analyse monthly and quarterly sales trends.
- Calculate key business performance indicators.
- Communicate findings through visualisations.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- CSV datasets
- Termux development environment

## Dataset Description

The original dataset contains 250 retail transaction records and 11 columns covering sales activities during 2025.

The columns are:

- Order_ID: Transaction reference.
- Order_Date: Date of transaction.
- Branch: Retail branch.
- City: Branch location.
- Product: Product purchased.
- Category: Product category.
- Units_Sold: Number of units sold.
- Unit_Price_NGN: Price per unit in Naira.
- Discount_Rate: Discount applied.
- Payment_Method: Payment method used.
- Sales_NGN: Recorded transaction sales value.

## Data Cleaning and Quality Checks

The dataset was inspected and cleaned using Python and Pandas.

The following checks and actions were performed:

- Identified and removed one exact duplicate transaction.
- Checked all columns for missing values.
- Identified one missing order date.
- Identified one missing units-sold value.
- Detected one negative unit price.
- Detected an invalid discount rate of 125%.
- Identified one unknown product.
- Standardised inconsistent branch-name capitalisation.

The final analysis-ready dataset contains 249 records.

Suspicious records were documented rather than silently corrected or deleted.

## Key Business Findings

### Overall Performance

- Total recorded sales: NGN 62,350,667.00
- Total units sold: 1,014
- Total transactions: 249
- Average recorded sales per transaction: NGN 250,404.29

### Product Performance

- Smartphone generated the highest recorded sales at NGN 17,965,350.
- LED Television generated NGN 15,273,150.
- Together, these products contributed approximately 53.3% of recorded sales.

### Branch Performance

- Abuja Wuse recorded the highest branch sales at NGN 14,040,675.
- Ilorin Central recorded the lowest branch sales at NGN 11,339,365.

### Monthly Performance

- April recorded the highest monthly sales at NGN 6,762,960.
- August recorded the lowest monthly sales at NGN 2,536,035.

### Quarterly Performance

- Q1: NGN 16,682,911
- Q2: NGN 14,748,820
- Q3: NGN 14,386,221
- Q4: NGN 16,479,990

Q1 recorded the highest quarterly sales, while Q3 recorded the lowest.


## Data Quality Limitations

Some records contain unresolved data-quality issues:

- PM0075 has no valid order date. Its NGN 52,725 sales value is excluded from monthly and quarterly analysis.
- PM0147 has a negative unit price of NGN -8,500.
- PM0174 has an invalid discount rate of 125%.
- PM0038 has missing units sold.
- PM0022 has an unidentified product.

These issues were documented rather than corrected using unsupported assumptions.

Overall recorded sales include all 249 transactions. Monthly and quarterly analysis excludes PM0075 because its order date is missing.

The findings should be interpreted with these limitations in mind.

## Data Visualisations

Four charts were created using Matplotlib to communicate the main findings.

### Sales by Product

![Sales by Product](visuals/sales_by_product.png)

### Sales by Branch

![Sales by Branch](visuals/sales_by_branch.png)

### Monthly Sales Trend

![Monthly Sales Trend](visuals/monthly_sales_trend.png)

### Quarterly Sales

![Quarterly Sales](visuals/quarterly_sales.png)

## Project Workflow

1. Dataset inspection and initial exploration.
2. Duplicate detection and removal.
3. Missing-value identification and handling.
4. Data-quality validation.
5. Standardisation of inconsistent branch names.
6. Exploratory data analysis.
7. Business performance analysis.
8. Creation of data visualisations.
9. Documentation of findings and limitations.

## Conclusion

This project demonstrates the use of Python, Pandas and Matplotlib to clean, validate, analyse and visualise retail sales data.

It highlights how data analysis can reveal product performance, branch contributions and sales trends while identifying data-quality issues that require further investigation.

## Project Structure

- data/raw/ - Original dataset.
- data/cleaned/ - Cleaned and analysis-ready datasets.
- scripts/ - Python analysis scripts.
- reports/ - Generated analysis and quality reports.
- visuals/ - Charts produced during the analysis.
- documentation/ - Project documentation.
- README.md - Project overview and findings.

## Project Status

The project includes data cleaning, exploratory analysis, data-quality validation, business performance analysis and visualisations.

Further improvements may include additional statistical analysis and recommendations based on the findings.
