# Session 17: SQL Project – HR Analysis (`nbfc_hr`)

This directory contains the Python seed generator, SQL scripts, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 17: SQL Project – HR Analysis**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | NBFC Seed Generation (`make_hr_seed.py` -> `hr_seed.sql`) | Generated fictional NBFC HR dataset (`random.seed(42)`) with `departments` (5 rows), `employees` (120 rows: `Emp_001`–`Emp_120`, 24 per department, salaries rounded to 500 across 4 designation bands), and `performance_reviews` (240 rows: 2024 & 2025 ratings 1–5), loaded into `database/nbfc_hr.db`. |
| **Task 2** | Department Compensation Report | Joined `employees` and `departments` returning `dept_name`, `headcount` (24), whole-rupee `avg_salary_inr`, `min_salary_inr`, `max_salary_inr`, and `total_salary_bill_inr` sorted descending (**5 rows**). |
| **Task 3** | Top 3 Paid Employees per Department (`DENSE_RANK`) | Ranked salaries within each department via `DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY monthly_salary_inr DESC)` in a CTE and kept `salary_rank <= 3` (**15 rows**). |
| **Task 4** | Compensation-Performance Alignment Insight | Used `AVG(monthly_salary_inr) OVER (PARTITION BY dept_id)` in a CTE to flag **8** employees paid `> 1.3x` their department average with a 2025 rating `<= 2`. |

---

## Verified Query Outputs

### Task 2: Department Compensation Report
| dept_name | headcount | avg_salary_inr | min_salary_inr | max_salary_inr | total_salary_bill_inr |
|---|---:|---:|---:|---:|---:|
| Risk & Compliance | 24 | 65729 | 21000 | 150000 | 1577500 |
| Collections & Recovery | 24 | 62250 | 20500 | 150000 | 1494000 |
| Credit Underwriting | 24 | 62125 | 20000 | 148000 | 1491000 |
| Digital Lending & Tech | 24 | 52542 | 20500 | 144000 | 1261000 |
| Branch Operations | 24 | 47375 | 20000 | 133500 | 1137000 |

### Task 4: Employees Paid >1.3× Dept Avg with 2025 Rating ≤ 2 (8 Rows)
| emp_name | dept_name | salary | dept_avg | rating |
|---|---|---:|---:|---:|
| Emp_019 | Branch Operations | 119500 | 47375.00 | 2 |
| Emp_041 | Branch Operations | 66000 | 47375.00 | 2 |
| Emp_095 | Collections & Recovery | 102500 | 62250.00 | 1 |
| Emp_104 | Credit Underwriting | 130000 | 62125.00 | 2 |
| Emp_113 | Credit Underwriting | 116500 | 62125.00 | 2 |
| Emp_047 | Credit Underwriting | 95000 | 62125.00 | 2 |
| Emp_078 | Digital Lending & Tech | 141500 | 52541.67 | 2 |
| Emp_110 | Risk & Compliance | 94000 | 65729.17 | 2 |

---

## File Directory

```
Session 17/
├── README.md                 # Comprehensive session documentation & outputs
├── make_hr_seed.py           # Seed generator (random.seed(42)) & SQLite loader
├── hr_seed.sql               # Generated DDL + 365 INSERT rows (nbfc_hr)
├── hr_insights.sql           # Tasks 2–4 HR analysis queries
├── session_17.py             # Automated Python verification suite
├── session_17.ipynb          # Interactive Jupyter Notebook
└── database/
    └── nbfc_hr.db            # Populated SQLite database
```

---

## How to Run Locally

```bash
python "Session 17/session_17.py"
```
