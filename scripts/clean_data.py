
import pandas as pd
from pathlib import Path

# 1. Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Load existing cleaned dataset
INPUT_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Cleaned.csv"
)

# 3. Define output files
OUTPUT_FILE = (
    BASE_DIR / "data" / "cleaned"
    / "PrimeMart_Retail_Sales_2025_Deduplicated.csv"
)

LOG_FILE = BASE_DIR / "reports" / "cleaning_log.txt"

# 4. Load dataset
df = pd.read_csv(INPUT_FILE)

# 5. Record initial information
initial_rows = len(df)
initial_duplicates = df.duplicated().sum()

# 6. Remove exact duplicate records
df_cleaned = df.drop_duplicates().copy()

# 7. Record final information
final_rows = len(df_cleaned)
final_duplicates = df_cleaned.duplicated().sum()

# 8. Save new dataset
df_cleaned.to_csv(OUTPUT_FILE, index=False)

# 9. Generate cleaning log
with open(LOG_FILE, "w") as log:

    log.write("PRIMEMART DATA CLEANING LOG\n")
    log.write("=" * 40 + "\n")

    log.write(f"Initial rows: {initial_rows}\n")
    log.write(f"Initial duplicates: {initial_duplicates}\n")

    log.write(f"Rows after deduplication: {final_rows}\n")
    log.write(f"Remaining duplicates: {final_duplicates}\n")

    log.write(
        f"Duplicate records removed: "
        f"{initial_rows - final_rows}\n"
    )

print("DATA CLEANING COMPLETED")
print("Initial rows:", initial_rows)
print("Final rows:", final_rows)
print("Duplicates removed:", initial_rows - final_rows)
print("Remaining duplicates:", final_duplicates)
print("Saved dataset:", OUTPUT_FILE)
print("Cleaning log:", LOG_FILE)
