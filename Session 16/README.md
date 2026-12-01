# Session 16: SQL Project – Sales Analysis (`recharge.db`)

This directory contains the executed Jupyter Notebook, automated verification suite, synthetic CSV datasets, populated SQLite database, and dashboard-ready analytics CSV pack for **Session 16: SQL Project – Sales Analysis**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Synthetic Data Generation (`np.random.seed(42)`) | Generated `plans.csv` (6 plans: `99`, `199`, `299`, `479`, `719`, `2999` INR), `customers.csv` (150 customers `C001`–`C150`), and `sales.csv` (1,500 recharges across `2026-01-01`–`2026-06-30` on `App`, `Retail`, `Wallet`). |
| **Task 2** | Database Build & Batch Insert (`recharge.db`) | Created `plans`, `customers`, and `sales` tables with primary and foreign keys in `recharge.db`, inserted all rows via `executemany`, and verified `SELECT COUNT(*)` = `6`, `150`, `1500`. |
| **Task 3** | Monthly Channel Revenue | Aggregated `strftime('%Y-%m', sale_date)` and `channel` for `recharges` and `revenue_inr`, exporting **18 rows** to `monthly_channel_revenue.csv`. |
| **Task 4** | Dashboard-Ready Pack | Exported `top_customers.csv` (top 10 by spend with city), `plan_report.csv` (6 plans with `share_pct`), and `kpi_summary.csv` (1 row: `640,580` INR total revenue, `1,500` recharges, `150` active customers, `427.05` INR average). |

---

## Verified Summary Outputs

### `kpi_summary.csv`
| total_revenue_inr | total_recharges | active_customers | avg_recharge_inr |
|---:|---:|---:|---:|
| 640580 | 1500 | 150 | 427.05 |

### `plan_report.csv`
| plan_id | plan_name | price_inr | recharges | revenue_inr | share_pct |
|---:|---|---:|---:|---:|---:|
| 6 | Annual Max 2999 | 2999 | 70 | 209930 | 32.77 |
| 3 | Smart 1.5GB 299 | 299 | 399 | 119301 | 18.62 |
| 4 | Value 56D 479 | 479 | 233 | 111607 | 17.42 |
| 5 | Binge 84D 719 | 719 | 137 | 98503 | 15.38 |
| 2 | Daily Talk 199 | 199 | 358 | 71242 | 11.12 |
| 1 | Mini Saver 99 | 99 | 303 | 29997 | 4.68 |

### `top_customers.csv` (Top 10)
| customer_id | city | recharges | total_spend_inr |
|---|---|---:|---:|
| C057 | Vadodara | 14 | 9446 |
| C032 | Rajkot | 13 | 9287 |
| C104 | Rajkot | 14 | 9186 |
| C089 | Ahmedabad | 12 | 9168 |
| C040 | Mumbai | 14 | 9146 |
| C048 | Rajkot | 14 | 8986 |
| C043 | Surat | 11 | 8789 |
| C141 | Ahmedabad | 14 | 8766 |
| C071 | Vadodara | 12 | 8508 |
| C059 | Mumbai | 18 | 8462 |

---

## File Directory

```
Session 16/
├── README.md                      # Comprehensive project documentation & outputs
├── recharge_project.ipynb         # Executed Jupyter Notebook (Tasks 1–4)
├── session_16.py                  # Automated notebook runner & verification suite
├── recharge.db                    # Populated SQLite database (6, 150, 1500 rows)
├── plans.csv                      # Source plans seed (6 rows)
├── customers.csv                  # Source customers seed (150 rows)
├── sales.csv                      # Source sales seed (1,500 rows)
├── monthly_channel_revenue.csv    # Monthly x channel breakdown (18 rows)
├── top_customers.csv              # Top 10 customers by total spend
├── plan_report.csv                # Plan performance & revenue share (6 rows)
└── kpi_summary.csv                # Overall KPI summary (1 row)
```

---

## How to Run Locally

```bash
python "Session 16/session_16.py"
```
