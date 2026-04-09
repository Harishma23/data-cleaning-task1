import pandas as pd

# Load dataset (FIXED encoding issue)
df = pd.read_csv("superstore.csv", encoding='latin1')

# Show first rows
print("First 5 rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# ---------------- CLEANING ---------------- #

# Fill missing values
df = df.fillna("Unknown")

# Remove duplicates
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Convert date columns (if present)
if 'order_date' in df.columns:
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

if 'ship_date' in df.columns:
    df['ship_date'] = pd.to_datetime(df['ship_date'], errors='coerce')

# Standardize text columns
if 'country' in df.columns:
    df['country'] = df['country'].str.lower()

# Save cleaned dataset
df.to_csv("cleaned_superstore.csv", index=False)

print("\n✅ Data Cleaning Completed Successfully!")