
# PrimeMart Retail Sales Analysis
## Data Cleaning Methodology

### 1. Project Overview
This project analyses PrimeMart retail sales transactions
for 2025 using Python and Pandas.

### 2. Dataset Overview
- Initial records: 250
- Columns: 11
- Dataset period: 2025

### 3. Duplicate Handling
One exact duplicate transaction was identified and removed.

- Initial records: 250
- Final records: 249
- Duplicate records removed: 1

Repeated Order IDs were investigated individually.
Distinct transactions were retained.

### 4. Missing Value Investigation
Two missing values were identified:

- PM0038: Units_Sold missing.
- PM0075: Order_Date missing.

The missing quantity was not automatically imputed.
The missing date was converted to Pandas NaT.

Both transactions were retained.

### 5. Invalid Numerical Values
Two numerical issues were identified:

- PM0147: Negative unit price of -8500 NGN.
- PM0174: Discount rate of 1.25 (125%).

These values were preserved and flagged for investigation.

### 6. Validation Results
Four data-quality issues were identified across
three transaction records.

### 7. Cleaning Principles
- Preserve the original dataset.
- Avoid unsupported assumptions.
- Remove only confirmed exact duplicates.
- Investigate missing and invalid values.
- Maintain an audit trail of cleaning decisions.

### 8. Project Status
Initial data cleaning and automated validation completed.
Further investigation and exploratory data analysis
will follow.
