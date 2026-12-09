
import sqlite3
from pathlib import Path

# Project folder
base_path = Path(__file__).resolve().parent.parent

# Database and SQL file paths
db_path = base_path / "data" / "zepto_festive.db"
sql_path = base_path / "sql" / "verify.sql"

# Connect to database
conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Read SQL file
sql_code = sql_path.read_text(encoding="utf-8")

print("Starting SQL Verification...")
print("--------------------------------")

# Execute each SQL query
for query in sql_code.split(";"):
    query = query.strip()

    if not query:
        continue

    cur.execute(query)

    if cur.description:
        columns = [col[0] for col in cur.description]
        print("\n", " | ".join(columns))

        for row in cur.fetchall():
            print(" | ".join(str(value) for value in row))

conn.close()

print("\n--------------------------------")
print("SQL Verification Completed!")
