
from pathlib import Path
import pandas as pd

# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Locate the Excel workbook
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "Attendee Dataset.xlsx"


def inspect_workbook():

    # Check whether the Excel file exists
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}\n"
            "Place Attendee Dataset.xlsx inside data/raw/"
        )

    # Open the Excel workbook
    excel = pd.ExcelFile(DATA_FILE)

    print("\nCAMPUSVERSE DATASET CHECK")
    print("=" * 40)

    # Read and inspect every sheet
    for sheet in excel.sheet_names:
        df = pd.read_excel(DATA_FILE, sheet_name=sheet)

        print(f"\nSheet: {sheet}")
        print(f"Rows: {len(df):,}")
        print(f"Columns: {len(df.columns)}")
        print("Column names:")
        print(list(df.columns))


if __name__ == "__main__":
    inspect_workbook()
