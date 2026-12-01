# Session 11: Subqueries (`society_db`)

This directory contains the Python seed generator, SQL scripts, documentation, automated verification suite, and interactive Jupyter Notebook for **Session 11: Subqueries**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Seed Generation (`make_society_seed.py` -> `society_seed.sql`) | Generated fictional housing society dataset (`random.seed(42)`) with `flats` (50 rows: `flat_id`, `tower` A–D, `bhk` 1–3) and `meter_readings` (600 rows: one per flat for each month of 2025, `units_kwh` in 40–600 scaling with BHK, `bill_inr = units_kwh * 7.5`), loaded into `database/society_db.db`. |
| **Task 2** | Scalar `WHERE` Subquery | Returned all meter readings where `units_kwh > (SELECT AVG(units_kwh) FROM meter_readings)` (`292.725`) — confirmed **281 rows**. |
| **Task 3** | Nested `IN` + `HAVING` + Average Subquery | Returned `flat_id`, `tower`, `bhk` for flats whose yearly bill exceeds `(SELECT SUM(bill_inr) / COUNT(DISTINCT flat_id) FROM meter_readings)` (`26345.25`) — confirmed **25 flats**. |
| **Task 4** | Correlated Subquery in `SELECT` List | Computed each flat's yearly `total_units` via correlated `WHERE m.flat_id = f.flat_id`; confirmed all 50 `total_units` values sum to **175,635**, matching `SELECT SUM(units_kwh) FROM meter_readings` (**175,635**). |

---

## Task Details & Solutions

### Task 1: Generate `society_seed.sql` & Load `society_db`
- Script: [`make_society_seed.py`](./make_society_seed.py) (`random.seed(42)`)
- Output SQL: [`society_seed.sql`](./society_seed.sql)
- Database: [`database/society_db.db`](./database/society_db.db)
- Verified average `units_kwh` by BHK:
  - **1 BHK:** `128.64` kWh
  - **2 BHK:** `300.18` kWh
  - **3 BHK:** `479.60` kWh

---

### Task 2: `WHERE` Subquery — Readings Above Overall Average (`281` Rows)
```sql
SELECT
    reading_id,
    flat_id,
    reading_month,
    units_kwh,
    bill_inr
FROM meter_readings
WHERE units_kwh > (SELECT AVG(units_kwh) FROM meter_readings)
ORDER BY reading_id ASC;
```
- Overall `AVG(units_kwh)`: **292.725**
- Confirmed row count: **281 rows**

---

### Task 3: Nested Subquery — Flats Above Average Yearly Total Bill (`25` Flats)
```sql
SELECT
    flat_id,
    tower,
    bhk
FROM flats
WHERE flat_id IN (
    SELECT flat_id
    FROM meter_readings
    GROUP BY flat_id
    HAVING SUM(bill_inr) > (
        SELECT SUM(bill_inr) / COUNT(DISTINCT flat_id)
        FROM meter_readings
    )
)
ORDER BY flat_id ASC;
```
- Average yearly bill per flat: **26,345.25 INR**
- Confirmed flat count: **25 flats**

---

### Task 4: Correlated Subquery in `SELECT` List — Yearly `total_units` per Flat
```sql
SELECT
    f.flat_id,
    f.tower,
    (
        SELECT SUM(m.units_kwh)
        FROM meter_readings m
        WHERE m.flat_id = f.flat_id
    ) AS total_units
FROM flats f
ORDER BY f.flat_id ASC;
```
- Confirmed sum of 50 `total_units` values: **175,635**
- Confirmed `SELECT SUM(units_kwh) FROM meter_readings`: **175,635**

---

## File Directory

```
Session 11/
├── README.md                 # Comprehensive session documentation & outputs
├── make_society_seed.py      # Seed generator (random.seed(42)) & SQLite loader
├── society_seed.sql          # Generated DDL + 650 INSERT rows (society_db)
├── society_subqueries.sql    # Tasks 2–4 subquery queries with saved count/sum comments
├── session_11.py             # Automated Python verification suite
├── session_11.ipynb          # Interactive Jupyter Notebook
└── database/
    └── society_db.db         # Populated SQLite database
```

---

## How to Run Locally

### 1. Generate Seed, Load `society_db`, and Verify All Subqueries
```bash
python "Session 11/session_11.py"
```

### 2. Run in PostgreSQL (`psql`) or MySQL (`mysql`)
```bash
# PostgreSQL
createdb society_db
psql -U postgres -d society_db -f "Session 11/society_seed.sql"
psql -U postgres -d society_db -f "Session 11/society_subqueries.sql"

# MySQL (after creating database society_db)
mysql -u root -p society_db < "Session 11/society_seed.sql"
mysql -u root -p society_db < "Session 11/society_subqueries.sql"
```
