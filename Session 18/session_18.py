"""
===============================================================================
SQL for Data Science: Session 18 Execution & Automated Verification Script
Tasks 1 to 4: Gym Interview Questions, Window Ranking & Index Optimization
===============================================================================
"""

import os
import re
import sqlite3
import pandas as pd

import make_gym_seed


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    cleaned = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "database", "gym_db.db")
    interview_sql_path = os.path.join(base_dir, "gym_interview.sql")

    # Task 1: Generate gym_seed.sql and load into database/gym_db.db
    print("=" * 80)
    print("TASK 1: Generate gym_seed.sql & Load into gym_db")
    print("=" * 80)
    make_gym_seed.main()

    conn = sqlite3.connect(db_path)
    try:
        p_cnt = conn.execute("SELECT COUNT(*) FROM plans;").fetchone()[0]
        m_cnt = conn.execute("SELECT COUNT(*) FROM members;").fetchone()[0]
        v_cnt = conn.execute("SELECT COUNT(*) FROM visits;").fetchone()[0]
        v_261_300 = conn.execute(
            "SELECT COUNT(*) FROM visits WHERE member_id BETWEEN 261 AND 300;"
        ).fetchone()[0]
        v_distinct = conn.execute(
            "SELECT COUNT(DISTINCT member_id) FROM visits;"
        ).fetchone()[0]

        assert p_cnt == 4 and m_cnt == 300 and v_cnt == 20000
        assert v_261_300 == 0
        assert v_distinct == 260
        print("[OK] All Task 1 seed constraints verified (members 261..300 have 0 visits).\n")

        with open(interview_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        # Verify top-to-bottom whole-file execution succeeds on a fresh DB
        conn.executescript(raw_sql)

        # Re-seed fresh DB so we can step through statements and capture BEFORE/AFTER EXPLAIN plans
        conn.close()
        make_gym_seed.main()
        conn = sqlite3.connect(db_path)

        statements = split_sql_statements(raw_sql)
        assert len(statements) == 9, f"Expected 9 statements in gym_interview.sql, got {len(statements)}"

        # Task 2A: Never visited (40 rows)
        print("=" * 80)
        print("TASK 2A: Members Who Never Visited (LEFT JOIN, 40 Rows)")
        print("=" * 80)
        df2a = pd.read_sql_query(statements[0], conn)
        print(df2a.head(10).to_string(index=False))
        print(f"... ({len(df2a)} total rows)")
        assert len(df2a) == 40
        assert df2a["member_id"].tolist() == list(range(261, 301))
        print("[OK] Confirmed 40 rows (members 261..300).\n")

        # Task 2B: Second-highest fee (1 row = 3900, no LIMIT/OFFSET)
        print("=" * 80)
        print("TASK 2B: Second-Highest Plan Fee (Subquery with MAX, No LIMIT/OFFSET)")
        print("=" * 80)
        assert not re.search(r"\b(LIMIT|OFFSET)\b", statements[1], re.IGNORECASE)
        df2b = pd.read_sql_query(statements[1], conn)
        print(df2b.to_string(index=False))
        assert len(df2b) == 1 and int(df2b.iloc[0, 0]) == 3900
        print("[OK] Confirmed 1 row = 3900.\n")

        # Task 2C: Shared emails (5 rows)
        print("=" * 80)
        print("TASK 2C: Emails Shared by >1 Member (5 Rows)")
        print("=" * 80)
        df2c = pd.read_sql_query(statements[2], conn)
        print(df2c.to_string(index=False))
        assert len(df2c) == 5
        assert (df2c["member_count"] == 2).all()
        print("[OK] Confirmed 5 shared-email rows.\n")

        # Task 3: Top 3 members by visit count per plan (DENSE_RANK)
        print("=" * 80)
        print("TASK 3: Top 3 Members by Visit Count per Plan (DENSE_RANK)")
        print("=" * 80)
        df3 = pd.read_sql_query(statements[3], conn)
        print(df3.to_string(index=False))
        print(f"\nRow count: {len(df3)}")
        assert len(df3) == 13
        assert set(df3["plan_rank"]).issubset({1, 2, 3})
        print("[OK] Confirmed DENSE_RANK <= 3 per plan.\n")

        # Task 4: EXPLAIN before & after CREATE INDEX idx_visits_member_id
        print("=" * 80)
        print("TASK 4: Optimization Basics (EXPLAIN Before & After Index)")
        print("=" * 80)
        conn.execute(statements[4])  # ANALYZE visits
        explain_before = conn.execute(statements[5]).fetchall()
        eqp_before = conn.execute(
            "EXPLAIN QUERY PLAN SELECT visit_id, visit_date FROM visits WHERE member_id = 25;"
        ).fetchall()
        print("BEFORE index EXPLAIN QUERY PLAN:", eqp_before)
        print(f"BEFORE index EXPLAIN bytecode ops: {len(explain_before)}")

        conn.execute(statements[6])  # CREATE INDEX idx_visits_member_id
        conn.execute(statements[7])  # ANALYZE visits
        explain_after = conn.execute(statements[8]).fetchall()
        eqp_after = conn.execute(
            "EXPLAIN QUERY PLAN SELECT visit_id, visit_date FROM visits WHERE member_id = 25;"
        ).fetchall()
        print("AFTER index EXPLAIN QUERY PLAN:", eqp_after)
        print(f"AFTER index EXPLAIN bytecode ops: {len(explain_after)}")

        assert "SCAN" in eqp_before[0][3].upper()
        assert "SEARCH" in eqp_after[0][3].upper() and "idx_visits_member_id" in eqp_after[0][3]
        print("[OK] Confirmed full table SCAN replaced by indexed SEARCH!\n")

        print("=" * 80)
        print("All Session 18 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
