-- ============================================================================
-- SQL for Data Science: Session 17 - SQL Project - HR Analysis
-- File: hr_insights.sql
-- Database: nbfc_hr (populated by hr_seed.sql)
-- Dialect: MySQL 8.0+, PostgreSQL & SQLite 3.25+ compatible
-- ============================================================================

-- ============================================================================
-- TASK 2: Department Compensation Summary Report
-- Shows dept_name (not dept_id), headcount (24 each), whole-rupee avg_salary_inr,
-- min_salary_inr, max_salary_inr, and total_salary_bill_inr sorted descending.
-- ============================================================================
SELECT
    d.dept_name,
    COUNT(e.emp_id) AS headcount,
    ROUND(AVG(e.monthly_salary_inr), 0) AS avg_salary_inr,
    MIN(e.monthly_salary_inr) AS min_salary_inr,
    MAX(e.monthly_salary_inr) AS max_salary_inr,
    SUM(e.monthly_salary_inr) AS total_salary_bill_inr
FROM employees e
INNER JOIN departments d
    ON e.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY total_salary_bill_inr DESC;

-- ============================================================================
-- TASK 3: Top 3 Salaries per Department Using DENSE_RANK()
-- Ranks employees within each department and filters salary_rank <= 3.
-- ============================================================================
WITH ranked_employees AS (
    SELECT
        d.dept_name,
        e.emp_name,
        e.designation,
        e.monthly_salary_inr,
        DENSE_RANK() OVER (
            PARTITION BY e.dept_id
            ORDER BY e.monthly_salary_inr DESC
        ) AS salary_rank
    FROM employees e
    INNER JOIN departments d
        ON e.dept_id = d.dept_id
)
SELECT
    dept_name,
    emp_name,
    designation,
    monthly_salary_inr,
    salary_rank
FROM ranked_employees
WHERE salary_rank <= 3
ORDER BY dept_name ASC, salary_rank ASC, emp_name ASC;

-- ============================================================================
-- TASK 4: Compensation vs Performance Alignment Insight Query
-- ============================================================================
-- Insight: Identifies 8 employees across all 5 NBFC departments earning >30% above their department average despite 2025 ratings <= 2 (including 4 top-3 earners: Emp_019, Emp_078, Emp_104, Emp_113).
WITH salary_vs_dept AS (
    SELECT
        e.emp_id,
        e.emp_name,
        d.dept_name,
        e.monthly_salary_inr AS salary,
        AVG(e.monthly_salary_inr) OVER (PARTITION BY e.dept_id) AS dept_avg
    FROM employees e
    INNER JOIN departments d
        ON e.dept_id = d.dept_id
)
SELECT
    s.emp_name,
    s.dept_name,
    s.salary,
    ROUND(s.dept_avg, 2) AS dept_avg,
    pr.rating
FROM salary_vs_dept s
INNER JOIN performance_reviews pr
    ON s.emp_id = pr.emp_id
WHERE pr.review_year = 2025
  AND pr.rating <= 2
  AND s.salary > 1.3 * s.dept_avg
ORDER BY s.dept_name ASC, s.salary DESC, s.emp_name ASC;
