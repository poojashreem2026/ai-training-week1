import pandas as pd

# 1. Load employee dataset
df = pd.read_csv("data/employees.csv")

# 2. Before cleaning summary
before = {
    "Rows": len(df),
    "Missing Values": df.isnull().sum().sum(),
    "Duplicates": df.duplicated().sum()
}

# 3. Fix data types
df["ID"] = pd.to_numeric(df["ID"], errors="coerce")
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

# 4. Standardise text
for col in ["Name", "Department", "City"]:
    df[col] = df[col].astype("string").str.strip().str.title()
    df[col] = df[col].replace("", pd.NA)

# 5. Handle missing values

# ID is essential, so drop missing IDs
df = df.dropna(subset=["ID"])
df["ID"] = df["ID"].astype(int)

# Fill missing salary with median
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# Do not guess missing employee names
df["Name"] = df["Name"].fillna("Unknown")

# Fill missing categories with mode
for col in ["Department", "City"]:
    mode = df[col].mode()
    value = mode.iloc[0] if not mode.empty else "Unknown"
    df[col] = df[col].fillna(value)

# 6. Remove duplicate records
df = df.drop_duplicates()

# 7. Convert categories
df["Department"] = df["Department"].astype("category")
df["City"] = df["City"].astype("category")

# 8. Detect salary outliers using IQR
Q1 = df["Salary"].quantile(0.25)
Q3 = df["Salary"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["Salary"] < lower) |
    (df["Salary"] > upper)
]

# Keep outliers for manual verification
print("Salary Outliers:", len(outliers))

# 9. After cleaning summary
after = {
    "Rows": len(df),
    "Missing Values": df.isnull().sum().sum(),
    "Duplicates": df.duplicated().sum()
}

summary = pd.DataFrame({
    "Before": before,
    "After": after
})

print("\nBefore and After Cleaning:")
print(summary)

print("\nCleaned Employee Data:")
print(df)

# 10. Save cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

# Save summary
summary.to_csv("data/cleaning_summary.csv")

print("\nData Cleaning Completed Successfully!")
print("clean_data.csv saved successfully!")