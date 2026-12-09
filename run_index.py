
import sqlite3

DB_PATH = "data/zepto_festive.db"
SQL_PATH = "sql/06_index.sql"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_script = file.read()

print("\n========== TASK 8: INDEX CHECK ==========")

statements = [
    statement.strip()
    for statement in sql_script.split(";")
    if statement.strip()
]

for i, statement in enumerate(statements, start=1):
    print(f"\n========== QUERY {i} ==========")

    cursor.execute(statement)

    if cursor.description:
        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

        print(columns)
        for row in rows:
            print(row)

conn.commit()
conn.close()

print("\nTask 8 execution completed.")
