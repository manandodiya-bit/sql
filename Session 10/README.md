# Session 10: JOINS - Part 2 (`fest_db`)

This directory contains the SQL query script, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 10: JOINS - Part 2** using the `fest_db` college fest database seeded in Session 9.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | `SELF JOIN` (`students` to `students`) | Joined `students s` to `students ref` on `s.referred_by = ref.student_id` to return `student` and `referred_by_name` (confirmed **25 rows**, matching the 25 non-NULL `referred_by` values). |
| **Task 2** | Multiple Join with Optional Referrer | Joined `registrations r`, `students s`, `events e`, and `LEFT JOIN students ref` so students without a referrer still appear (confirmed **200 rows**). |
| **Task 3** | Duplicate Registration Detection | Rebuilt `registrations` without `UNIQUE (student_id, event_id)`, inserted 5 duplicate registrations (`reg_id` 201–205), and detected them using `GROUP BY ... HAVING COUNT(*) > 1` (confirmed **5 rows**, each with count **2**). |
| **Task 4** | Portable `FULL JOIN` (`UNION` of `LEFT` & `RIGHT` Joins) | Combined `LEFT JOIN` and `RIGHT JOIN` with `UNION` (MySQL, PostgreSQL & SQLite 3.39+ compatible) returning `student_id`, `student_name`, `reg_id`, and `event_id` (confirmed **215 rows**: 205 registrations + 10 unregistered students). |

---

## Task Details & Solutions

### Task 1: `SELF JOIN` — Referred Students & Referrers (25 Rows)
```sql
SELECT
    s.student_name AS student,
    ref.student_name AS referred_by_name
FROM students s
INNER JOIN students ref
    ON s.referred_by = ref.student_id
ORDER BY s.student_id ASC;
```
- Verified row count: **25 rows** (equals `SELECT COUNT(*) FROM students WHERE referred_by IS NOT NULL;`).
- Sample first 5 rows:

| student | referred_by_name |
|---|---|
| Rohan Desai | Isha Desai |
| Vihaan Verma | Isha Desai |
| Diya Mehta | Aditi Iyer |
| Ishaan Iyer | Tanvi Patel |
| Aditya Patel | Aditi Iyer |

---

### Task 2: Multiple Join — Registrations with Optional Referrer (200 Rows)
```sql
SELECT
    r.reg_id,
    s.student_name,
    e.event_name,
    e.fee_inr,
    ref.student_name AS referred_by_name
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
LEFT JOIN students ref
    ON s.referred_by = ref.student_id
ORDER BY r.reg_id ASC;
```
- Verified output: **200 rows** (sample first 6):

| reg_id | student_name | event_name | fee_inr | referred_by_name |
|---:|---|---|---:|---|
| 1 | Tanvi Bhatt | Tech Quiz Finals | 100 | *NULL* |
| 2 | Isha Desai | RoboWars Arena | 300 | *NULL* |
| 3 | Aditi Reddy | RoboWars Arena | 300 | *NULL* |
| 4 | Aditi Reddy | CodeSprint Hackathon | 250 | *NULL* |
| 5 | Vihaan Nair | RoboWars Arena | 300 | *NULL* |
| 6 | Vivaan Nair | CodeSprint Hackathon | 250 | Tanvi Patel |

---

### Task 3: Insert 5 Duplicate Registrations & Detect via `HAVING COUNT(*) > 1`
Since Session 9's `fest_seed.sql` placed `UNIQUE (student_id, event_id)` on `registrations`, `fest_joins_part2.sql` rebuilds `registrations` without that constraint (using portable SQL across MySQL, PostgreSQL, and SQLite) before inserting `reg_id` 201–205 repeating the first 5 `(student_id, event_id)` pairs:

```sql
INSERT INTO registrations (reg_id, student_id, event_id, reg_date) VALUES
    (201, 24, 6, '2026-03-29'),
    (202, 2,  2, '2026-03-29'),
    (203, 44, 2, '2026-03-30'),
    (204, 44, 1, '2026-03-30'),
    (205, 41, 2, '2026-03-31');

SELECT
    s.student_name,
    e.event_name,
    COUNT(*) AS times_registered
FROM registrations r
INNER JOIN students s
    ON r.student_id = s.student_id
INNER JOIN events e
    ON r.event_id = e.event_id
GROUP BY
    r.student_id,
    r.event_id,
    s.student_name,
    e.event_name
HAVING COUNT(*) > 1
ORDER BY s.student_name ASC, e.event_name ASC;
```

#### Output (5 rows, each with count 2):
| student_name | event_name | times_registered |
|---|---|---:|
| Aditi Reddy | CodeSprint Hackathon | 2 |
| Aditi Reddy | RoboWars Arena | 2 |
| Isha Desai | RoboWars Arena | 2 |
| Tanvi Bhatt | Tech Quiz Finals | 2 |
| Vihaan Nair | RoboWars Arena | 2 |

---

### Task 4: Portable `FULL JOIN` Emulation (`LEFT JOIN` + `RIGHT JOIN` with `UNION`, 215 Rows)
```sql
SELECT
    s.student_id AS student_id,
    s.student_name AS student_name,
    r.reg_id AS reg_id,
    r.event_id AS event_id
FROM students s
LEFT JOIN registrations r
    ON s.student_id = r.student_id

UNION

SELECT
    s.student_id AS student_id,
    s.student_name AS student_name,
    r.reg_id AS reg_id,
    r.event_id AS event_id
FROM students s
RIGHT JOIN registrations r
    ON s.student_id = r.student_id
ORDER BY student_id ASC, reg_id ASC;
```
- Verified output: **215 rows** (**205** registrations + **10** unregistered students `51`–`60` with `reg_id = NULL`, `event_id = NULL`).
- Every join uses an explicit `ON` clause and explicit column lists instead of `SELECT *`.

---

## File Directory

```
Session 10/
├── README.md                 # Comprehensive session documentation & outputs
├── fest_joins_part2.sql      # Complete Session 10 SQL script (Tasks 1 - 4)
├── session_10.py             # Automated Python verification suite
├── session_10.ipynb          # Interactive Jupyter Notebook
└── database/
    └── fest_db.db            # Populated SQLite database (post-execution state)
```

---

## How to Run Locally

### 1. Run Automated Verification (SQLite)
```bash
python "Session 10/session_10.py"
```

### 2. Run Whole File in PostgreSQL (`psql`) or MySQL (`mysql`)
```bash
# PostgreSQL
psql -U postgres -d fest_db -f "Session 9/fest_seed.sql"
psql -U postgres -d fest_db -f "Session 10/fest_joins_part2.sql"

# MySQL (after creating database fest_db)
mysql -u root -p fest_db < "Session 9/fest_seed.sql"
mysql -u root -p fest_db < "Session 10/fest_joins_part2.sql"
```
