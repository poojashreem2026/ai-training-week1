import pandas as pd
from pathlib import Path

# Step 1: Read Employee CSV File
file_path = Path(__file__).parent / "data" / "employees.csv"

df = pd.read_csv(file_path)

print("Employee Data:")
print(df.head())

print("\nData Loaded Successfully!")