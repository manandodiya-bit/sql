"""
===============================================================================
SQL for Data Science: Session 14 Execution & Automated Verification Script
Tasks 1 to 4: Window Functions - Part 2 (LAG, LEAD, Running Total, Moving Avg)
===============================================================================
"""

import os
import sqlite3
import pandas as pd


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    cleaned = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def seed_fresh_db(db_path, seed_sql_path):
    """Creates a fresh SQLite database seeded from Session 13's auto_seed.sql."""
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
    seed_sql_path = os.path.join(repo_root, "Session 13", "auto_seed.sql")
    windows_sql_path = os.path.join(base_dir, "auto_windows_part2.sql")
    db_path = os.path.join(base_dir, "database", "auto_db.db")

    conn = seed_fresh_db(db_path, seed_sql_path)
    try:
        with open(windows_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        # Run whole file top-to-bottom
        conn.executescript(raw_sql)

        statements = split_sql_statements(raw_sql)
        assert len(statements) == 4, f"Expected 4 queries in auto_windows_part2.sql, got {len(statements)}"

        # Task 1: LAG() first 15 days
        print("=" * 80)
        print("TASK 1: LAG() - First 15 Days & Day-over-Day Change")
        print("=" * 80)
        df1 = pd.read_sql_query(statements[0], conn)
        print(df1.to_string(index=False))
        assert len(df1) == 15
        assert pd.isna(df1.loc[0, "prev_day_fare"]) and pd.isna(df1.loc[0, "change_inr"])
        print("\n[OK] Confirmed 15 rows with NULL prev_day_fare and change_inr on day 1.\n")

        # Task 2: LEAD() days where next_day_fare < 85% of total_fare_inr
        print("=" * 80)
        print("TASK 2: LEAD() - Days Where Next Day < 85% of Today's Fare")
        print("=" * 80)
        df2 = pd.read_sql_query(statements[1], conn)
        print(df2.to_string(index=False))
        print(f"\nCount of days where next_day_fare < 0.85 * total_fare_inr: {len(df2)}")
        assert len(df2) == 18, f"Expected 18 days, got {len(df2)}"
        assert (df2["next_day_fare"] < 0.85 * df2["total_fare_inr"]).all()
        print("[OK] Confirmed LEAD() drop days.\n")

        # Task 3: Running total over all 90 days
        print("=" * 80)
        print("TASK 3: Running Total Over All 90 Days")
        print("=" * 80)
        df3 = pd.read_sql_query(statements[2], conn)
        print(df3.head(5).to_string(index=False))
        print("...")
        print(df3.tail(5).to_string(index=False))
        last_cum = int(df3.iloc[-1]["cumulative_fare_inr"])
        total_trips_fare = conn.execute("SELECT SUM(fare_inr) FROM trips;").fetchone()[0]
        print(f"\nLast cumulative_fare_inr:          {last_cum}")
        print(f"SELECT SUM(fare_inr) FROM trips:   {total_trips_fare}")
        assert len(df3) == 90
        assert last_cum == total_trips_fare == 193530
        print("[OK] Confirmed 90 rows and exact cumulative match.\n")

        # Task 4: Combined daily report with 7-day moving average (90 rows)
        print("=" * 80)
        print("TASK 4: Combined Daily Report (LAG, LEAD, Running Total, 7-Day MA)")
        print("=" * 80)
        df4 = pd.read_sql_query(statements[3], conn)
        print(df4.head(10).to_string(index=False))
        print("...")
        print(df4.tail(5).to_string(index=False))
        assert len(df4) == 90
        assert list(df4.columns) == [
            "trip_date",
            "total_fare_inr",
            "prev_day_fare",
            "next_day_fare",
            "cumulative_fare_inr",
            "ma7_fare_inr",
        ]
        assert pd.isna(df4.iloc[0]["prev_day_fare"]) and pd.isna(df4.iloc[-1]["next_day_fare"])
        assert int(df4.iloc[-1]["cumulative_fare_inr"]) == total_trips_fare
        print("\n[OK] Confirmed 90 rows for final daily window report.\n")

        print("=" * 80)
        print("All Session 14 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
