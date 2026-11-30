# Session 9: JOINS - Part 1 (`fest_db`)

This directory contains the complete Python seed generator, SQL scripts, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 9: JOINS - Part 1**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Seed Generation (`make_fest_seed.py` -> `fest_seed.sql`) | Generated fictional college fest dataset (`random.seed(42)`) with `students` (60 rows, 25 with `referred_by < student_id`), `events` (8 rows), and `registrations` (200 unique `(student_id, event_id)` pairs using only students 1–50 and events 1–6), loaded into `database/fest_db.db`. |
| **Task 2** | Multi-Table `INNER JOIN` | Joined `registrations r`, `students s`, and `events e` to return `reg_id`, `student_name`, `event_name`, `fee_inr`, and `reg_date` (confirmed **200 rows**). |
| **Task 3** | Anti-Join via `LEFT JOIN` (No Subquery) | Joined `students` to `registrations` with `WHERE r.reg_id IS NULL` to list unregistered students (confirmed **10 rows**: `student_id` 51–60). |
| **Task 4** | Anti-Join via `RIGHT JOIN` | Started from `registrations` and used `RIGHT JOIN events` with `WHERE r.reg_id IS NULL` to find events nobody registered for (confirmed **2 rows**: `event_id` 7 and 8). |

---

## Task Details & Solutions

### Task 1: Generate `fest_seed.sql` & Load `fest_db`
- Script: [`make_fest_seed.py`](./make_fest_seed.py) (uses `random.seed(42)`)
- Output SQL: [`fest_seed.sql`](./fest_seed.sql)
- Database: [`database/fest_db.db`](./database/fest_db.db)
- Schema summary:
  - `students` (`student_id`, `student_name`, `branch`, `year`, `referred_by`) — **60 rows**, `25` non-NULL `referred_by` pointing to a lower `student_id`, `35` `NULL`.
  - `events` (`event_id`, `event_name`, `fee_inr`, `hall`) — **8 rows**.
  - `registrations` (`reg_id`, `student_id`, `event_id`, `reg_date`) — **200 rows**, strictly using `student_id` 1–50 and `event_id` 1–6 with `UNIQUE (student_id, event_id)`.

---

### Task 2: `INNER JOIN` — Registration Details (200 Rows)
```sql
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    r.reg_date
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
ORDER BY r.reg_id ASC;
```
- Verified output: **200 rows** (sample first 5):

| reg_id | student_name | event_name | fee_inr | reg_date |
|---:|---|---|---:|---|
| 1 | Tanvi Bhatt | Tech Quiz Finals | 100 | 2026-02-16 |
| 2 | Isha Desai | RoboWars Arena | 300 | 2026-03-12 |
| 3 | Aditi Reddy | RoboWars Arena | 300 | 2026-03-25 |
| 4 | Aditi Reddy | CodeSprint Hackathon | 250 | 2026-03-28 |
| 5 | Vihaan Nair | RoboWars Arena | 300 | 2026-02-18 |

---

### Task 3: `LEFT JOIN` — Unregistered Students (10 Rows, No Subquery)
```sql
SELECT
    s.student_id,
    s.student_name,
    s.branch,
    s.year
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id
WHERE r.reg_id IS NULL
ORDER BY s.student_id ASC;
```

#### Output (10 rows — students 51 to 60):
| student_id | student_name | branch | year |
|---:|---|---|---:|
| 51 | Arjun Bhatt | IT | 3 |
| 52 | Karan Nair | CSE | 4 |
| 53 | Vihaan Patel | AI-DS | 1 |
| 54 | Sai Bhatt | ME | 4 |
| 55 | Aditi Kapoor | CSE | 2 |
| 56 | Manan Sharma | ME | 3 |
| 57 | Pooja Trivedi | ECE | 4 |
| 58 | Arjun Shah | ECE | 2 |
| 59 | Isha Patel | AI-DS | 3 |
| 60 | Vivaan Patel | CE | 4 |

---

### Task 4: `RIGHT JOIN` — Events With Zero Registrations (2 Rows)
```sql
SELECT
    e.event_id,
    e.event_name,
    e.fee_inr,
    e.hall
FROM registrations r
RIGHT JOIN events e
    ON r.event_id = e.event_id
WHERE r.reg_id IS NULL
ORDER BY e.event_id ASC;
```

#### Output (2 rows — events 7 and 8):
| event_id | event_name | fee_inr | hall |
|---:|---|---:|---|
| 7 | Drone Obstacle Race | 350 | Sports Ground |
| 8 | CyberSec CTF | 250 | Innovation Center |

---

## File Directory

```
Session 9/
├── README.md                 # Comprehensive session documentation & outputs
├── make_fest_seed.py         # Seed generator (random.seed(42)) & SQLite loader
├── fest_seed.sql             # Generated DDL + 268 INSERT rows (PostgreSQL & SQLite)
├── fest_joins_part1.sql      # Tasks 2–4 JOIN queries (INNER, LEFT, RIGHT JOIN)
├── session_9.py              # Automated Python verification suite
├── session_9.ipynb           # Interactive Jupyter Notebook
└── database/
    └── fest_db.db            # Populated SQLite database
```

---

## How to Run Locally

### 1. Generate Seed, Load `fest_db`, and Verify All Joins
```bash
python "Session 9/session_9.py"
```

### 2. Run in PostgreSQL (`psql`)
```bash
createdb fest_db
psql -U postgres -d fest_db -f "Session 9/fest_seed.sql"
psql -U postgres -d fest_db -f "Session 9/fest_joins_part1.sql"
```
