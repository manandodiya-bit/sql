"""
===============================================================================
SQL for Data Science: Session 10 Execution & Automated Verification Script
Tasks 1 to 4: JOINS - Part 2 (SELF JOIN, Multi-Join, Duplicates, FULL JOIN)
===============================================================================
"""

import os
import re
import sqlite3
import pandas as pd


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    statements = []
    for chunk in raw_sql.split(";"):
        lines = [
            line for line in chunk.splitlines()
            if line.strip() and not line.strip().startswith("--")
        ]
        if lines:
            statements.append("\n".join(lines).strip())
    return statements


def seed_fresh_db(db_path, seed_sql_path):
    """Creates a fresh SQLite database seeded from Session 9's fest_seed.sql."""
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
    seed_sql_path = os.path.join(repo_root, "Session 9", "fest_seed.sql")
    joins_sql_path = os.path.join(base_dir, "fest_joins_part2.sql")
    db_path = os.path.join(base_dir, "database", "fest_db.db")

    with open(joins_sql_path, "r", encoding="utf-8") as f:
        raw_sql = f.read()

    # Verify SQL discipline: no SELECT *, and every JOIN uses ON
    sql_no_comments = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    assert not re.search(r"SELECT\s+\*", sql_no_comments, re.IGNORECASE), "SELECT * is not allowed"
    join_count = len(re.findall(r"\bJOIN\b", sql_no_comments, re.IGNORECASE))
    on_count = len(re.findall(r"\bON\b", sql_no_comments, re.IGNORECASE))
    assert join_count == on_count, f"Every JOIN must have an ON clause (JOIN={join_count}, ON={on_count})"

    # First verify whole-file top-to-bottom execution works cleanly
    conn_script = seed_fresh_db(db_path, seed_sql_path)
    try:
        conn_script.executescript(raw_sql)
        conn_script.commit()
    finally:
        conn_script.close()

    # Now re-seed and step through each statement sequentially to print & verify results
    conn = seed_fresh_db(db_path, seed_sql_path)
    try:
        statements = split_sql_statements(raw_sql)
        assert len(statements) == 10, f"Expected 10 SQL statements, got {len(statements)}"

        non_null_refs = conn.execute(
            "SELECT COUNT(*) FROM students WHERE referred_by IS NOT NULL;"
        ).fetchone()[0]

        # Task 1: SELF JOIN (statement 0)
        print("=" * 80)
        print("TASK 1: SELF JOIN (Referred Students & Their Referrers)")
        print("=" * 80)
        df1 = pd.read_sql_query(statements[0], conn)
        print(df1.to_string(index=False))
        print(f"\nRow count: {len(df1)} (non-NULL referred_by count: {non_null_refs})")
        assert len(df1) == non_null_refs == 25, f"Expected 25 rows, got {len(df1)}"
        assert list(df1.columns) == ["student", "referred_by_name"]
        print("[OK] Confirmed row count equals non-NULL referred_by count (25).\n")

        # Task 2: Multiple Join with LEFT JOIN referrer (statement 1)
        print("=" * 80)
        print("TASK 2: MULTIPLE JOIN (Registrations + Student + Event + Optional Referrer)")
        print("=" * 80)
        df2 = pd.read_sql_query(statements[1], conn)
        print(df2.head(15).to_string(index=False))
        print(f"... ({len(df2)} total rows)")
        assert len(df2) == 200, f"Expected 200 rows, got {len(df2)}"
        assert list(df2.columns) == [
            "reg_id", "student_name", "event_name", "fee_inr", "referred_by_name"
        ]
        assert df2["referred_by_name"].isna().sum() > 0, "Expected NULL referrers to appear"
        print("[OK] Confirmed exactly 200 rows with unreferred students retained.\n")

        # Task 3: Rebuild registrations without UNIQUE(student_id, event_id), insert 201..205, detect duplicates
        # Statements 2..6 rebuild registrations; statement 7 inserts reg_id 201..205; statement 8 queries duplicates
        print("=" * 80)
        print("TASK 3: INSERT 5 DUPLICATE REGISTRATIONS (201-205) & DETECT WITH HAVING")
        print("=" * 80)
        for stmt in statements[2:8]:
            conn.execute(stmt)
        conn.commit()

        total_regs = conn.execute("SELECT COUNT(*) FROM registrations;").fetchone()[0]
        assert total_regs == 205, f"Expected 205 registrations after insert, got {total_regs}"

        df3 = pd.read_sql_query(statements[8], conn)
        print(df3.to_string(index=False))
        print(f"\nRow count: {len(df3)}")
        assert len(df3) == 5, f"Expected 5 duplicate pairs, got {len(df3)}"
        assert list(df3.columns) == ["student_name", "event_name", "times_registered"]
        assert (df3["times_registered"] == 2).all(), "Each duplicate pair must have count 2"
        print("[OK] Confirmed 5 duplicate pairs, each with count 2.\n")

        # Task 4: FULL JOIN via LEFT JOIN UNION RIGHT JOIN (statement 9)
        print("=" * 80)
        print("TASK 4: FULL JOIN EMULATION (LEFT JOIN UNION RIGHT JOIN)")
        print("=" * 80)
        assert "LEFT JOIN" in statements[9].upper()
        assert "RIGHT JOIN" in statements[9].upper()
        assert "UNION" in statements[9].upper()
        df4 = pd.read_sql_query(statements[9], conn)
        print("Sample rows with registrations (first 10):")
        print(df4[df4["reg_id"].notna()].head(10).to_string(index=False))
        print("\nUnregistered students included via LEFT JOIN (10 rows):")
        unregistered = df4[df4["reg_id"].isna()]
        print(unregistered.to_string(index=False))
        print(f"\nTotal rows: {len(df4)} (registrations={df4['reg_id'].notna().sum()}, unregistered={len(unregistered)})")
        assert len(df4) == 215, f"Expected 215 rows, got {len(df4)}"
        assert df4["reg_id"].notna().sum() == 205
        assert len(unregistered) == 10
        assert list(df4.columns) == ["student_id", "student_name", "reg_id", "event_id"]
        print("[OK] Confirmed exactly 215 rows (205 registrations + 10 unregistered students).\n")

        print("=" * 80)
        print("All Session 10 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
