"""
===============================================================================
SQL for Data Science: Session 13 Execution & Automated Verification Script
Tasks 1 to 4: Window Functions - Part 1 (OVER(), ROW_NUMBER, RANK, DENSE_RANK)
===============================================================================
"""

import os
import sqlite3
import pandas as pd

import make_auto_seed


def split_sql_statements(raw_sql):
    """Splits a SQL script into individual non-empty SQL statements."""
    cleaned = "\n".join(
        line for line in raw_sql.splitlines() if not line.strip().startswith("--")
    )
    return [stmt.strip() for stmt in cleaned.split(";") if stmt.strip()]


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "database", "auto_db.db")
    windows_sql_path = os.path.join(base_dir, "auto_windows_part1.sql")

    # Task 1: Generate auto_seed.sql and load into database/auto_db.db
    print("=" * 80)
    print("TASK 1: Generate auto_seed.sql & Load into auto_db")
    print("=" * 80)
    make_auto_seed.main()

    conn = sqlite3.connect(db_path)
    try:
        # Verify Task 1 seed constraints
        d_count = conn.execute("SELECT COUNT(*) FROM drivers;").fetchone()[0]
        t_count = conn.execute("SELECT COUNT(*) FROM trips;").fetchone()[0]
        city_counts = dict(
            conn.execute("SELECT city, COUNT(*) FROM drivers GROUP BY city;").fetchall()
        )
        bad_dist = conn.execute(
            "SELECT COUNT(*) FROM trips WHERE distance_km < 1 OR distance_km > 25;"
        ).fetchone()[0]
        bad_fare = conn.execute(
            "SELECT COUNT(*) FROM trips WHERE fare_inr != 30 + 14 * distance_km;"
        ).fetchone()[0]
        min_date, max_date, distinct_dates = conn.execute(
            "SELECT MIN(trip_date), MAX(trip_date), COUNT(DISTINCT trip_date) FROM trips;"
        ).fetchone()

        assert d_count == 30, f"Expected 30 drivers, got {d_count}"
        assert t_count == 900, f"Expected 900 trips, got {t_count}"
        assert city_counts == {"Ahmedabad": 8, "Surat": 8, "Vadodara": 7, "Rajkot": 7}, city_counts
        assert bad_dist == 0, "distance_km must be in 1..25"
        assert bad_fare == 0, "fare_inr must equal 30 + 14 * distance_km"
        assert min_date == "2026-01-01" and max_date == "2026-03-31" and distinct_dates == 90
        print(f"City distribution: {city_counts}")
        print(f"Trip date range: {min_date} to {max_date} ({distinct_dates} distinct days)")
        print("[OK] All Task 1 seed constraints verified.\n")

        with open(windows_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        conn.executescript(raw_sql)

        statements = split_sql_statements(raw_sql)
        assert len(statements) == 3, f"Expected 3 queries in auto_windows_part1.sql, got {len(statements)}"

        # Task 2: Top 20 most expensive trips with AVG(fare_inr) OVER ()
        print("=" * 80)
        print("TASK 2: Top 20 Most Expensive Trips vs Overall Average")
        print("=" * 80)
        df2 = pd.read_sql_query(statements[0], conn)
        print(df2.to_string(index=False))
        overall_avg = round(conn.execute("SELECT AVG(fare_inr) FROM trips;").fetchone()[0], 2)
        assert len(df2) == 20
        assert list(df2.columns) == ["trip_id", "distance_km", "fare_inr", "avg_fare_all", "diff_from_avg"]
        assert (df2["avg_fare_all"] == overall_avg).all()
        print(f"\n[OK] Confirmed 20 rows; overall avg_fare_all = {overall_avg:.2f}.\n")

        # Task 3: ROW_NUMBER, RANK, DENSE_RANK side by side (15 longest trips)
        print("=" * 80)
        print("TASK 3: 15 Longest Trips (ROW_NUMBER vs RANK vs DENSE_RANK)")
        print("=" * 80)
        df3 = pd.read_sql_query(statements[1], conn)
        print(df3.to_string(index=False))
        assert len(df3) == 15
        assert list(df3.columns) == ["trip_id", "distance_km", "row_num", "rnk", "dense_rnk"]
        assert df3["row_num"].tolist() == list(range(1, 16))
        print("\n[OK] Confirmed 15 rows with row_num 1..15 and tied ranks.\n")

        # Task 4: Top 3 highest-earning drivers per city (12 rows)
        print("=" * 80)
        print("TASK 4: Top 3 Highest-Earning Drivers per City (12 Rows)")
        print("=" * 80)
        df4 = pd.read_sql_query(statements[2], conn)
        print(df4.to_string(index=False))
        assert len(df4) == 12, f"Expected 12 rows, got {len(df4)}"
        assert df4.groupby("city")["driver_id"].count().to_dict() == {
            "Ahmedabad": 3,
            "Rajkot": 3,
            "Surat": 3,
            "Vadodara": 3,
        }
        print("\n[OK] Confirmed 12 rows (4 cities x 3 top drivers).\n")

        print("=" * 80)
        print("All Session 13 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
