-- ============================================================================
-- SQL for Data Science: Session 12 - CTE (WITH Clause)
-- File: society_cte.sql
-- Database: society_db (populated by Session 11's society_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3 compatible
-- ============================================================================

-- ============================================================================
-- TASK 1: Single CTE (flat_totals) - Flats Above Average Yearly Total Bill
-- Confirms flat count (25) matches Session 11's nested subquery result.
-- ============================================================================
WITH flat_totals AS (
    SELECT
        flat_id,
        SUM(units_kwh) AS total_units,
        SUM(bill_inr) AS total_bill
    FROM meter_readings
    GROUP BY flat_id
)
SELECT
    f.flat_id,
    f.tower,
    f.bhk,
    ft.total_units,
    ft.total_bill
FROM flat_totals ft
INNER JOIN flats f
    ON ft.flat_id = f.flat_id
WHERE ft.total_bill > (SELECT AVG(total_bill) FROM flat_totals)
ORDER BY f.flat_id ASC;

-- ============================================================================
-- TASK 2: Multiple CTEs (tower_totals & grand_total) - Tower Share %
-- Returns 4 rows (Towers A-D) whose share_pct values sum to ~100.0%.
-- ============================================================================
WITH tower_totals AS (
    SELECT
        f.tower,
        SUM(m.units_kwh) AS tower_units
    FROM flats f
    INNER JOIN meter_readings m
        ON f.flat_id = m.flat_id
    GROUP BY f.tower
),
grand_total AS (
    SELECT
        SUM(units_kwh) AS overall_units
    FROM meter_readings
)
SELECT
    tt.tower,
    tt.tower_units,
    ROUND(tt.tower_units * 100.0 / gt.overall_units, 1) AS share_pct
FROM tower_totals tt
CROSS JOIN grand_total gt
ORDER BY tt.tower ASC;

-- ============================================================================
-- TASK 3: Recursive CTE (months 1..12) Joined to meter_readings
-- Generates months 1..12 and aggregates monthly total_units and total_bill.
-- (Note: On DATE columns in MySQL/PostgreSQL, EXTRACT(MONTH FROM reading_month)
--  can be used -- SUBSTR works portably on 'YYYY-MM' across MySQL, PostgreSQL & SQLite.)
-- ============================================================================
WITH RECURSIVE months AS (
    SELECT 1 AS m
    UNION ALL
    SELECT m + 1
    FROM months
    WHERE m < 12
)
SELECT
    mo.m AS month_num,
    SUM(mr.units_kwh) AS total_units,
    SUM(mr.bill_inr) AS total_bill
FROM months mo
LEFT JOIN meter_readings mr
    ON SUBSTR(mr.reading_month, 6, 2) = SUBSTR('010203040506070809101112', (mo.m - 1) * 2 + 1, 2)
GROUP BY mo.m
ORDER BY mo.m ASC;
