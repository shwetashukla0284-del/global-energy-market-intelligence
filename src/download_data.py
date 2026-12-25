
import pandas as pd
from pathlib import Path

# 1. Define the dataset URL
DATA_URL = "https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv"

# 2. Identify the project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# 3. Define the raw data folder
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"

# 4. Create the folder if it doesn't exist
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# 5. Define the output file path
OUTPUT_FILE = RAW_DATA_DIR / "global_energy.csv"

# 6. Download the dataset
print("Downloading Global Energy dataset...")

try:
    df = pd.read_csv(DATA_URL)

    # Save the original downloaded data
    df.to_csv(OUTPUT_FILE, index=False)

    print("Dataset downloaded successfully!")
    print(f"File saved at: {OUTPUT_FILE}")
    print(f"Number of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")

except Exception as e:
    print("Error downloading dataset:", e)
