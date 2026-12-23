
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from matplotlib.ticker import FuncFormatter
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "cleaned" / "PrimeMart_Retail_Sales_2025_Analysis_Ready.csv"

OUTPUT_DIR = BASE_DIR / "visuals"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Prepare sales data
df["Sales_NGN"] = pd.to_numeric(df["Sales_NGN"], errors="coerce")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# --------------------------------
# 1. SALES BY PRODUCT
# --------------------------------

product_sales = (
    df.groupby("Product")["Sales_NGN"]
    .sum()
    .sort_values()
)

plt.figure(figsize=(11, 7))
bars = plt.barh(product_sales.index, product_sales.values)

plt.title("Recorded Sales by Product - 2025")
plt.xlabel("Recorded Sales (₦ millions)")
plt.gca().xaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f"₦{ x / 1_000_000:.1f}m")
)
plt.ylabel("Product")

for bar in bars:
    value = bar.get_width()
    plt.text(value, bar.get_y() + bar.get_height() / 2,
             f" {value:,.0f}", va="center", fontsize=8)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_product.png", dpi=300)
plt.close()

# --------------------------------
# 2. SALES BY BRANCH
# --------------------------------

branch_sales = (
    df.groupby("Branch")["Sales_NGN"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
bars = plt.bar(branch_sales.index, branch_sales.values)

plt.title("Recorded Sales by Branch - 2025")
plt.xlabel("Branch")
plt.ylabel("Recorded Sales (₦ millions)")
plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f"₦{ x / 1_000_000:.1f}m")
)
plt.ylim(bottom=0)
plt.gcf().set_size_inches(12, 7)
plt.xticks(rotation=20, ha="right")

for bar in bars:
    value = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2,
             value, f"{value:,.0f}",
             ha="center", va="bottom", fontsize=8)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "sales_by_branch.png", dpi=300)
plt.close()

# --------------------------------
# 3. MONTHLY SALES TREND
# --------------------------------

valid_dates = df.dropna(subset=["Order_Date"]).copy()

monthly_sales = (
    valid_dates.groupby(valid_dates["Order_Date"].dt.month)["Sales_NGN"]
    .sum()
)

monthly_sales.index = pd.to_datetime(
    monthly_sales.index.astype(str),
    format="%m"
).month_name()

plt.figure(figsize=(11, 6))
plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Recorded Sales Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Recorded Sales (₦ millions)")
plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f"₦{ x / 1_000_000:.1f}m")
)
plt.ylim(bottom=0)
plt.gcf().set_size_inches(12, 7)
plt.xticks(rotation=30, ha="right")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_sales_trend.png", dpi=300)
plt.close()

# --------------------------------
# 4. QUARTERLY SALES
# --------------------------------

quarterly_sales = (
    valid_dates.groupby(valid_dates["Order_Date"].dt.quarter)["Sales_NGN"]
    .sum()
)

quarterly_sales.index = ["Q" + str(q) for q in quarterly_sales.index]

plt.figure(figsize=(9, 6))
bars = plt.bar(quarterly_sales.index, quarterly_sales.values)

plt.title("Quarterly Recorded Sales - 2025")
plt.xlabel("Quarter")
plt.ylabel("Recorded Sales (₦ millions)")

plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f"₦{ x / 1_000_000:.1f}m")
)

plt.ylim(bottom=0)
for bar in bars:
    value = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2,
             value, f"{value:,.0f}",
             ha="center", va="bottom")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "quarterly_sales.png", dpi=300)
plt.close()

print("CHART GENERATION COMPLETED")
print("Charts saved in:", OUTPUT_DIR)
print("1. sales_by_product.png")
print("2. sales_by_branch.png")
print("3. monthly_sales_trend.png")
print("4. quarterly_sales.png")
