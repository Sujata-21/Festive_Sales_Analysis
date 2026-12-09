import sqlite3

def fetch_rows(sql):
    conn = sqlite3.connect("zepto_festive.db")
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql).fetchall()]
    conn.close()
    return rows

# ---- write your code below this line ----
# Write your code below this marker

# 1. Fetch weekly sales data with category and season
query = """
SELECT w.week_no, w.sku_id, s.category,
       w.units_sold, w.stockout_days, c.season
FROM weekly_sales w
JOIN skus s ON w.sku_id = s.sku_id
JOIN calendar_weeks c ON w.week_no = c.week_no
"""

rows = fetch_rows(query)


# 2. Function to get clean sales values for a SKU
def clean_values(rows, sku_id, first_week, last_week):
    values = []

    for row in rows:
        if (
            row["sku_id"] == sku_id
            and first_week <= row["week_no"] <= last_week
            and row["stockout_days"] == 0
        ):
            values.append(row["units_sold"])

    return values


# 3. Function to calculate average
def mean_of(values):
    if len(values) == 0:
        return 0

    return sum(values) / len(values)


# 4. Build SKU IDs and SKU-to-category dictionary
sku_ids = []
sku_categories = {}

for row in rows:
    sku_id = row["sku_id"]

    if sku_id not in sku_ids:
        sku_ids.append(sku_id)

    sku_categories[sku_id] = row["category"]


# 5. Get SQL baseline values
baseline_sql = fetch_rows("""
SELECT sku_id,
       ROUND(AVG(units_sold), 2) AS b
FROM weekly_sales
WHERE week_no BETWEEN 77 AND 88
  AND stockout_days = 0
GROUP BY sku_id
""")

sql_baselines = {}

for row in baseline_sql:
    sql_baselines[row["sku_id"]] = row["b"]


# 6. Cross-check Python baseline against SQL baseline
lines = []
failures = 0

for sku_id in sorted(sku_ids):
    values = clean_values(rows, sku_id, 77, 88)
    python_baseline = round(mean_of(values), 2)
    sql_baseline = sql_baselines[sku_id]

    if python_baseline == sql_baseline:
        status = "OK"
    else:
        status = "MISMATCH"
        failures += 1

    lines.append(
        f"SKU {sku_id} | clean weeks {len(values)} | "
        f"baseline {python_baseline:.2f} | "
        f"SQL {sql_baseline:.2f} | {status}"
    )


# 7. Cross-check stock-out incidence by season
season_total = {}
season_stockouts = {}

for row in rows:
    season = row["season"]

    if season not in season_total:
        season_total[season] = 0
        season_stockouts[season] = 0

    season_total[season] += 1

    if row["stockout_days"] > 0:
        season_stockouts[season] += 1


expected_incidence = {
    "Festive": 22.50,
    "Regular": 6.01
}

for season in sorted(season_total):
    incidence = round(
        season_stockouts[season] / season_total[season] * 100,
        2
    )

    lines.append(
        f"{season} | stock-out incidence {incidence:.2f}%"
    )

    if incidence != expected_incidence[season]:
        failures += 1


# 8. Calculate Python category uplift
category_uplifts = {}

for sku_id in sku_ids:
    baseline_values = clean_values(rows, sku_id, 25, 36)
    festive_values = clean_values(rows, sku_id, 37, 40)

    if len(baseline_values) > 0 and len(festive_values) > 0:
        baseline_average = mean_of(baseline_values)
        festive_average = mean_of(festive_values)

        sku_uplift = festive_average / baseline_average
        category = sku_categories[sku_id]

        if category not in category_uplifts:
            category_uplifts[category] = []

        category_uplifts[category].append(sku_uplift)


# Average SKU uplifts within each category
python_category_uplifts = {}

for category, uplifts in category_uplifts.items():
    python_category_uplifts[category] = mean_of(uplifts)


# 9. Get SQL category uplift values
sql_uplift_rows = fetch_rows("""
WITH bp AS (
    SELECT sku_id, AVG(units_sold) AS a
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36
      AND stockout_days = 0
    GROUP BY sku_id
),
fp AS (
    SELECT sku_id, AVG(units_sold) AS a
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40
      AND stockout_days = 0
    GROUP BY sku_id
)
SELECT s.category, AVG(fp.a / bp.a) AS u
FROM skus s
JOIN bp ON s.sku_id = bp.sku_id
JOIN fp ON s.sku_id = fp.sku_id
GROUP BY s.category
""")

sql_category_uplifts = {}

for row in sql_uplift_rows:
    sql_category_uplifts[row["category"]] = row["u"]


# 10. Compare Python and SQL category uplifts
for category in sorted(python_category_uplifts):
    python_uplift = python_category_uplifts[category]
    sql_uplift = sql_category_uplifts[category]

    if abs(python_uplift - sql_uplift) < 0.0001:
        status = "OK"
    else:
        status = "MISMATCH"
        failures += 1

    lines.append(
        f"{category} | uplift {python_uplift:.4f} | "
        f"SQL {sql_uplift:.4f} | {status}"
    )


# 11. Final result
if failures == 0:
    lines.append("ALL CHECKS PASSED")
else:
    lines.append(f"CHECKS FAILED: {failures}")

print("\n".join(lines))