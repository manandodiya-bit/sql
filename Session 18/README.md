# Session 18: Interview Questions + Final Revision (`gym_db`)

This directory contains the Python seed generator, SQL interview & optimization script, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 18: Interview Questions + Final Revision**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Gym Seed Generation (`make_gym_seed.py` -> `gym_seed.sql`) | Generated fictional gym dataset (`random.seed(42)`) with `plans` (4 rows: `800`, `2100`, `3900`, `7000` INR), `members` (300 rows, 5 pairs sharing an email, members `261`–`300` with 0 visits), and `visits` (20,000 rows batched at 1,000 rows per `INSERT`), loaded into `database/gym_db.db`. |
| **Task 2** | Classic Interview Queries | Answered: (1) members who never visited via `LEFT JOIN` (**40 rows**), (2) second-highest plan fee via `MAX()` subquery without `LIMIT`/`OFFSET` (**1 row = 3900**), and (3) shared emails via `GROUP BY ... HAVING COUNT(*) > 1` (**5 rows**). |
| **Task 3** | Window Function Interview Query (`DENSE_RANK`) | Ranked members by visit count within each plan via CTE + `DENSE_RANK() OVER (PARTITION BY plan_id ORDER BY visit_count DESC)` and filtered `plan_rank <= 3` (**13 rows**, saved as comment). |
| **Task 4** | Index Optimization (`EXPLAIN`) | Ran `ANALYZE visits;` and `EXPLAIN SELECT visit_id, visit_date FROM visits WHERE member_id = 25;` before and after `CREATE INDEX idx_visits_member_id ON visits (member_id);`, documenting both plans (`SCAN visits` -> `SEARCH visits USING INDEX idx_visits_member_id`) as comments. |

---

## Verified Query Outputs

### Task 2B: Second-Highest Plan Fee (`3900`)
| second_highest_fee |
|---:|
| 3900 |

### Task 2C: Shared Emails (`5` Rows)
| email | member_count |
|---|---:|
| shared_pair_01@fitgym.in | 2 |
| shared_pair_02@fitgym.in | 2 |
| shared_pair_03@fitgym.in | 2 |
| shared_pair_04@fitgym.in | 2 |
| shared_pair_05@fitgym.in | 2 |

### Task 3: Top 3 Members per Plan (`13` Rows)
| plan_id | plan_name | member_id | member_name | visit_count | plan_rank |
|---:|---|---:|---|---:|---:|
| 1 | Monthly Basic | 96 | Member_096 | 94 | 1 |
| 1 | Monthly Basic | 154 | Member_154 | 92 | 2 |
| 1 | Monthly Basic | 72 | Member_072 | 91 | 3 |
| 1 | Monthly Basic | 208 | Member_208 | 91 | 3 |
| 2 | Quarterly Fit | 206 | Member_206 | 102 | 1 |
| 2 | Quarterly Fit | 73 | Member_073 | 97 | 2 |
| 2 | Quarterly Fit | 196 | Member_196 | 95 | 3 |
| 3 | Half-Yearly Pro | 79 | Member_079 | 104 | 1 |
| 3 | Half-Yearly Pro | 119 | Member_119 | 89 | 2 |
| 3 | Half-Yearly Pro | 48 | Member_048 | 88 | 3 |
| 4 | Annual Elite | 223 | Member_223 | 99 | 1 |
| 4 | Annual Elite | 55 | Member_055 | 95 | 2 |
| 4 | Annual Elite | 175 | Member_175 | 91 | 3 |

### Task 4: Query Plan Before & After `idx_visits_member_id`
- **Before index:** `SCAN visits` (full table scan across all 20,000 rows; 13 EXPLAIN VDBE opcodes)
- **After index:** `SEARCH visits USING INDEX idx_visits_member_id (member_id=?)` (B-tree index lookup; 14 EXPLAIN VDBE opcodes)

---

## File Directory

```
Session 18/
├── README.md                 # Comprehensive session documentation & outputs
├── make_gym_seed.py          # Seed generator (random.seed(42), 1000-row batches) & loader
├── gym_seed.sql              # Generated DDL + 20,304 INSERT rows (gym_db)
├── gym_interview.sql         # Tasks 2–4 interview answers & EXPLAIN optimization
├── session_18.py             # Automated Python verification suite
├── session_18.ipynb          # Interactive Jupyter Notebook
└── database/
    └── gym_db.db             # Populated SQLite database (with idx_visits_member_id)
```

---

## How to Run Locally

```bash
python "Session 18/session_18.py"
```
