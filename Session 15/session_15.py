"""
===============================================================================
SQL for Data Science: Session 15 Execution & Automated Verification Script
Executes 'sql_python_upi.ipynb' end-to-end (Restart & Run All), persists cell
outputs back to the notebook, and verifies all database and CSV outputs.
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

    nb_path = os.path.join(base_dir, "sql_python_upi.ipynb")
    db_path = os.path.join(base_dir, "upi_payments.db")

    namespace = run_notebook(nb_path)

    # Verify database constraints
    conn = sqlite3.connect(db_path)
    try:
        total = conn.execute("SELECT COUNT(*) FROM payments;").fetchone()[0]
        payers = conn.execute("SELECT COUNT(DISTINCT payer_id) FROM payments;").fetchone()[0]
        cats = {r[0] for r in conn.execute("SELECT DISTINCT merchant_category FROM payments;").fetchall()}
        statuses = {r[0] for r in conn.execute("SELECT DISTINCT status FROM payments;").fetchall()}
        bad_dates = conn.execute(
            "SELECT COUNT(*) FROM payments WHERE txn_date < '2026-02-01' OR txn_date > '2026-02-28';"
        ).fetchone()[0]
        bad_flags = conn.execute(
            "SELECT COUNT(*) FROM payments WHERE is_flagged != CASE WHEN amount_inr > 20000 THEN 1 ELSE 0 END;"
        ).fetchone()[0]
        bad_amt = conn.execute(
            "SELECT COUNT(*) FROM payments WHERE amount_inr < 10 OR amount_inr > 25000;"
        ).fetchone()[0]

        assert total == 2000, f"Expected 2000 rows, got {total}"
        assert payers <= 200 and payers > 190, f"Unexpected payer count: {payers}"
        assert cats == {"Groceries", "Fuel", "Recharge", "Food", "Bills"}, cats
        assert statuses == {"SUCCESS", "FAILED"}, statuses
        assert bad_dates == 0, "Dates must be in February 2026"
        assert bad_flags == 0, "is_flagged must be 1 iff amount_inr > 20000"
        assert bad_amt == 0, "amount_inr must be in [10, 25000]"
        assert namespace.get("amounts_agree") and namespace.get("counts_agree")

        # Verify CSV files exist and match expected schema
        for date_str in ["2026-02-05", "2026-02-14", "2026-02-28"]:
            csv_path = os.path.join(base_dir, f"upi_report_{date_str}.csv")
            assert os.path.exists(csv_path), f"Missing {csv_path}"
            rdf = pd.read_csv(csv_path)
            assert list(rdf.columns) == [
                "merchant_category",
                "transactions",
                "total_success_amount_inr",
                "flagged_count",
            ]
            assert len(rdf) == 5

        print("\n[OK] All Session 15 notebook cells, DB constraints, and CSV reports verified!")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
