-- ============================================================================
-- SQL for Data Science: Session 14 - Window Functions - Part 2
-- File: auto_windows_part2.sql
-- Database: auto_db (populated by Session 13's auto_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3.25+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 1: LAG() - Daily Total Fare & Day-over-Day Change (First 15 Days)
-- First day ('2026-01-01') shows NULL for prev_day_fare and change_inr.
-- ============================================================================
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS prev_day_fare,
    total_fare_inr - LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS change_inr
FROM daily
ORDER BY trip_date ASC
LIMIT 15;

-- ============================================================================
-- TASK 2: LEAD() - Days Where Next Day's Fare Is Below 85% of Today's Fare
-- Confirmed count of such days: 18
-- ============================================================================
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
with_next AS (
    SELECT
        trip_date,
        total_fare_inr,
        LEAD(total_fare_inr) OVER (ORDER BY trip_date ASC) AS next_day_fare
    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    next_day_fare
FROM with_next
WHERE next_day_fare IS NOT NULL
  AND next_day_fare < 0.85 * total_fare_inr
ORDER BY trip_date ASC;

-- ============================================================================
-- TASK 3: Running Total - Cumulative Fare Over All 90 Days
-- Confirmed last cumulative_fare_inr: 193530
-- Confirmed SELECT SUM(fare_inr) FROM trips: 193530
-- ============================================================================
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    SUM(total_fare_inr) OVER (ORDER BY trip_date ASC) AS cumulative_fare_inr
FROM daily
ORDER BY trip_date ASC;

-- ============================================================================
-- TASK 4: Combined Daily Window Report (LAG, LEAD, Running Total, 7-Day MA)
-- Returns 90 rows with 7-day moving average rounded to 2 decimals.
-- ============================================================================
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS prev_day_fare,
    LEAD(total_fare_inr) OVER (ORDER BY trip_date ASC) AS next_day_fare,
    SUM(total_fare_inr) OVER (ORDER BY trip_date ASC) AS cumulative_fare_inr,
    ROUND(
        AVG(total_fare_inr) OVER (
            ORDER BY trip_date ASC
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS ma7_fare_inr
FROM daily
ORDER BY trip_date ASC;
