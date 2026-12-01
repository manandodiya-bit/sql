"""
===============================================================================
SQL for Data Science: Session 17 Execution & Automated Verification Script
Tasks 1 to 4: NBFC HR Analysis (make_hr_seed.py & hr_insights.sql)
===============================================================================
"""

import os
import sqlite3
import pandas as pd

import make_hr_seed


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    cleaned = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "database", "nbfc_hr.db")
    insights_sql_path = os.path.join(base_dir, "hr_insights.sql")

    # Task 1: Generate hr_seed.sql and load into database/nbfc_hr.db
    print("=" * 80)
    print("TASK 1: Generate hr_seed.sql & Load into nbfc_hr")
    print("=" * 80)
    make_hr_seed.main()

    conn = sqlite3.connect(db_path)
    try:
        d_cnt = conn.execute("SELECT COUNT(*) FROM departments;").fetchone()[0]
        e_cnt = conn.execute("SELECT COUNT(*) FROM employees;").fetchone()[0]
        r_cnt = conn.execute("SELECT COUNT(*) FROM performance_reviews;").fetchone()[0]
        dept_headcounts = conn.execute(
            "SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;"
        ).fetchall()
        bad_sal_mod = conn.execute(
            "SELECT COUNT(*) FROM employees WHERE monthly_salary_inr % 500 != 0;"
        ).fetchone()[0]
        bad_ratings = conn.execute(
            "SELECT COUNT(*) FROM performance_reviews WHERE rating < 1 OR rating > 5 OR review_year NOT IN (2024, 2025);"
        ).fetchone()[0]

        assert d_cnt == 5 and e_cnt == 120 and r_cnt == 240
        assert all(cnt == 24 for _, cnt in dept_headcounts)
        assert bad_sal_mod == 0
        assert bad_ratings == 0
        print("[OK] All Task 1 seed constraints verified.\n")

        with open(insights_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        # Verify whole-file execution top-to-bottom
        conn.executescript(raw_sql)

        statements = split_sql_statements(raw_sql)
        assert len(statements) == 3, f"Expected 3 queries in hr_insights.sql, got {len(statements)}"

        # Task 2: Department report
        print("=" * 80)
        print("TASK 2: Department Compensation Report (5 Rows, Headcount 24)")
        print("=" * 80)
        df2 = pd.read_sql_query(statements[0], conn)
        print(df2.to_string(index=False))
        assert len(df2) == 5
        assert "dept_id" not in df2.columns
        assert (df2["headcount"] == 24).all()
        assert df2["total_salary_bill_inr"].is_monotonic_decreasing
        print("\n[OK] Confirmed 5 departments with headcount=24 sorted by total_salary_bill_inr DESC.\n")

        # Task 3: DENSE_RANK top 3 per department (>= 15 rows)
        print("=" * 80)
        print("TASK 3: Top 3 Salaries per Department (DENSE_RANK <= 3)")
        print("=" * 80)
        df3 = pd.read_sql_query(statements[1], conn)
        print(df3.to_string(index=False))
        print(f"\nRow count: {len(df3)}")
        assert len(df3) >= 15
        assert set(df3["salary_rank"]).issubset({1, 2, 3})
        print("[OK] Confirmed >= 15 rows with DENSE_RANK 1..3.\n")

        # Task 4: Overpaid underperformers (>1.3x dept_avg, 2025 rating <= 2)
        print("=" * 80)
        print("TASK 4: Insight Query (>1.3x Dept Avg & 2025 Rating <= 2)")
        print("=" * 80)
        df4 = pd.read_sql_query(statements[2], conn)
        print(df4.to_string(index=False))
        print(f"\nFlagged employee count: {len(df4)}")
        assert len(df4) > 0
        assert (df4["salary"] > 1.3 * df4["dept_avg"]).all()
        assert (df4["rating"] <= 2).all()
        print("[OK] Confirmed all insight constraints and non-empty result.\n")

        print("=" * 80)
        print("All Session 17 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
