# Session 12: CTE (WITH Clause) (`society_db`)

This directory contains the SQL scripts, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 12: CTE (WITH Clause)** using the `society_db` housing society dataset seeded in Session 11.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Single CTE (`flat_totals`) | Computed `total_units` and `total_bill` per flat in `flat_totals` and filtered `WHERE total_bill > (SELECT AVG(total_bill) FROM flat_totals)` — confirmed **25 flats** matching Session 11's nested subquery. |
| **Task 2** | Multiple CTEs (`tower_totals`, `grand_total`) | Combined `tower_totals` and one-row `grand_total` with `CROSS JOIN` to compute each tower's `share_pct` rounded to 1 decimal — confirmed **4 rows** summing to **100.0%**. |
| **Task 3** | Recursive CTE (`WITH RECURSIVE months`) | Generated month numbers `1`–`12` recursively (`WHERE m < 12`) and joined to `meter_readings` to aggregate monthly `total_units` and `total_bill` — confirmed **12 rows**. |
| **Task 4** | Top 5 Tower Share Report (`society_cte_report.sql`) | Combined `flat_totals` and `tower_totals` CTEs (each with a one-line comment above it, no window functions) to return the top **5 flats** by `flat_share_pct` within their own tower. |

---

## Task Details & Solutions

### Task 1: Single CTE (`flat_totals`) — Flats Above Average Yearly Bill (`25` Flats)
```sql
WITH flat_totals AS (
    SELECT
        flat_id,
        SUM(units_kwh) AS total_units,
        SUM(bill_inr) AS total_bill
    FROM meter_readings
    GROUP BY flat_id
)
SELECT
    f.flat_id,
    f.tower,
    f.bhk,
    ft.total_units,
    ft.total_bill
FROM flat_totals ft
INNER JOIN flats f
    ON ft.flat_id = f.flat_id
WHERE ft.total_bill > (SELECT AVG(total_bill) FROM flat_totals)
ORDER BY f.flat_id ASC;
```
- Confirmed flat count: **25 flats** (exact match with Session 11 Task 3).

---

### Task 2: Multiple CTEs (`tower_totals` & `grand_total`) — Tower Share % (`4` Rows)
```sql
WITH tower_totals AS (
    SELECT
        f.tower,
        SUM(m.units_kwh) AS tower_units
    FROM flats f
    INNER JOIN meter_readings m
        ON f.flat_id = m.flat_id
    GROUP BY f.tower
),
grand_total AS (
    SELECT
        SUM(units_kwh) AS overall_units
    FROM meter_readings
)
SELECT
    tt.tower,
    tt.tower_units,
    ROUND(tt.tower_units * 100.0 / gt.overall_units, 1) AS share_pct
FROM tower_totals tt
CROSS JOIN grand_total gt
ORDER BY tt.tower ASC;
```

#### Output (4 rows, `share_pct` sum = `100.0%`):
| tower | tower_units | share_pct |
|---|---:|---:|
| A | 43706 | 24.9 |
| B | 54689 | 31.1 |
| C | 49323 | 28.1 |
| D | 27917 | 15.9 |

---

### Task 3: Recursive CTE (`WITH RECURSIVE months`) — Monthly Totals (`12` Rows)
```sql
WITH RECURSIVE months AS (
    SELECT 1 AS m
    UNION ALL
    SELECT m + 1
    FROM months
    WHERE m < 12
)
SELECT
    mo.m AS month_num,
    SUM(mr.units_kwh) AS total_units,
    SUM(mr.bill_inr) AS total_bill
FROM months mo
LEFT JOIN meter_readings mr
    ON SUBSTR(mr.reading_month, 6, 2) = SUBSTR('010203040506070809101112', (mo.m - 1) * 2 + 1, 2)
GROUP BY mo.m
ORDER BY mo.m ASC;
```
*(Note: If `reading_month` is stored as a `DATE` column in MySQL/PostgreSQL, `EXTRACT(MONTH FROM mr.reading_month) = mo.m` can be used directly; `SUBSTR` works portably on `'YYYY-MM'` strings across MySQL, PostgreSQL, and SQLite.)*

#### Output (12 rows):
| month_num | total_units | total_bill |
|---:|---:|---:|
| 1 | 14128 | 105960.0 |
| 2 | 14864 | 111480.0 |
| 3 | 14030 | 105225.0 |
| 4 | 14894 | 111705.0 |
| 5 | 14401 | 108007.5 |
| 6 | 14345 | 107587.5 |
| 7 | 15158 | 113685.0 |
| 8 | 14635 | 109762.5 |
| 9 | 15620 | 117150.0 |
| 10 | 14167 | 106252.5 |
| 11 | 14663 | 109972.5 |
| 12 | 14730 | 110475.0 |

---

### Task 4: Top 5 Flats by Own Tower Share (`society_cte_report.sql`, No Window Functions)
```sql
WITH
-- Compute total yearly electricity units consumed by each flat and its tower
flat_totals AS (
    SELECT
        f.flat_id,
        f.tower,
        SUM(m.units_kwh) AS total_units
    FROM flats f
    INNER JOIN meter_readings m
        ON f.flat_id = m.flat_id
    GROUP BY f.flat_id, f.tower
),
-- Compute total yearly electricity units consumed across each tower
tower_totals AS (
    SELECT
        tower,
        SUM(total_units) AS tower_units
    FROM flat_totals
    GROUP BY tower
)
SELECT
    ft.flat_id,
    ft.tower,
    ft.total_units,
    ROUND(ft.total_units * 100.0 / tt.tower_units, 1) AS flat_share_pct
FROM flat_totals ft
INNER JOIN tower_totals tt
    ON ft.tower = tt.tower
ORDER BY flat_share_pct DESC, ft.total_units DESC, ft.flat_id ASC
LIMIT 5;
```

#### Output (Top 5 flats):
| flat_id | tower | total_units | flat_share_pct |
|---:|---|---:|---:|
| 22 | D | 5532 | 19.8 |
| 12 | D | 5284 | 18.9 |
| 9 | A | 6102 | 14.0 |
| 5 | A | 6081 | 13.9 |
| 37 | A | 5853 | 13.4 |

---

## File Directory

```
Session 12/
├── README.md                 # Comprehensive session documentation & outputs
├── society_cte.sql           # Tasks 1–3 CTE queries (single, dual, recursive)
├── society_cte_report.sql    # Task 4 single-query CTE report (no window functions)
├── session_12.py             # Automated Python verification suite
├── session_12.ipynb          # Interactive Jupyter Notebook
└── database/
    └── society_db.db         # Populated SQLite database
```

---

## How to Run Locally

### 1. Run Automated Verification (SQLite)
```bash
python "Session 12/session_12.py"
```

### 2. Run in PostgreSQL (`psql`) or MySQL (`mysql`)
```bash
# PostgreSQL
psql -U postgres -d society_db -f "Session 11/society_seed.sql"
psql -U postgres -d society_db -f "Session 12/society_cte.sql"
psql -U postgres -d society_db -f "Session 12/society_cte_report.sql"

# MySQL
mysql -u root -p society_db < "Session 11/society_seed.sql"
mysql -u root -p society_db < "Session 12/society_cte.sql"
mysql -u root -p society_db < "Session 12/society_cte_report.sql"
```
