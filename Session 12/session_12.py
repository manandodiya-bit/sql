"""
===============================================================================
SQL for Data Science: Session 12 Execution & Automated Verification Script
Tasks 1 to 4: CTEs (WITH Clause, Multiple CTEs, Recursive CTE, CTE Report)
===============================================================================
"""

import os
import re
import sqlite3
import pandas as pd


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    cleaned = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def seed_fresh_db(db_path, seed_sql_path):
    """Creates a fresh SQLite database seeded from Session 11's society_seed.sql."""
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    if os.path.exists(db_path):
        os.remove(db_path)

    with open(seed_sql_path, "r", encoding="utf-8") as f:
        seed_sql = f.read()

    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.executescript(seed_sql)
    conn.commit()
    return conn


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(base_dir)
    seed_sql_path = os.path.join(repo_root, "Session 11", "society_seed.sql")
    cte_sql_path = os.path.join(base_dir, "society_cte.sql")
    report_sql_path = os.path.join(base_dir, "society_cte_report.sql")
    db_path = os.path.join(base_dir, "database", "society_db.db")

    conn = seed_fresh_db(db_path, seed_sql_path)
    try:
        with open(cte_sql_path, "r", encoding="utf-8") as f:
            cte_sql = f.read()
        with open(report_sql_path, "r", encoding="utf-8") as f:
            report_sql = f.read()

        # Verify whole-file execution succeeds
        conn.executescript(cte_sql)
        conn.executescript(report_sql)

        cte_statements = split_sql_statements(cte_sql)
        assert len(cte_statements) == 3, f"Expected 3 queries in society_cte.sql, got {len(cte_statements)}"

        # Task 1: Single CTE flat_totals (25 flats matching Session 11 Task 3)
        print("=" * 80)
        print("TASK 1: Single CTE (flat_totals) - Flats Above Average Total Bill")
        print("=" * 80)
        df1 = pd.read_sql_query(cte_statements[0], conn)
        print(df1.to_string(index=False))
        print(f"\nFlat count: {len(df1)}")
        assert len(df1) == 25, f"Expected 25 flats matching Session 11, got {len(df1)}"
        print("[OK] Confirmed 25 flats (matches Session 11 nested query).\n")

        # Task 2: Two CTEs tower_totals + grand_total (4 rows summing to ~100%)
        print("=" * 80)
        print("TASK 2: Multiple CTEs (tower_totals & grand_total) - Tower Share %")
        print("=" * 80)
        df2 = pd.read_sql_query(cte_statements[1], conn)
        print(df2.to_string(index=False))
        pct_sum = df2["share_pct"].sum()
        print(f"\nRow count: {len(df2)}, sum of share_pct: {pct_sum:.1f}%")
        assert len(df2) == 4, f"Expected 4 towers, got {len(df2)}"
        assert list(df2.columns) == ["tower", "tower_units", "share_pct"]
        assert 99.5 <= pct_sum <= 100.5, f"Expected share_pct sum ~100, got {pct_sum}"
        print("[OK] Confirmed 4 rows with share_pct summing to ~100%.\n")

        # Task 3: Recursive CTE months 1..12 (12 rows)
        print("=" * 80)
        print("TASK 3: Recursive CTE (WITH RECURSIVE months 1..12) Monthly Totals")
        print("=" * 80)
        assert "WITH RECURSIVE" in cte_statements[2].upper()
        df3 = pd.read_sql_query(cte_statements[2], conn)
        print(df3.to_string(index=False))
        print(f"\nRow count: {len(df3)}, yearly units={df3['total_units'].sum()}, yearly bill={df3['total_bill'].sum():.2f}")
        assert len(df3) == 12, f"Expected 12 rows, got {len(df3)}"
        assert df3["month_num"].tolist() == list(range(1, 13))
        assert df3["total_units"].sum() == 175635
        print("[OK] Confirmed 12 monthly rows.\n")

        # Task 4: society_cte_report.sql (one query, no window functions, top 5 flats)
        print("=" * 80)
        print("TASK 4: society_cte_report.sql (Top 5 Flats by Own Tower Share %)")
        print("=" * 80)
        report_statements = split_sql_statements(report_sql)
        assert len(report_statements) == 1, f"Expected 1 query in society_cte_report.sql, got {len(report_statements)}"
        assert not re.search(r"\bOVER\s*\(", report_sql, re.IGNORECASE), "Window functions are forbidden"
        assert "-- " in report_sql and "flat_totals" in report_sql and "tower_totals" in report_sql
        df4 = pd.read_sql_query(report_statements[0], conn)
        print(df4.to_string(index=False))
        assert len(df4) == 5, f"Expected 5 rows, got {len(df4)}"
        assert list(df4.columns) == ["flat_id", "tower", "total_units", "flat_share_pct"]
        print("\n[OK] Confirmed top 5 flats without window functions.\n")

        print("=" * 80)
        print("All Session 12 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
