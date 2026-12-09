
import sqlite3
import re

conn = sqlite3.connect("data/zepto_festive.db")
cursor = conn.cursor()

with open("sql/01_foundations.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Remove SQL comments
sql_script = re.sub(r"--.*", "", sql_script)

# Run each query separately
for statement in sql_script.split(";"):
    statement = statement.strip()

    if statement:
        print("\n" + "=" * 50)
        print(statement)
        print("=" * 50)

        cursor.execute(statement)
        rows = cursor.fetchall()

        for row in rows:
            print(row)

        print("Rows returned:", len(rows))

conn.close()
