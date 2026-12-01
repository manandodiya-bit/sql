-- ============================================================================
-- SQL for Data Science: Session 10 - JOINS - Part 2
-- File: fest_joins_part2.sql
-- Database: fest_db (seeded by Session 9's fest_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3.39+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 1: SELF JOIN - Referred Students and Their Referrers
-- Joins students to itself using aliases 's' and 'ref' on s.referred_by = ref.student_id.
-- Confirmed: Returns 25 rows (matching the 25 non-NULL referred_by values).
-- ============================================================================
SELECT
    s.student_name AS student,
    ref.student_name AS referred_by_name
FROM students s
INNER JOIN students ref
    ON s.referred_by = ref.student_id
ORDER BY s.student_id ASC;

-- ============================================================================
-- TASK 2: MULTIPLE JOIN - Registrations with Student, Event & Optional Referrer
-- Joins registrations, students, events, and a second copy of students (LEFT JOIN)
-- so students without a referrer still appear with referred_by_name = NULL.
-- Confirmed: Returns exactly 200 rows.
-- ============================================================================
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    ref.student_name AS referred_by_name
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
LEFT JOIN students ref
    ON s.referred_by = ref.student_id
ORDER BY r.reg_id ASC;

-- ============================================================================
-- TASK 3: DUPLICATE REGISTRATIONS - Insert 5 Duplicates & Detect via HAVING
-- Note: Session 9's fest_seed.sql defined UNIQUE (student_id, event_id) on
-- registrations. Rebuild registrations without that UNIQUE constraint so
-- duplicate (student_id, event_id) registrations (reg_id 201..205) can be inserted
-- cleanly across MySQL, PostgreSQL, and SQLite.
-- ============================================================================
CREATE TABLE registrations_temp AS
SELECT
    reg_id,
    student_id,
    event_id,
    reg_date
FROM registrations;

DROP TABLE registrations;

CREATE TABLE registrations (
    reg_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    event_id INTEGER NOT NULL,
    reg_date DATE NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (event_id) REFERENCES events(event_id)
);

INSERT INTO registrations (reg_id, student_id, event_id, reg_date)
SELECT
    reg_id,
    student_id,
    event_id,
    reg_date
FROM registrations_temp;

DROP TABLE registrations_temp;

-- Insert five duplicate registrations (reg_id 201 to 205) repeating reg_id 1 to 5 pairs:
-- (24, 6), (2, 2), (44, 2), (44, 1), (41, 2)
INSERT INTO registrations (reg_id, student_id, event_id, reg_date) VALUES
    (201, 24, 6, '2026-03-29'),
    (202, 2,  2, '2026-03-29'),
    (203, 44, 2, '2026-03-30'),
    (204, 44, 1, '2026-03-30'),
    (205, 41, 2, '2026-03-31');

-- Query duplicate (student_id, event_id) pairs using GROUP BY + HAVING COUNT(*) > 1
-- Confirmed: Returns exactly 5 rows, each with times_registered = 2.
SELECT
    s.student_name,
    e.event_name,
    COUNT(*) AS times_registered
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
GROUP BY
    r.student_id,
    r.event_id,
    s.student_name,
    e.event_name
HAVING COUNT(*) > 1
ORDER BY s.student_name ASC, e.event_name ASC;

-- ============================================================================
-- TASK 4: FULL JOIN EMULATION (MySQL & PostgreSQL Compatible)
-- Combines a LEFT JOIN and a RIGHT JOIN via UNION to return all students and
-- all registrations (205 registrations + 10 unregistered students = 215 rows).
-- ============================================================================
SELECT
    s.student_id AS student_id,
    s.student_name AS student_name,
    r.reg_id AS reg_id,
    r.event_id AS event_id
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id

UNION

SELECT
    s.student_id AS student_id,
    s.student_name AS student_name,
    r.reg_id AS reg_id,
    r.event_id AS event_id
FROM students s
RIGHT JOIN registrations r
    ON s.student_id = r.student_id
ORDER BY student_id ASC, reg_id ASC;
