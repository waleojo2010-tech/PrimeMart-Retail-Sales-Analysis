
import pandas as pd
from pathlib import Path

# 1. Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Input dataset
INPUT_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Missing_Values_Handled.csv"
)

# 3. Output files
REPORT_FILE = BASE_DIR / "reports" / "data_quality_report.txt"

ISSUES_FILE = (
    BASE_DIR / "reports" / "data_quality_issues.csv"
)

# 4. Load dataset
df = pd.read_csv(INPUT_FILE)

# 5. Identify data-quality problems
checks = {
    "Missing Order Date": df["Order_Date"].isna(),
    "Missing Units Sold": df["Units_Sold"].isna(),
    "Negative Unit Price": df["Unit_Price_NGN"] < 0,
    "Invalid Discount Rate": (
        (df["Discount_Rate"] < 0) |
        (df["Discount_Rate"] > 1)
    )
}

# 6. Generate summary report
total_issues = 0

with open(REPORT_FILE, "w") as report:

    report.write("PRIMEMART DATA QUALITY REPORT\n")
    report.write("=" * 45 + "\n")

    report.write(f"Total records: {len(df)}\n")
    report.write(f"Total columns: {len(df.columns)}\n\n")

    report.write("DATA QUALITY CHECKS\n")
    report.write("-" * 45 + "\n")

    for issue, condition in checks.items():

        count = condition.sum()
        total_issues += count

        report.write(f"{issue}: {count}\n")

    report.write("\n")
    report.write(f"Total flagged issues: {total_issues}\n")

# 7. Create a detailed list of affected records
issues = []

for issue, condition in checks.items():

    affected_rows = df[condition]

    for _, row in affected_rows.iterrows():

        if issue == "Missing Order Date":
            value = row["Order_Date"]

        elif issue == "Missing Units Sold":
            value = row["Units_Sold"]

        elif issue == "Negative Unit Price":
            value = row["Unit_Price_NGN"]

        else:
            value = row["Discount_Rate"]

        issues.append({
            "Order_ID": row["Order_ID"],
            "Issue": issue,
            "Recorded_Value": value
        })

# 8. Save detailed issues
issues_df = pd.DataFrame(
    issues,
    columns=["Order_ID", "Issue", "Recorded_Value"]
)

issues_df.to_csv(ISSUES_FILE, index=False)

# 9. Display results
print("DATA QUALITY VALIDATION COMPLETED")
print("Total records:", len(df))
print("Total flagged issues:", total_issues)

print("\nISSUES IDENTIFIED:")

for issue, condition in checks.items():
    print(issue + ":", condition.sum())

print("\nSaved quality report:", REPORT_FILE)
print("Saved issues file:", ISSUES_FILE)
