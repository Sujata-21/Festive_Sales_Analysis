-- Task 2: Verify the Data
-- Expected results:
-- SKUs: 21
-- Calendar weeks: 92
-- Weekly sales: 1760
-- Committed orders: 20
-- Festive weeks: 8
-- Regular weeks: 84

-- Check 1: Total SKUs
SELECT COUNT(*) AS total_skus
FROM skus;

-- Check 2: Total calendar weeks
SELECT COUNT(*) AS total_calendar_weeks
FROM calendar_weeks;

-- Check 3: Total weekly sales
SELECT COUNT(*) AS total_weekly_sales
FROM weekly_sales;

-- Check 4: Total committed orders
SELECT COUNT(*) AS total_committed_orders
FROM committed_orders;

-- Check 5: Season-wise calendar weeks
SELECT season, COUNT(*) AS total_weeks
FROM calendar_weeks
GROUP BY season
ORDER BY season;