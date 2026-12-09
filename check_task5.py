
import sqlite3

conn = sqlite3.connect("data/zepto_festive.db")
cursor = conn.cursor()

cursor.execute("""
SELECT DISTINCT category
FROM skus;
""")

print("Exact category names:")

for row in cursor.fetchall():
    print(repr(row[0]))

cursor.execute("""
SELECT MIN(week_no), MAX(week_no)
FROM weekly_sales;
""")

print("Sales week range:", cursor.fetchone())

conn.close()
