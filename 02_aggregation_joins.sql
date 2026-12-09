
-- Task 4: Aggregation and Joins
-- File: 02_aggregation_joins.sql


-- A. Inner Join: Category-wise sales and stockout totals

SELECT
    s.category,
    SUM(ws.units_sold) AS total_units,
    SUM(ws.stockout_days) AS total_stockout_days
FROM weekly_sales AS ws
INNER JOIN skus AS s
    ON ws.sku_id = s.sku_id
GROUP BY s.category
HAVING SUM(ws.units_sold) < 300000
ORDER BY total_units DESC;


-- B. Left Join: SKU-wise sales history

SELECT
    s.sku_id,
    s.sku_name,
    COUNT(ws.week_no) AS sku_week_weeks
FROM skus AS s
LEFT JOIN weekly_sales AS ws
    ON s.sku_id = ws.sku_id
GROUP BY s.sku_id, s.sku_name
ORDER BY sku_week_weeks ASC;


-- C. Season-wise Stockout Incidence using Two CTEs

WITH sku_week_data AS (
    SELECT
        ws.sku_id,
        ws.week_no,
        ws.stockout_days,
        cw.season
    FROM weekly_sales AS ws
    INNER JOIN calendar_weeks AS cw
        ON ws.week_no = cw.week_no
),

season_stockouts AS (
    SELECT
        season,
        COUNT(*) AS total_sku_weeks,
        SUM(
            CASE
                WHEN stockout_days > 0 THEN 1
                ELSE 0
            END
        ) AS affected_sku_weeks
    FROM sku_week_data
    GROUP BY season
)

SELECT
    season,
    total_sku_weeks,
    affected_sku_weeks,
    ROUND(
        affected_sku_weeks * 100.0 / total_sku_weeks,
        2
    ) AS incidence
FROM season_stockouts
ORDER BY season;
