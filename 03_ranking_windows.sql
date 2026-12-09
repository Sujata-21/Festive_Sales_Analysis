
-- Task 5: Ranking and Window Functions
-- File: 03_ranking_windows.sql


-- A. Top 2 SKUs in Each Category (Weeks 37-40)

WITH sku_totals AS (
    SELECT
        s.sku_id,
        s.sku_name,
        s.category,
        SUM(ws.units_sold) AS total_units
    FROM weekly_sales AS ws
    INNER JOIN skus AS s
        ON ws.sku_id = s.sku_id
    WHERE ws.week_no BETWEEN 37 AND 40
    GROUP BY
        s.sku_id,
        s.sku_name,
        s.category
),

ranked_skus AS (
    SELECT
        sku_id,
        sku_name,
        category,
        total_units,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_units DESC
        ) AS sku_rank
    FROM sku_totals
)

SELECT
    sku_id,
    sku_name,
    category,
    total_units,
    sku_rank
FROM ranked_skus
WHERE sku_rank <= 2
ORDER BY category, sku_rank;


-- B. Running Total for Sweets and Mithai (Weeks 33-40)


SELECT
    ws.week_no,
    SUM(ws.units_sold) AS weekly_units,
    SUM(SUM(ws.units_sold)) OVER (
        ORDER BY ws.week_no
    ) AS running_units
FROM weekly_sales AS ws
INNER JOIN skus AS s
    ON ws.sku_id = s.sku_id
WHERE s.category = 'Sweets & Mithai'
  AND ws.week_no BETWEEN 33 AND 40
GROUP BY ws.week_no
ORDER BY ws.week_no;
