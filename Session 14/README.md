# Session 14: Window Functions - Part 2 (`auto_db`)

This directory contains the SQL query script, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 14: Window Functions - Part 2** using the `auto_db` auto-rickshaw dataset seeded in Session 13.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | `LAG()` & Day-over-Day Change | Built `daily` CTE (`90` days) and used `LAG(total_fare_inr)` to compute `prev_day_fare` and `change_inr` for the first 15 days (day 1 = `NULL`). |
| **Task 2** | `LEAD()` Drop-Day Filter | Computed `next_day_fare` via `LEAD(total_fare_inr)` in a CTE and filtered `next_day_fare < 0.85 * total_fare_inr` — confirmed **18 days** (saved as comment). |
| **Task 3** | Running Total (`SUM(...) OVER`) | Computed `cumulative_fare_inr` across all 90 days; confirmed final value (**193,530**) equals `SELECT SUM(fare_inr) FROM trips` (**193,530**, both saved as comments). |
| **Task 4** | Combined Daily Window Report | Returned all **90 rows** with `prev_day_fare`, `next_day_fare`, `cumulative_fare_inr`, and 7-day moving average `ma7_fare_inr` (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`, rounded to 2 decimals). |

---

## Task Details & Solutions

### Task 1: `LAG()` — First 15 Days & Day-over-Day Change
```sql
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS prev_day_fare,
    total_fare_inr - LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS change_inr
FROM daily
ORDER BY trip_date ASC
LIMIT 15;
```
- Sample first 5 days (`2026-01-01` has `NULL` for `prev_day_fare` and `change_inr`):

| trip_date | total_fare_inr | prev_day_fare | change_inr |
|---|---:|---:|---:|
| 2026-01-01 | 2050 | *NULL* | *NULL* |
| 2026-01-02 | 2456 | 2050 | 406 |
| 2026-01-03 | 1700 | 2456 | -756 |
| 2026-01-04 | 2162 | 1700 | 462 |
| 2026-01-05 | 1714 | 2162 | -448 |

---

### Task 2: `LEAD()` — Days Where Next Day Drops Below 85% (`18` Days)
```sql
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
),
with_next AS (
    SELECT
        trip_date,
        total_fare_inr,
        LEAD(total_fare_inr) OVER (ORDER BY trip_date ASC) AS next_day_fare
    FROM daily
)
SELECT
    trip_date,
    total_fare_inr,
    next_day_fare
FROM with_next
WHERE next_day_fare IS NOT NULL
  AND next_day_fare < 0.85 * total_fare_inr
ORDER BY trip_date ASC;
```
- Confirmed count of days: **18**

---

### Task 3: Running Total Over All 90 Days (`193,530` INR)
```sql
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    SUM(total_fare_inr) OVER (ORDER BY trip_date ASC) AS cumulative_fare_inr
FROM daily
ORDER BY trip_date ASC;
```
- Confirmed last `cumulative_fare_inr`: **193,530**
- Confirmed `SELECT SUM(fare_inr) FROM trips`: **193,530**

---

### Task 4: Combined Daily Window Report (`90` Rows)
```sql
WITH daily AS (
    SELECT
        trip_date,
        SUM(fare_inr) AS total_fare_inr
    FROM trips
    GROUP BY trip_date
)
SELECT
    trip_date,
    total_fare_inr,
    LAG(total_fare_inr) OVER (ORDER BY trip_date ASC) AS prev_day_fare,
    LEAD(total_fare_inr) OVER (ORDER BY trip_date ASC) AS next_day_fare,
    SUM(total_fare_inr) OVER (ORDER BY trip_date ASC) AS cumulative_fare_inr,
    ROUND(
        AVG(total_fare_inr) OVER (
            ORDER BY trip_date ASC
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS ma7_fare_inr
FROM daily
ORDER BY trip_date ASC;
```
- Verified output: **90 rows** (`2026-01-01` through `2026-03-31`).

---

## File Directory

```
Session 14/
├── README.md                 # Comprehensive session documentation & outputs
├── auto_windows_part2.sql    # Tasks 1–4 window function queries (LAG, LEAD, Running Total, MA7)
├── session_14.py             # Automated Python verification suite
├── session_14.ipynb          # Interactive Jupyter Notebook
└── database/
    └── auto_db.db            # Populated SQLite database
```

---

## How to Run Locally

### 1. Run Automated Verification (SQLite)
```bash
python "Session 14/session_14.py"
```

### 2. Run Whole File in PostgreSQL (`psql`) or MySQL (`mysql`)
```bash
# PostgreSQL
psql -U postgres -d auto_db -f "Session 13/auto_seed.sql"
psql -U postgres -d auto_db -f "Session 14/auto_windows_part2.sql"

# MySQL
mysql -u root -p auto_db < "Session 13/auto_seed.sql"
mysql -u root -p auto_db < "Session 14/auto_windows_part2.sql"
```
