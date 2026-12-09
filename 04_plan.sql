
-- Task 6: Plan Table and Exports
-- File: 04_plan.sql

-- A. SKU Plan using five CTEs

WITH
pre_festive_baseline AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS pre_festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36
      AND stockout_days = 0
    GROUP BY sku_id
),

festive_weeks AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40
      AND stockout_days = 0
    GROUP BY sku_id
),

sku_level_uplift AS (
    SELECT
        p.sku_id,
        f.festive_avg / NULLIF(p.pre_festive_avg, 0) AS sku_uplift
    FROM pre_festive_baseline AS p
    INNER JOIN festive_weeks AS f
        ON p.sku_id = f.sku_id
    WHERE p.pre_festive_avg > 0
),

category_uplift AS (
    SELECT
        s.category,
        AVG(u.sku_uplift) AS category_uplift
    FROM sku_level_uplift AS u
    INNER JOIN skus AS s
        ON u.sku_id = s.sku_id
    GROUP BY s.category
),

current_baseline AS (
    SELECT
        sku_id,
        COUNT(*) AS clean_weeks,
        ROUND(AVG(units_sold * 1.0), 2) AS baseline_units
    FROM weekly_sales
    WHERE week_no BETWEEN 77 AND 88
      AND stockout_days = 0
    GROUP BY sku_id
)

SELECT
    s.sku_id,
    s.sku_name,
    s.category,
    cb.clean_weeks,
    cb.baseline_units,
    ROUND(cu.category_uplift, 4) AS category_uplift,
    ROUND(cb.baseline_units * cu.category_uplift, 0)
        AS planned_weekly_units,
    co.committed_weekly_units
FROM current_baseline AS cb
INNER JOIN skus AS s
    ON cb.sku_id = s.sku_id
INNER JOIN category_uplift AS cu
    ON s.category = cu.category
LEFT JOIN committed_orders AS co
    ON s.sku_id = co.sku_id
ORDER BY s.sku_id;


-- B. Clean Focus List rows for weeks 77-88

WITH focus_skus AS (
    SELECT 20 AS sku_id
    UNION ALL SELECT 6
    UNION ALL SELECT 17
    UNION ALL SELECT 13
    UNION ALL SELECT 19
    UNION ALL SELECT 1
    UNION ALL SELECT 10
    UNION ALL SELECT 11
)

SELECT
    ws.week_no,
    ws.sku_id,
    s.sku_name,
    s.category,
    ws.units_sold
FROM weekly_sales AS ws
INNER JOIN focus_skus AS fs
    ON ws.sku_id = fs.sku_id
INNER JOIN skus AS s
    ON ws.sku_id = s.sku_id
WHERE ws.week_no BETWEEN 77 AND 88
  AND ws.stockout_days = 0
ORDER BY ws.sku_id, ws.week_no;


-- C. Category uplift using ALL weeks (no stockout filter)

WITH
pre_festive_all AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS pre_festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36
    GROUP BY sku_id
),

festive_all AS (
    SELECT
        sku_id,
        AVG(units_sold * 1.0) AS festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40
    GROUP BY sku_id
),

sku_uplift_all AS (
    SELECT
        p.sku_id,
        f.festive_avg / NULLIF(p.pre_festive_avg, 0)
            AS sku_uplift
    FROM pre_festive_all AS p
    INNER JOIN festive_all AS f
        ON p.sku_id = f.sku_id
    WHERE p.pre_festive_avg > 0
)

SELECT
    s.category,
    ROUND(AVG(u.sku_uplift), 4) AS category_uplift_all_weeks
FROM sku_uplift_all AS u
INNER JOIN skus AS s
    ON u.sku_id = s.sku_id
GROUP BY s.category
ORDER BY s.category;
