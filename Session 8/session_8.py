"""
===============================================================================
SQL for Data Science: Session 8 Execution & Automated Verification Script
Tasks 1 to 4: GROUP BY + HAVING (tiffin_orders & february_area_report)
===============================================================================
"""

import os
import sqlite3
import pandas as pd


def get_paths():
    """Returns absolute paths for Session 8 SQL script and SQLite database."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_dir = os.path.join(base_dir, "database")
    os.makedirs(db_dir, exist_ok=True)
    return (
        os.path.join(base_dir, "tiffin_groups.sql"),
        os.path.join(db_dir, "tiffin_orders.db"),
    )


def execute_tiffin_script(conn, sql_path):
    """Executes tiffin_groups.sql top to bottom."""
    print("=" * 80)
    print("SETUP: Executing tiffin_groups.sql Top-to-Bottom")
    print("=" * 80)
    with open(sql_path, "r", encoding="utf-8") as f:
        sql_script = f.read()
    conn.executescript(sql_script)
    total_rows = conn.execute("SELECT COUNT(*) FROM tiffin_orders;").fetchone()[0]
    print(f"[OK] Loaded 'tiffin_orders' with {total_rows} orders and created 'february_area_report' view.\n")


def verify_task_1(conn):
    """Task 1: One row per area with orders, revenue_inr, avg_rating (exactly 8 rows)."""
    print("=" * 80)
    print("TASK 1: Per-Area Orders, Revenue (INR), and Average Rating")
    print("=" * 80)
    query = """
    SELECT
        area,
        COUNT(*) AS orders,
        SUM(quantity * price_inr) AS revenue_inr,
        ROUND(AVG(rating), 2) AS avg_rating
    FROM tiffin_orders
    GROUP BY area
    ORDER BY revenue_inr DESC;
    """
    df = pd.read_sql_query(query, conn)
    print(df.to_string(index=False))
    print(f"\nRow count: {len(df)} (expected: 8)")
    assert len(df) == 8, f"Expected 8 rows, got {len(df)}"
    print()


def verify_task_2(conn):
    """Task 2: Group by area and meal_type (row count <= 32)."""
    print("=" * 80)
    print("TASK 2: Orders & Avg Delivery Minutes by Area and Meal Type")
    print("=" * 80)
    query = """
    SELECT
        area,
        meal_type,
        COUNT(*) AS orders,
        SUM(quantity) AS total_quantity,
        ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
    FROM tiffin_orders
    GROUP BY area, meal_type
    ORDER BY area ASC, meal_type ASC;
    """
    df = pd.read_sql_query(query, conn)
    print(df.to_string(index=False))
    print(f"\nRow count: {len(df)} (expected: <= 32)")
    assert len(df) <= 32, f"Expected <= 32 rows, got {len(df)}"
    print()


def verify_task_3(conn):
    """Task 3: HAVING orders >= 30 AND avg_delivery_minutes > 40 (2 to 5 areas)."""
    print("=" * 80)
    print("TASK 3: HAVING Query (orders >= 30 AND AVG(delivery_minutes) > 40)")
    print("=" * 80)
    query = """
    SELECT
        area,
        COUNT(*) AS orders,
        ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
    FROM tiffin_orders
    GROUP BY area
    HAVING COUNT(*) >= 30
       AND AVG(delivery_minutes) > 40
    ORDER BY avg_delivery_minutes DESC, orders DESC;
    """
    df = pd.read_sql_query(query, conn)
    print(df.to_string(index=False))
    print(f"\nMatching areas ({len(df)}): {', '.join(df['area'].tolist())}")
    assert 2 <= len(df) <= 5, f"Expected 2 to 5 areas, got {len(df)}"
    print()


def verify_task_4(conn):
    """Task 4: february_area_report (Feb 2026 WHERE + HAVING revenue_inr > 5000, 2 to 6 areas)."""
    print("=" * 80)
    print("TASK 4: Report 'february_area_report' (February 2026, Revenue > 5000 INR)")
    print("=" * 80)
    query = """
    SELECT
        area,
        orders,
        revenue_inr
    FROM february_area_report
    ORDER BY revenue_inr DESC;
    """
    df = pd.read_sql_query(query, conn)
    print(df.to_string(index=False))
    print(f"\nRow count: {len(df)} (expected: 2 to 6)")
    assert 2 <= len(df) <= 6, f"Expected 2 to 6 areas, got {len(df)}"
    print()


def main():
    sql_path, db_path = get_paths()
    print(f"SQL Script : {sql_path}")
    print(f"Database   : {db_path}\n")

    conn = sqlite3.connect(db_path)
    try:
        execute_tiffin_script(conn, sql_path)
        verify_task_1(conn)
        verify_task_2(conn)
        verify_task_3(conn)
        verify_task_4(conn)
        print("=" * 80)
        print("All Session 8 tasks executed and verified successfully!")
        print("=" * 80)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
