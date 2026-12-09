

-- Task 7: Hold-back Check
-- File: 05_holdback.sql

-- Compare clean-week baseline (Weeks 73-84)
-- against actual average sales (Weeks 85-88)

WITH sku_baseline AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS baseline_units
    FROM weekly_sales
    WHERE week_no BETWEEN 73 AND 84
      AND stockout_days = 0
    GROUP BY sku_id
),

sku_actual AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS actual_units
    FROM weekly_sales
    WHERE week_no BETWEEN 85 AND 88
    GROUP BY sku_id
),

sku_gaps AS (
    SELECT
        s.sku_id,
        s.category,
        b.baseline_units,
        a.actual_units,
        (a.actual_units - b.baseline_units)
            * 100.0 / NULLIF(b.baseline_units, 0) AS gap_pct
    FROM sku_baseline AS b
    INNER JOIN sku_actual AS a
        ON b.sku_id = a.sku_id
    INNER JOIN skus AS s
        ON b.sku_id = s.sku_id
    WHERE b.baseline_units > 0
)

SELECT
    category,
    COUNT(*) AS sku_count,
    ROUND(AVG(gap_pct), 2) AS avg_gap_pct
FROM sku_gaps
GROUP BY category
ORDER BY category;
