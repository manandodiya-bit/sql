# Session 15: SQL + Python Integration (`upi_payments.db`)

This directory contains the executed Jupyter Notebook, automated verification suite, SQLite database, and daily CSV exports for **Session 15: SQL + Python Integration**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Database Build & Batch Insert (`executemany`) | Built `upi_payments.db` (`payments` table) and inserted **2,000** fictional February 2026 UPI rows (`random.seed(42)`) using `executemany` with `?` placeholders and `commit()` (**398** flagged rows with `amount_inr > 20000`). |
| **Task 2** | Parameterised Queries (`get_payments`) | Implemented `get_payments(category, min_amount)` using `cursor.execute(sql, params)` (no f-strings or concatenation), returning **297** rows for `('Fuel', 5000)`, **227** for `('Groceries', 10000)`, and **80** for `('Bills', 20000)`. |
| **Task 3** | Pandas `groupby` vs SQL `GROUP BY` | Loaded `SUCCESS` payments via `pd.read_sql_query`, aggregated in both pandas and SQL (`summary_sql`), and confirmed exact agreement with `np.allclose` (`True`). |
| **Task 4** | Parameterised Daily CSV Reports | Implemented `daily_report(date_str)` exporting `upi_report_<date>.csv` for `2026-02-05`, `2026-02-14`, and `2026-02-28`, closed the connection, and executed all cells sequentially. |

---

## Verified Outputs

### Task 2: `get_payments(category, min_amount)` Row Counts
- `get_payments('Fuel', 5000)` -> **297 rows**
- `get_payments('Groceries', 10000)` -> **227 rows**
- `get_payments('Bills', 20000)` -> **80 rows**

### Task 3: `SUCCESS` Summary Comparison (`np.allclose = True`)
| merchant_category | total_amount | txn_count |
|---|---:|---:|
| Bills | 4337246.23 | 354 |
| Food | 4647739.35 | 363 |
| Fuel | 3887097.82 | 301 |
| Groceries | 4098405.01 | 342 |
| Recharge | 4500988.13 | 357 |

### Task 4: Daily CSV Reports
- [`upi_report_2026-02-05.csv`](./upi_report_2026-02-05.csv)
- [`upi_report_2026-02-14.csv`](./upi_report_2026-02-14.csv)
- [`upi_report_2026-02-28.csv`](./upi_report_2026-02-28.csv)

---

## File Directory

```
Session 15/
├── README.md                    # Session documentation & verified outputs
├── sql_python_upi.ipynb         # Executed Jupyter Notebook (Tasks 1–4)
├── session_15.py                # Automated notebook runner & verification suite
├── upi_payments.db              # Generated SQLite database (2,000 rows)
├── upi_report_2026-02-05.csv    # Daily report for 2026-02-05
├── upi_report_2026-02-14.csv    # Daily report for 2026-02-14
└── upi_report_2026-02-28.csv    # Daily report for 2026-02-28
```

---

## How to Run Locally

```bash
python "Session 15/session_15.py"
```
