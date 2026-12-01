-- ============================================================================
-- SQL for Data Science: Session 12 - Task 4 Report
-- File: society_cte_report.sql
-- Returns top 5 flats with the highest share of their own tower's units.
-- Constraint: No window functions used.
-- ============================================================================

WITH
-- Compute total yearly electricity units consumed by each flat and its tower
flat_totals AS (
    SELECT
        f.flat_id,
        f.tower,
        SUM(m.units_kwh) AS total_units
    FROM flats f
    INNER JOIN meter_readings m
        ON f.flat_id = m.flat_id
    GROUP BY f.flat_id, f.tower
),
-- Compute total yearly electricity units consumed across each tower
tower_totals AS (
    SELECT
        tower,
        SUM(total_units) AS tower_units
    FROM flat_totals
    GROUP BY tower
)
SELECT
    ft.flat_id,
    ft.tower,
    ft.total_units,
    ROUND(ft.total_units * 100.0 / tt.tower_units, 1) AS flat_share_pct
FROM flat_totals ft
INNER JOIN tower_totals tt
    ON ft.tower = tt.tower
ORDER BY flat_share_pct DESC, ft.total_units DESC, ft.flat_id ASC
LIMIT 5;
