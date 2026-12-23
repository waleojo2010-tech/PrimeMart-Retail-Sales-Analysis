
import pandas as pd
from pathlib import Path

# 1. Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Dataset location
DATA_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Analysis_Ready.csv"
)

# 3. Report location
REPORT_FILE = (
    BASE_DIR / "reports"
    / "business_performance_report.txt"
)

# 4. Load dataset
df = pd.read_csv(DATA_FILE)

# 5. Convert transaction date
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# 6. Calculate key business metrics
total_records = len(df)
total_sales = df["Sales_NGN"].sum()
total_units = df["Units_Sold"].sum()

average_sales = df["Sales_NGN"].mean()

# 7. Sales by product
product_sales = (
    df.groupby("Product")["Sales_NGN"]
    .sum()
    .sort_values(ascending=False)
)

# 8. Sales by branch
branch_sales = (
    df.groupby("Branch")["Sales_NGN"]
    .sum()
    .sort_values(ascending=False)
)
# 9. Monthly sales analysis
dated_sales = df.dropna(subset=["Order_Date"]).copy()

dated_sales["Month"] = (
    dated_sales["Order_Date"].dt.to_period("M")
)

monthly_sales = (
    dated_sales.groupby("Month")["Sales_NGN"].sum()
)
# 10. Quarterly sales analysis
dated_sales["Quarter"] = (
    dated_sales["Order_Date"].dt.to_period("Q")
)

quarterly_sales = (
    dated_sales.groupby("Quarter")["Sales_NGN"].sum()
)
# 11. Identify highest and lowest periods
highest_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

highest_quarter = quarterly_sales.idxmax()
lowest_quarter = quarterly_sales.idxmin()

# 9. Save business performance report
with open(REPORT_FILE, "w") as report:

    report.write("PRIMEMART RETAIL SALES 2025\n")
    report.write("BUSINESS PERFORMANCE REPORT\n")
    report.write("=" * 45 + "\n\n")

    report.write("KEY PERFORMANCE INDICATORS\n")
    report.write("-" * 45 + "\n")

    report.write(f"Transaction records: {total_records}\n")
    report.write(f"Total recorded sales: NGN {total_sales:,.2f}\n")
    report.write(f"Total units sold: {total_units:,.0f}\n")
    report.write(f"Average recorded sales: NGN {average_sales:,.2f}\n\n")

    report.write("SALES BY PRODUCT\n")
    report.write("-" * 45 + "\n")
    report.write(product_sales.to_string())
    report.write("\n\n")

    report.write("SALES BY BRANCH\n")
    report.write("-" * 45 + "\n")
    report.write(branch_sales.to_string())
    report.write("\n\n")
    report.write("MONTHLY SALES ANALYSIS\n")
    report.write("-" * 45 + "\n")
    report.write(monthly_sales.to_string())
    report.write("\n\n")

    report.write(f"Highest sales month: {highest_month}\n")
    report.write(f"Lowest sales month: {lowest_month}\n\n")

    report.write("QUARTERLY SALES ANALYSIS\n")
    report.write("-" * 45 + "\n")
    report.write(quarterly_sales.to_string())
    report.write("\n\n")

    report.write(f"Highest sales quarter: {highest_quarter}\n")
    report.write(f"Lowest sales quarter: {lowest_quarter}\n\n")

    report.write("DATA QUALITY NOTICE\n")
    report.write("-" * 45 + "\n")

    report.write(
        "Overall recorded sales include all 249 transactions.\n"
    )

    report.write(
        "Monthly and quarterly analysis excludes PM0075 "
        "because its transaction date is missing.\n"
    )

    report.write(
        "Sales excluded from time-based analysis: "
        "NGN 52,725.00\n"
    )

    report.write(
        "Two transactions have unresolved financial anomalies: "
        "PM0147 and PM0174.\n"
    )

    report.write(
        "PM0038 has missing units sold, while PM0022 has "
        "an unidentified product.\n"
    )

# 10. Display results
print("BUSINESS PERFORMANCE ANALYSIS COMPLETED")

print("\nKEY PERFORMANCE INDICATORS")
print("Transaction records:", total_records)
print(f"Total recorded sales: NGN {total_sales:,.2f}")
print(f"Total units sold: {total_units:,.0f}")
print(f"Average recorded sales: NGN {average_sales:,.2f}")

print("\nSALES BY PRODUCT")
print(product_sales)

print("\nSALES BY BRANCH")
print(branch_sales)

print("\nReport saved:", REPORT_FILE)
