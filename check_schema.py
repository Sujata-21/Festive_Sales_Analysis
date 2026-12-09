
import sqlite3

conn = sqlite3.connect("data/zepto_festive.db")
cursor = conn.cursor()

tables = [
    "skus",
    "weekly_sales",
    "committed_orders"
]

for table in tables:
    print("\n==========", table, "==========")
    cursor.execute(f"PRAGMA table_info({table})")

    for column in cursor.fetchall():
        print(column)

conn.close()
