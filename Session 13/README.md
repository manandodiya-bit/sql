# Session 13: Window Functions - Part 1 (`auto_db`)

This directory contains the Python seed generator, SQL scripts, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 13: Window Functions - Part 1**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Seed Generation (`make_auto_seed.py` -> `auto_seed.sql`) | Generated fictional auto-rickshaw dataset (`random.seed(42)`) with `drivers` (30 rows: `Driver_01`–`Driver_30` split `8, 8, 7, 7` across Ahmedabad, Surat, Vadodara, Rajkot) and `trips` (900 rows across 90 days `2026-01-01`–`2026-03-31`, `distance_km` 1–25, `fare_inr = 30 + 14 * distance_km`), loaded into `database/auto_db.db`. |
| **Task 2** | Window Aggregate (`AVG(...) OVER ()`) | Returned the 20 most expensive trips alongside `avg_fare_all` (`215.03`) and `diff_from_avg` (`164.97`), both rounded to 2 decimals. |
| **Task 3** | Ranking Functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`) | Listed the 15 longest trips comparing `row_num` (`1`–`15` via `trip_id` tie-breaker) against `rnk` and `dense_rnk` (`1` for all tied `25 km` trips). |
| **Task 4** | Partitioned Ranking (`PARTITION BY city`) | Used two CTEs (`driver_totals` + `ranked_drivers`) with `ROW_NUMBER() OVER (PARTITION BY city ORDER BY total_fare DESC)` and filtered `city_rank <= 3` to return **12 rows** (4 cities × 3 drivers). |

---

## Task Details & Solutions

### Task 1: Generate `auto_seed.sql` & Load `auto_db`
- Script: [`make_auto_seed.py`](./make_auto_seed.py) (`random.seed(42)`)
- Output SQL: [`auto_seed.sql`](./auto_seed.sql)
- Database: [`database/auto_db.db`](./database/auto_db.db)
- City counts: `Ahmedabad: 8`, `Surat: 8`, `Vadodara: 7`, `Rajkot: 7` (total `30` drivers; `900` trips).

---

### Task 2: `AVG(fare_inr) OVER ()` — Top 20 Most Expensive Trips
```sql
SELECT
    trip_id,
    distance_km,
    fare_inr,
    ROUND(AVG(fare_inr) OVER (), 2) AS avg_fare_all,
    ROUND(fare_inr - AVG(fare_inr) OVER (), 2) AS diff_from_avg
FROM trips
ORDER BY fare_inr DESC, trip_id ASC
LIMIT 20;
```
- `AVG(fare_inr) OVER ()` evaluates across all **900** rows before `ORDER BY ... LIMIT 20` is applied (`avg_fare_all = 215.03`).
- Sample first 5 rows:

| trip_id | distance_km | fare_inr | avg_fare_all | diff_from_avg |
|---:|---:|---:|---:|---:|
| 22 | 25 | 380 | 215.03 | 164.97 |
| 42 | 25 | 380 | 215.03 | 164.97 |
| 63 | 25 | 380 | 215.03 | 164.97 |
| 90 | 25 | 380 | 215.03 | 164.97 |
| 157 | 25 | 380 | 215.03 | 164.97 |

---

### Task 3: `ROW_NUMBER()` vs `RANK()` vs `DENSE_RANK()` (15 Longest Trips)
```sql
SELECT
    trip_id,
    distance_km,
    ROW_NUMBER() OVER (ORDER BY distance_km DESC, trip_id ASC) AS row_num,
    RANK() OVER (ORDER BY distance_km DESC) AS rnk,
    DENSE_RANK() OVER (ORDER BY distance_km DESC) AS dense_rnk
FROM trips
ORDER BY distance_km DESC, trip_id ASC
LIMIT 15;
```
- **Comparison on tied distances:** All top 15 trips have `distance_km = 25`. Because `ROW_NUMBER()` includes `trip_id ASC` as a tie-breaker, `row_num` increments sequentially (`1` through `15`), whereas `RANK()` and `DENSE_RANK()` assign `1` to every tied `25 km` trip. (Once `distance_km = 24` begins after all `25 km` ties, `RANK()` jumps past the tied count while `DENSE_RANK()` advances consecutively to `2`.)

---

### Task 4: Top 3 Highest-Earning Drivers per City (`12` Rows)
```sql
WITH driver_totals AS (
    SELECT
        d.driver_id,
        d.driver_name,
        d.city,
        SUM(t.fare_inr) AS total_fare
    FROM drivers d
    INNER JOIN trips t
        ON d.driver_id = t.driver_id
    GROUP BY d.driver_id, d.driver_name, d.city
),
ranked_drivers AS (
    SELECT
        driver_id,
        driver_name,
        city,
        total_fare,
        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY total_fare DESC, driver_id ASC
        ) AS city_rank
    FROM driver_totals
)
SELECT
    city,
    city_rank,
    driver_id,
    driver_name,
    total_fare
FROM ranked_drivers
WHERE city_rank <= 3
ORDER BY city ASC, city_rank ASC;
```

#### Output (12 rows — 4 cities × 3 drivers):
| city | city_rank | driver_id | driver_name | total_fare |
|---|---:|---:|---|---:|
| Ahmedabad | 1 | 20 | Driver_20 | 7720 |
| Ahmedabad | 2 | 28 | Driver_28 | 7468 |
| Ahmedabad | 3 | 25 | Driver_25 | 7176 |
| Rajkot | 1 | 13 | Driver_13 | 7356 |
| Rajkot | 2 | 27 | Driver_27 | 6740 |
| Rajkot | 3 | 22 | Driver_22 | 6410 |
| Surat | 1 | 8 | Driver_08 | 9032 |
| Surat | 2 | 3 | Driver_03 | 8188 |
| Surat | 3 | 10 | Driver_10 | 8018 |
| Vadodara | 1 | 15 | Driver_15 | 8918 |
| Vadodara | 2 | 19 | Driver_19 | 7050 |
| Vadodara | 3 | 5 | Driver_05 | 6970 |

---

## File Directory

```
Session 13/
├── README.md                 # Comprehensive session documentation & outputs
├── make_auto_seed.py         # Seed generator (random.seed(42)) & SQLite loader
├── auto_seed.sql             # Generated DDL + 930 INSERT rows (auto_db)
├── auto_windows_part1.sql    # Tasks 2–4 window function queries
├── session_13.py             # Automated Python verification suite
├── session_13.ipynb          # Interactive Jupyter Notebook
└── database/
    └── auto_db.db            # Populated SQLite database
```

---

## How to Run Locally

### 1. Generate Seed, Load `auto_db`, and Verify All Queries
```bash
python "Session 13/session_13.py"
```

### 2. Run in PostgreSQL (`psql`) or MySQL (`mysql`)
```bash
# PostgreSQL
createdb auto_db
psql -U postgres -d auto_db -f "Session 13/auto_seed.sql"
psql -U postgres -d auto_db -f "Session 13/auto_windows_part1.sql"

# MySQL (after creating database auto_db)
mysql -u root -p auto_db < "Session 13/auto_seed.sql"
mysql -u root -p auto_db < "Session 13/auto_windows_part1.sql"
```
