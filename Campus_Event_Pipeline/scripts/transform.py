import pandas as pd
import os

os.makedirs("../data/processed", exist_ok=True)

df = pd.read_csv("../data/raw/events.csv")

print("Before Cleaning:", df.shape)

# Remove missing values
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# Convert date
df['date'] = pd.to_datetime(df['date'])

print("After Cleaning:", df.shape)

df.to_csv("../data/processed/cleaned.csv", index=False)

print("✅ Data Cleaned and Saved")
print("Missing values before:\n", df.isnull().sum())