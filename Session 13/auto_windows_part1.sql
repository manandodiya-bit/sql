-- ============================================================================
-- SQL for Data Science: Session 13 - Window Functions - Part 1
-- File: auto_windows_part1.sql
-- Database: auto_db (populated by auto_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3.25+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 2: Window Aggregate - Top 20 Most Expensive Trips vs Overall Average
-- AVG(fare_inr) OVER () computes the average across all 900 trips before
-- ORDER BY fare_inr DESC, trip_id ASC and LIMIT 20 are applied.
-- ============================================================================
SELECT
    trip_id,
    distance_km,
    fare_inr,
    ROUND(AVG(fare_inr) OVER (), 2) AS avg_fare_all,
    ROUND(fare_inr - AVG(fare_inr) OVER (), 2) AS diff_from_avg
FROM trips
ORDER BY fare_inr DESC, trip_id ASC
LIMIT 20;

-- ============================================================================
-- TASK 3: Window Ranking - ROW_NUMBER(), RANK(), DENSE_RANK() Side by Side
-- Lists the 15 longest trips. ROW_NUMBER uses trip_id as a tie-breaker so
-- tied distances receive unique sequential numbers (1..15), whereas RANK and
-- DENSE_RANK assign the same rank (1) to every tied 25 km trip.
-- ============================================================================
SELECT
    trip_id,
    distance_km,
    ROW_NUMBER() OVER (ORDER BY distance_km DESC, trip_id ASC) AS row_num,
    RANK() OVER (ORDER BY distance_km DESC) AS rnk,
    DENSE_RANK() OVER (ORDER BY distance_km DESC) AS dense_rnk
FROM trips
ORDER BY distance_km DESC, trip_id ASC
LIMIT 15;

-- ============================================================================
-- TASK 4: Partitioned Ranking - Top 3 Highest-Earning Drivers in Each City
-- CTE 1 aggregates total_fare per driver; CTE 2 assigns ROW_NUMBER() partitioned
-- by city; final SELECT filters city_rank <= 3 to return 12 rows (4 cities * 3).
-- ============================================================================
WITH driver_totals AS (
    SELECT
        d.driver_id,
        d.driver_name,
        d.city,
        SUM(t.fare_inr) AS total_fare
    FROM drivers d
    INNER JOIN trips t
        ON d.driver_id = t.driver_id
    GROUP BY d.driver_id, d.driver_name, d.city
),
ranked_drivers AS (
    SELECT
        driver_id,
        driver_name,
        city,
        total_fare,
        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY total_fare DESC, driver_id ASC
        ) AS city_rank
    FROM driver_totals
)
SELECT
    city,
    city_rank,
    driver_id,
    driver_name,
    total_fare
FROM ranked_drivers
WHERE city_rank <= 3
ORDER BY city ASC, city_rank ASC;
