"""
===============================================================================
SQL for Data Science: Session 11 Execution & Automated Verification Script
Tasks 1 to 4: Subqueries (WHERE, Nested IN + HAVING, Correlated SELECT)
===============================================================================
"""

import os
import sqlite3
import pandas as pd

import make_society_seed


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


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "database", "society_db.db")
    subqueries_sql_path = os.path.join(base_dir, "society_subqueries.sql")

    # Task 1: Generate society_seed.sql and load into database/society_db.db
    print("=" * 80)
    print("TASK 1: Generate society_seed.sql & Load into society_db")
    print("=" * 80)
    make_society_seed.main()

    conn = sqlite3.connect(db_path)
    try:
        # Verify Task 1 seed constraints
        f_count = conn.execute("SELECT COUNT(*) FROM flats;").fetchone()[0]
        r_count = conn.execute("SELECT COUNT(*) FROM meter_readings;").fetchone()[0]
        towers = {r[0] for r in conn.execute("SELECT DISTINCT tower FROM flats;").fetchall()}
        bhks = {r[0] for r in conn.execute("SELECT DISTINCT bhk FROM flats;").fetchall()}
        months = conn.execute("SELECT COUNT(DISTINCT reading_month) FROM meter_readings;").fetchone()[0]
        bad_units = conn.execute(
            "SELECT COUNT(*) FROM meter_readings WHERE units_kwh < 40 OR units_kwh > 600;"
        ).fetchone()[0]
        bad_bills = conn.execute(
            "SELECT COUNT(*) FROM meter_readings WHERE ABS(bill_inr - units_kwh * 7.5) > 1e-6;"
        ).fetchone()[0]
        bhk_avgs = conn.execute(
            """
            SELECT f.bhk, AVG(m.units_kwh)
            FROM flats f
            INNER JOIN meter_readings m ON f.flat_id = m.flat_id
            GROUP BY f.bhk
            ORDER BY f.bhk ASC;
            """
        ).fetchall()

        assert f_count == 50, f"Expected 50 flats, got {f_count}"
        assert r_count == 600, f"Expected 600 readings, got {r_count}"
        assert towers == {"A", "B", "C", "D"}, f"Unexpected towers: {towers}"
        assert bhks == {1, 2, 3}, f"Unexpected bhks: {bhks}"
        assert months == 12, f"Expected 12 months in 2025, got {months}"
        assert bad_units == 0, "units_kwh must be within [40, 600]"
        assert bad_bills == 0, "bill_inr must equal units_kwh * 7.5"
        assert bhk_avgs[0][1] < bhk_avgs[1][1] < bhk_avgs[2][1], "Higher BHK must have higher avg units_kwh"
        print("Average units_kwh by BHK:", [(b, round(avg, 2)) for b, avg in bhk_avgs])
        print("[OK] All Task 1 seed constraints verified.\n")

        # Run whole society_subqueries.sql file
        with open(subqueries_sql_path, "r", encoding="utf-8") as f:
            raw_sql = f.read()

        conn.executescript(raw_sql)

        statements = split_sql_statements(raw_sql)
        assert len(statements) == 3, f"Expected 3 queries in society_subqueries.sql, got {len(statements)}"

        # Task 2: WHERE subquery
        print("=" * 80)
        print("TASK 2: WHERE Subquery (Readings Above Overall Average units_kwh)")
        print("=" * 80)
        avg_units = conn.execute("SELECT AVG(units_kwh) FROM meter_readings;").fetchone()[0]
        df2 = pd.read_sql_query(statements[0], conn)
        print(f"Overall AVG(units_kwh): {avg_units:.3f}")
        print(df2.head(10).to_string(index=False))
        print(f"... ({len(df2)} total rows)")
        assert len(df2) == 281, f"Expected 281 rows, got {len(df2)}"
        assert (df2["units_kwh"] > avg_units).all()
        print("[OK] Confirmed row count = 281.\n")

        # Task 3: Nested IN + HAVING + inner average subquery
        print("=" * 80)
        print("TASK 3: Nested Subquery (Flats Above Average Yearly Total Bill)")
        print("=" * 80)
        avg_yearly_bill = conn.execute(
            "SELECT SUM(bill_inr) / COUNT(DISTINCT flat_id) FROM meter_readings;"
        ).fetchone()[0]
        df3 = pd.read_sql_query(statements[1], conn)
        print(f"Average yearly bill per flat: {avg_yearly_bill:.2f}")
        print(df3.to_string(index=False))
        print(f"\nFlat count: {len(df3)}")
        assert len(df3) == 25, f"Expected 25 flats, got {len(df3)}"
        assert list(df3.columns) == ["flat_id", "tower", "bhk"]
        print("[OK] Confirmed flat count = 25.\n")

        # Task 4: Correlated subquery in SELECT list
        print("=" * 80)
        print("TASK 4: Correlated Subquery in SELECT (Yearly Total Units per Flat)")
        print("=" * 80)
        df4 = pd.read_sql_query(statements[2], conn)
        sum_from_flats = int(df4["total_units"].sum())
        sum_from_readings = conn.execute("SELECT SUM(units_kwh) FROM meter_readings;").fetchone()[0]
        print(df4.head(15).to_string(index=False))
        print(f"... ({len(df4)} total flats)")
        print(f"Sum of 50 total_units values:               {sum_from_flats}")
        print(f"SELECT SUM(units_kwh) FROM meter_readings:  {sum_from_readings}")
        assert len(df4) == 50, f"Expected 50 rows, got {len(df4)}"
        assert list(df4.columns) == ["flat_id", "tower", "total_units"]
        assert sum_from_flats == sum_from_readings == 175635
        print("[OK] Confirmed both totals match exactly (175635).\n")

        print("=" * 80)
        print("All Session 11 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
