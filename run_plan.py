
import sqlite3
import csv
import os
import re

DB_PATH = "data/zepto_festive.db"
SQL_PATH = "sql/04_plan.sql"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_script = file.read()

# Remove SQL comments
sql_script = re.sub(r"--.*", "", sql_script)

# Split the three queries
statements = [
    statement.strip()
    for statement in sql_script.split(";")
    if statement.strip()
]

os.makedirs("data", exist_ok=True)

for i, statement in enumerate(statements, start=1):
    print(f"\n========== QUERY {i} ==========")

    cursor.execute(statement)

    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()

    print(columns)
    for row in rows:
        print(row)

    print("Rows returned:", len(rows))

    # Export Query 1
    if i == 1:
        with open("data/sku_plan.csv", "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(columns)
            writer.writerows(rows)

        print("Exported: data/sku_plan.csv")

    # Export Query 2
    elif i == 2:
        with open("data/focus_weeks.csv", "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(columns)
            writer.writerows(rows)

        print("Exported: data/focus_weeks.csv")

conn.close()

print("\nTask 6 SQL execution completed.")
