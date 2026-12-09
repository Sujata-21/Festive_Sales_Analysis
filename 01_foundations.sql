
-- Task 3: Foundational Queries
-- File: 01_foundations.sql

-- A. SKUs in Pooja and Decor category
SELECT *
FROM skus
WHERE category = 'Pooja and Decor';


-- B. Distinct list of categories
SELECT DISTINCT category
FROM skus;


-- C. Three highest priced SKUs
SELECT *
FROM skus
ORDER BY unit_price_inr DESC
LIMIT 3;


-- D. SKUs in Sweets and Mithai or Pooja and Decor
SELECT *
FROM skus
WHERE category IN ('Sweets and Mithai', 'Pooja and Decor');


-- E. SKUs priced between 100 and 300 INR inclusive
SELECT *
FROM skus
WHERE unit_price_inr BETWEEN 100 AND 300;


-- F. SKUs whose name contains books
SELECT *
FROM skus
WHERE sku_name LIKE '%books%';


-- G. SKUs with no confirmed lead time days
SELECT *
FROM skus
WHERE confirmed_lead_time_days IS NULL;


-- H. Calculate tax amount for each SKU
SELECT
    sku_name,
    unit_price_inr,
    ROUND(unit_price_inr * 0.18, 2) AS tax_amount
FROM skus;
