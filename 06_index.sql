
-- Task 8: Index and Query Plan
-- File: 06_index.sql

-- A. Query plan BEFORE creating the index

EXPLAIN QUERY PLAN
SELECT *
FROM weekly_sales
WHERE sku_id = 13;


-- B. Create index on sku_id

CREATE INDEX idx_ws_sku
ON weekly_sales(sku_id);


-- C. Query plan AFTER creating the index

EXPLAIN QUERY PLAN
SELECT *
FROM weekly_sales
WHERE sku_id = 13;


-- Reason:
-- sku_id is suitable for an index because queries frequently
-- filter or join weekly_sales records using sku_id.
