-- ============================================================================
-- SQL for Data Science: Session 18 - Interview Questions + Final Revision
-- File: gym_interview.sql
-- Database: gym_db (populated by gym_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3.25+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 2A: Interview Question 1 - Members Who Never Visited (LEFT JOIN)
-- Confirmed: Returns 40 rows (members 261 to 300).
-- ============================================================================
SELECT
    m.member_id,
    m.member_name,
    m.email,
    m.joined_on
FROM members m
LEFT JOIN visits v
    ON m.member_id = v.member_id
WHERE v.visit_id IS NULL
ORDER BY m.member_id ASC;

-- ============================================================================
-- TASK 2B: Interview Question 2 - Second-Highest Plan Fee (MAX Subquery)
-- Constraint: No LIMIT or OFFSET used.
-- Confirmed: Returns 1 row (3900).
-- ============================================================================
SELECT MAX(fee_inr) AS second_highest_fee
FROM plans
WHERE fee_inr < (SELECT MAX(fee_inr) FROM plans);

-- ============================================================================
-- TASK 2C: Interview Question 3 - Shared Emails (GROUP BY + HAVING)
-- Confirmed: Returns 5 rows (5 pairs sharing an email).
-- ============================================================================
SELECT
    email,
    COUNT(*) AS member_count
FROM members
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY email ASC;

-- ============================================================================
-- TASK 3: Top 3 Members by Visit Count Within Each Plan (DENSE_RANK)
-- Confirmed row count: 13 (Plan 1 has a tie at rank 3 with 91 visits)
-- ============================================================================
WITH member_visit_counts AS (
    SELECT
        m.member_id,
        m.member_name,
        m.plan_id,
        p.plan_name,
        COUNT(v.visit_id) AS visit_count
    FROM members m
    INNER JOIN plans p
        ON m.plan_id = p.plan_id
    LEFT JOIN visits v
        ON m.member_id = v.member_id
    GROUP BY m.member_id, m.member_name, m.plan_id, p.plan_name
),
ranked_members AS (
    SELECT
        plan_id,
        plan_name,
        member_id,
        member_name,
        visit_count,
        DENSE_RANK() OVER (
            PARTITION BY plan_id
            ORDER BY visit_count DESC
        ) AS plan_rank
    FROM member_visit_counts
)
SELECT
    plan_id,
    plan_name,
    member_id,
    member_name,
    visit_count,
    plan_rank
FROM ranked_members
WHERE plan_rank <= 3
ORDER BY plan_id ASC, plan_rank ASC, member_id ASC;

-- ============================================================================
-- TASK 4: Optimization Basics - EXPLAIN Before & After Index Creation
-- Note: ANALYZE visits; updates planner statistics in SQLite & PostgreSQL
-- (in MySQL, run: ANALYZE TABLE visits;).
-- ============================================================================
ANALYZE visits;

-- Plan BEFORE index:
--   SQLite EXPLAIN QUERY PLAN: (2, 0, 158, 'SCAN visits')  -- Full table scan across all 20,000 rows
--   SQLite EXPLAIN bytecode: 13 opcodes (OpenRead -> Rewind -> Column -> Ne -> Next)
EXPLAIN SELECT visit_id, visit_date FROM visits WHERE member_id = 25;

CREATE INDEX idx_visits_member_id ON visits (member_id);

ANALYZE visits;

-- Plan AFTER index:
--   SQLite EXPLAIN QUERY PLAN: (3, 0, 87, 'SEARCH visits USING INDEX idx_visits_member_id (member_id=?)')
--   SQLite EXPLAIN bytecode: 14 opcodes (SeekGE on idx_visits_member_id -> DeferredSeek -> Rowid -> IdxGT)
EXPLAIN SELECT visit_id, visit_date FROM visits WHERE member_id = 25;
