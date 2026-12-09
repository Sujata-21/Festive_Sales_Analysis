
import sqlite3

DB_PATH = "data/zepto_festive.db"
SQL_PATH = "sql/05_holdback.sql"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_script = file.read()

print("\n========== TASK 7: HOLD-BACK CHECK ==========")

cursor.execute(sql_script)

columns = [description[0] for description in cursor.description]
rows = cursor.fetchall()

print(columns)

for row in rows:
    print(row)

print("\nRows returned:", len(rows))

conn.close()

print("\nTask 7 execution completed.")

