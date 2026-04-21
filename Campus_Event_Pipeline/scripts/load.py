import pandas as pd
import sqlite3

conn = sqlite3.connect("../data/events.db")

df = pd.read_csv("../data/processed/cleaned.csv")

df.to_sql("registrations", conn, if_exists="replace", index=False)

print("✅ Data Loaded into SQLite Database")

cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM registrations")
print("Total rows in DB:", cursor.fetchone()[0])