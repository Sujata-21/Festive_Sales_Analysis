
import sqlite3
from pathlib import Path

# Database file location
db_path = Path(__file__).resolve().parent.parent / "data" / "zepto_festive.db"

print("Starting Database Verification...")
print("----------------------------------")

# Connect to database
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Check all tables
cur.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

tables = cur.fetchall()

print("\nDatabase Tables:")
for table in tables:
    print("-", table[0])

# Check row counts
print("\nTable Record Counts:")

expected_counts = {
    "skus": 21,
    "calendar_weeks": 92,
    "weekly_sales": 1760,
    "committed_orders": 20
}

for table, expected in expected_counts.items():
    cur.execute(f"SELECT COUNT(*) FROM {table}")
    count = cur.fetchone()[0]

    status = "PASS" if count == expected else "CHECK"

    print(f"{table}: {count} records (Expected: {expected}) - {status}")

conn.close()

print("\n----------------------------------")
print("Database Verification Completed!")
