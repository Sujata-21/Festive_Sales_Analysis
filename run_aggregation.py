
import sqlite3
import re

# Connect to database
conn = sqlite3.connect("data/zepto_festive.db")
cursor = conn.cursor()

# Read SQL file
with open("sql/02_aggregation_joins.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Remove SQL comments
sql_script = re.sub(r"--.*", "", sql_script)

# Execute each query separately
for i, statement in enumerate(sql_script.split(";"), start=1):
    statement = statement.strip()

    if statement:
        print("\n========== QUERY", i, "==========")

        try:
            cursor.execute(statement)

            columns = [description[0] for description in cursor.description]
            print(columns)

            rows = cursor.fetchall()

            for row in rows:
                print(row)

            print("Rows returned:", len(rows))

        except sqlite3.Error as error:
            print("SQL Error:", error)

conn.close()
