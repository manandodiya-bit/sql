"""
===============================================================================
SQL for Data Science: Session 9 Execution & Automated Verification Script
Tasks 1 to 4: JOINS - Part 1 (INNER JOIN, LEFT JOIN, RIGHT JOIN)
===============================================================================
"""

import os
import sqlite3
import pandas as pd

import make_fest_seed


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "database", "fest_db.db")
    joins_sql_path = os.path.join(base_dir, "fest_joins_part1.sql")

    # Task 1: Generate fest_seed.sql and load into database/fest_db.db
    print("=" * 80)
    print("TASK 1: Generate fest_seed.sql & Load into fest_db")
    print("=" * 80)
    make_fest_seed.main()

    conn = sqlite3.connect(db_path)
    try:
        # Verify Task 1 seed constraints
        s_count = conn.execute("SELECT COUNT(*) FROM students;").fetchone()[0]
        e_count = conn.execute("SELECT COUNT(*) FROM events;").fetchone()[0]
        r_count = conn.execute("SELECT COUNT(*) FROM registrations;").fetchone()[0]
        ref_count = conn.execute("SELECT COUNT(*) FROM students WHERE referred_by IS NOT NULL;").fetchone()[0]
        bad_ref = conn.execute("SELECT COUNT(*) FROM students WHERE referred_by >= student_id;").fetchone()[0]
        bad_sid = conn.execute("SELECT COUNT(*) FROM registrations WHERE student_id NOT BETWEEN 1 AND 50;").fetchone()[0]
        bad_eid = conn.execute("SELECT COUNT(*) FROM registrations WHERE event_id NOT BETWEEN 1 AND 6;").fetchone()[0]
        dup_pairs = conn.execute(
            "SELECT COUNT(*) FROM (SELECT student_id, event_id FROM registrations GROUP BY student_id, event_id HAVING COUNT(*) > 1);"
        ).fetchone()[0]

        assert s_count == 60, f"Expected 60 students, got {s_count}"
        assert e_count == 8, f"Expected 8 events, got {e_count}"
        assert r_count == 200, f"Expected 200 registrations, got {r_count}"
        assert 20 <= ref_count <= 30, f"Expected ~25 referred students, got {ref_count}"
        assert bad_ref == 0, "referred_by must be < student_id"
        assert bad_sid == 0 and bad_eid == 0, "registrations must use only students 1..50 and events 1..6"
        assert dup_pairs == 0, "Duplicate (student_id, event_id) found"
        print("[OK] All Task 1 seed constraints verified.\n")

        # Parse and run fest_joins_part1.sql top-to-bottom
        with open(joins_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        # Verify top-to-bottom execution succeeds as a script
        conn.executescript(raw_sql)

        # Split individual SELECT statements for row-level verification & display
        statements = [
            stmt.strip()
            for stmt in raw_sql.split(";")
            if stmt.strip() and not all(
                line.strip().startswith("--") or not line.strip()
                for line in stmt.strip().splitlines()
            )
        ]
        assert len(statements) == 3, f"Expected 3 queries in fest_joins_part1.sql, got {len(statements)}"

        # Task 2: INNER JOIN (200 rows)
        print("=" * 80)
        print("TASK 2: INNER JOIN (registrations + students + events)")
        print("=" * 80)
        df2 = pd.read_sql_query(statements[0], conn)
        print(df2.head(10).to_string(index=False))
        print(f"... ({len(df2)} total rows)")
        assert len(df2) == 200, f"Expected 200 rows, got {len(df2)}"
        assert list(df2.columns) == ["reg_id", "student_name", "event_name", "fee_inr", "reg_date"]
        print("[OK] Confirmed exactly 200 rows.\n")

        # Task 3: LEFT JOIN (10 rows: students 51 to 60, no subquery)
        print("=" * 80)
        print("TASK 3: LEFT JOIN (Unregistered Students 51 to 60)")
        print("=" * 80)
        assert "SELECT" in statements[1].upper() and statements[1].upper().count("SELECT") == 1, "Subquery not allowed in Task 3"
        df3 = pd.read_sql_query(statements[1], conn)
        print(df3.to_string(index=False))
        print(f"\nRow count: {len(df3)}")
        assert len(df3) == 10, f"Expected 10 rows, got {len(df3)}"
        assert df3["student_id"].tolist() == list(range(51, 61)), "Expected students 51..60"
        print("[OK] Confirmed exactly 10 rows (students 51 to 60).\n")

        # Task 4: RIGHT JOIN (2 rows: events 7 and 8)
        print("=" * 80)
        print("TASK 4: RIGHT JOIN (Events Nobody Registered For)")
        print("=" * 80)
        assert "RIGHT JOIN" in statements[2].upper(), "Task 4 must use RIGHT JOIN"
        df4 = pd.read_sql_query(statements[2], conn)
        print(df4.to_string(index=False))
        print(f"\nRow count: {len(df4)}")
        assert len(df4) == 2, f"Expected 2 rows, got {len(df4)}"
        assert df4["event_id"].tolist() == [7, 8], "Expected events 7 and 8"
        print("[OK] Confirmed exactly 2 rows (events 7 and 8).\n")

        print("=" * 80)
        print("All Session 9 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
