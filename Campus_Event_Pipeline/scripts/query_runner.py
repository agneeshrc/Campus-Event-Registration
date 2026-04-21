import sqlite3

conn = sqlite3.connect("../data/events.db")
cursor = conn.cursor()

queries = [
    "SELECT event_name, COUNT(*) FROM registrations GROUP BY event_name;",
    "SELECT department, COUNT(*) FROM registrations GROUP BY department;"
]

for q in queries:
    print("\nQuery:", q)
    cursor.execute(q)
    for row in cursor.fetchall():
        print(row)