-- ============================================================================
-- SQL for Data Science: Session 9 - JOINS - Part 1
-- File: fest_joins_part1.sql
-- Database: fest_db (populated by fest_seed.sql)
-- Dialect: PostgreSQL & SQLite 3.39+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 2: INNER JOIN - Registrations with Student Name & Event Details
-- Lists: reg_id, student_name, event_name, fee_inr, reg_date
-- Confirmed: Returns exactly 200 rows.
-- ============================================================================
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    r.reg_date
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
ORDER BY r.reg_id ASC;

-- ============================================================================
-- TASK 3: LEFT JOIN - Students with No Registration (No Subquery)
-- Starts from students, joins registrations, keeps only reg_id IS NULL.
-- Confirmed: Returns exactly 10 rows (students 51 to 60).
-- ============================================================================
SELECT
    s.student_id,
    s.student_name,
    s.branch,
    s.year
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id
WHERE r.reg_id IS NULL
ORDER BY s.student_id ASC;

-- ============================================================================
-- TASK 4: RIGHT JOIN - Events Nobody Registered For
-- Starts from registrations, keeps every event via RIGHT JOIN, filters reg_id IS NULL.
-- Confirmed: Returns exactly 2 rows (events 7 and 8).
-- ============================================================================
SELECT
    e.event_id,
    e.event_name,
    e.fee_inr,
    e.hall
FROM registrations r
RIGHT JOIN events e
    ON r.event_id = e.event_id
WHERE r.reg_id IS NULL
ORDER BY e.event_id ASC;
