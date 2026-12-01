"""
===============================================================================
SQL for Data Science: Session 16 Execution & Automated Verification Script
Executes 'recharge_project.ipynb' end-to-end (Restart & Run All), persists cell
outputs back to the notebook, and verifies recharge.db and all 7 CSV files.
===============================================================================
"""

import contextlib
import io
import json
import os
import sqlite3
import pandas as pd


def run_notebook(nb_path):
    """Executes all code cells of a notebook sequentially in a fresh namespace."""
    with open(nb_path, "r", encoding="utf-8") as f:
        nb = json.load(f)

    namespace = {}
    exec_count = 0
    for cell in nb["cells"]:
        if cell.get("cell_type") != "code":
            continue
        exec_count += 1
        code = "".join(cell["source"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(compile(code, f"<cell-{exec_count}>", "exec"), namespace)
        stdout_text = buf.getvalue()
        cell["execution_count"] = exec_count
        cell["outputs"] = (
            [
                {
                    "name": "stdout",
                    "output_type": "stream",
                    "text": stdout_text.splitlines(keepends=True),
                }
            ]
            if stdout_text
            else []
        )
        print(f"--- Cell {exec_count} Output ---")
        print(stdout_text, end="")

    with open(nb_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
        f.write("\n")

    return namespace


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)

    nb_path = os.path.join(base_dir, "recharge_project.ipynb")
    db_path = os.path.join(base_dir, "recharge.db")

    run_notebook(nb_path)

    # Verify recharge.db
    conn = sqlite3.connect(db_path)
    try:
        assert conn.execute("SELECT COUNT(*) FROM plans;").fetchone()[0] == 6
        assert conn.execute("SELECT COUNT(*) FROM customers;").fetchone()[0] == 150
        assert conn.execute("SELECT COUNT(*) FROM sales;").fetchone()[0] == 1500
        prices = sorted(r[0] for r in conn.execute("SELECT price_inr FROM plans;").fetchall())
        assert prices == [99, 199, 299, 479, 719, 2999]
        bad_dates = conn.execute(
            "SELECT COUNT(*) FROM sales WHERE sale_date < '2026-01-01' OR sale_date > '2026-06-30';"
        ).fetchone()[0]
        assert bad_dates == 0
        bad_amt = conn.execute(
            """
            SELECT COUNT(*)
            FROM sales s
            INNER JOIN plans p ON s.plan_id = p.plan_id
            WHERE s.amount_inr != p.price_inr;
            """
        ).fetchone()[0]
        assert bad_amt == 0
    finally:
        conn.close()

    # Verify all generated CSVs
    expected_csv_counts = {
        "plans.csv": 6,
        "customers.csv": 150,
        "sales.csv": 1500,
        "monthly_channel_revenue.csv": 18,
        "top_customers.csv": 10,
        "plan_report.csv": 6,
        "kpi_summary.csv": 1,
    }
    for fname, expected_len in expected_csv_counts.items():
        path = os.path.join(base_dir, fname)
        assert os.path.exists(path), f"Missing {fname}"
        df = pd.read_csv(path)
        assert len(df) == expected_len, f"{fname}: expected {expected_len}, got {len(df)}"

    print("\n[OK] All Session 16 notebook cells, recharge.db, and 7 CSV outputs verified!")


if __name__ == "__main__":
    main()
