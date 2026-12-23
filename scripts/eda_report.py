
import pandas as pd
from pathlib import Path

# 1. Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Load cleaned dataset
DATA_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Missing_Values_Handled.csv"
)

# 3. Define report location
REPORT_FILE = BASE_DIR / "reports" / "eda_report.txt"

# 4. Load dataset
df = pd.read_csv(DATA_FILE)

# 5. Generate EDA report
with open(REPORT_FILE, "w") as report:

    report.write("PRIMEMART RETAIL SALES 2025\n")
    report.write("EXPLORATORY DATA ANALYSIS REPORT\n")
    report.write("=" * 50 + "\n\n")

    report.write("1. DATASET DIMENSIONS\n")
    report.write(str(df.shape) + "\n\n")

    report.write("2. COLUMN NAMES\n")
    report.write(str(df.columns.tolist()) + "\n\n")

    report.write("3. DATA TYPES\n")
    report.write(str(df.dtypes) + "\n\n")

    report.write("4. MISSING VALUES\n")
    report.write(str(df.isnull().sum()) + "\n\n")

    report.write("5. DUPLICATE RECORDS\n")
    report.write(str(df.duplicated().sum()) + "\n\n")

    report.write("6. NUMERICAL SUMMARY\n")
    report.write(str(df.describe()) + "\n\n")

    report.write("7. CATEGORICAL SUMMARY\n")
    report.write(str(df.describe(include="str")) + "\n\n")

print("EDA report successfully generated!")
print("Report location:", REPORT_FILE)

# 6. Investigate missing records
print("\nROWS WITH MISSING VALUES")
print(df[df.isnull().any(axis=1)].to_string(index=False))

# 7. Investigate duplicate records
print("\nDUPLICATE RECORDS")
print(df[df.duplicated(keep=False)].to_string(index=False))

# 8. Investigate repeated Order IDs
print("\nREPEATED ORDER IDs")
print(
    df[df["Order_ID"].duplicated(keep=False)]
    .to_string(index=False)
)


# 9. Validate sales calculation

df["Calculated_Sales"] = (
    df["Unit_Price_NGN"]
    * df["Units_Sold"]
    * (1 - df["Discount_Rate"])
)

df["Sales_Difference"] = (
    df["Sales_NGN"] - df["Calculated_Sales"]
)

print("\nSALES FORMULA VALIDATION")

print(
    df[["Order_ID", "Sales_NGN",
        "Calculated_Sales", "Sales_Difference"]]
    .head(10)
    .to_string(index=False)
)

print("\nNumber of sales calculation mismatches:")

print(
    (df["Sales_Difference"].abs() > 0.01).sum()
)

# 10. Investigate sales calculation mismatches

mismatch_mask = (
    df["Sales_Difference"].notna()
    & (df["Sales_Difference"].abs() > 0.01)
)

mismatches = df[mismatch_mask]

print("\nDETAILS OF SALES MISMATCHES")

print(
    mismatches[
        [
            "Order_ID",
            "Units_Sold",
            "Unit_Price_NGN",
            "Discount_Rate",
            "Sales_NGN",
            "Calculated_Sales",
            "Sales_Difference"
        ]
    ].to_string(index=False)
)

print("\nTOTAL MISMATCHES:", len(mismatches))

# 11. Check records excluded due to missing calculations

print("\nRECORDS WITH UNAVAILABLE CALCULATIONS")

print(
    df[df["Sales_Difference"].isna()][
        ["Order_ID", "Units_Sold", "Sales_NGN"]
    ].to_string(index=False)
)

# 12. Validate unit prices

print("\nINVALID UNIT PRICES")

invalid_prices = df[df["Unit_Price_NGN"] <= 0]

print(
    invalid_prices[
        ["Order_ID", "Unit_Price_NGN", "Sales_NGN"]
    ].to_string(index=False)
)


# 13. Validate discount rates

print("\nINVALID DISCOUNT RATES")

invalid_discounts = df[
    (df["Discount_Rate"] < 0) |
    (df["Discount_Rate"] > 1)
]

print(
    invalid_discounts[
        ["Order_ID", "Discount_Rate", "Sales_NGN"]
    ].to_string(index=False)
)


# 14. Count invalid records

print("\nDATA VALIDATION SUMMARY")

print("Invalid prices:", len(invalid_prices))
print("Invalid discounts:", len(invalid_discounts))
