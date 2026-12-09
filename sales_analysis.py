
import sqlite3
from pathlib import Path

# Database path
base_path = Path(__file__).resolve().parent.parent
db_path = base_path / "data" / "zepto_festive.db"

# Connect to database
conn = sqlite3.connect(db_path)

query = """
SELECT
    c.season,
    COUNT(DISTINCT w.week_no) AS total_weeks,
    SUM(w.units_sold) AS total_units_sold,
    ROUND(AVG(w.units_sold), 2) AS avg_weekly_units
FROM weekly_sales w
JOIN calendar_weeks c
    ON w.week_no = c.week_no
GROUP BY c.season
ORDER BY c.season;
"""

results = conn.execute(query).fetchall()

print("\nFESTIVE vs REGULAR SALES ANALYSIS")
print("--------------------------------------")

for row in results:
    print(f"\nSeason: {row[0]}")
    print(f"Total Weeks: {row[1]}")
    print(f"Total Units Sold: {row[2]}")
    print(f"Average Weekly Units: {row[3]}")

conn.close()
