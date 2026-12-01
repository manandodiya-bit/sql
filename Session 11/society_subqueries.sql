-- ============================================================================
-- SQL for Data Science: Session 11 - Subqueries
-- File: society_subqueries.sql
-- Database: society_db (populated by society_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3 compatible
-- ============================================================================

-- ============================================================================
-- TASK 2: WHERE Subquery - Meter Readings Above Overall Average units_kwh
-- Overall AVG(units_kwh) = 292.725
-- Confirmed row count: 281
-- ============================================================================
SELECT
    reading_id,
    flat_id,
    reading_month,
    units_kwh,
    bill_inr
FROM meter_readings
WHERE units_kwh > (SELECT AVG(units_kwh) FROM meter_readings)
ORDER BY reading_id ASC;

-- ============================================================================
-- TASK 3: Nested Subquery (IN + HAVING + Inner Average Subquery)
-- Flats whose yearly total bill exceeds average yearly bill per flat (26345.25)
-- Confirmed flat count: 25
-- ============================================================================
SELECT
    flat_id,
    tower,
    bhk
FROM flats
WHERE flat_id IN (
    SELECT flat_id
    FROM meter_readings
    GROUP BY flat_id
    HAVING SUM(bill_inr) > (
        SELECT SUM(bill_inr) / COUNT(DISTINCT flat_id)
        FROM meter_readings
    )
)
ORDER BY flat_id ASC;

-- ============================================================================
-- TASK 4: Correlated Subquery in SELECT List - Yearly Total Units per Flat
-- Confirmed sum of 50 total_units values: 175635
-- Confirmed SELECT SUM(units_kwh) FROM meter_readings: 175635
-- ============================================================================
SELECT
    f.flat_id,
    f.tower,
    (
        SELECT SUM(m.units_kwh)
        FROM meter_readings m
        WHERE m.flat_id = f.flat_id
    ) AS total_units
FROM flats f
ORDER BY f.flat_id ASC;
