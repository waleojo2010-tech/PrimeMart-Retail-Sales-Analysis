import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Deduplicated.csv"
)

OUTPUT_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Missing_Values_Handled.csv"
)

df = pd.read_csv(INPUT_FILE)

# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

# Save the dataset
df.to_csv(OUTPUT_FILE, index=False)

print("MISSING VALUE HANDLING COMPLETED")
print("Dataset shape:", df.shape)
print("Missing dates:", df["Order_Date"].isna().sum())
print("Missing quantities:", df["Units_Sold"].isna().sum())
print("Saved dataset:", OUTPUT_FILE)
