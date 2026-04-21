import pandas as pd

df = pd.read_csv("../data/raw/events.csv")

print("✅ Data Loaded Successfully")
print("\nFirst 5 rows:\n", df.head())
print("\nInfo:\n")
print(df.info())