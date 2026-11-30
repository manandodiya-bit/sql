# Session 8: GROUP BY + HAVING (`tiffin_orders`)

This directory contains the complete SQL solution, documentation, automated Python verification suite, and interactive Jupyter Notebook for **Session 8: GROUP BY + HAVING**.

---

## Overview of Tasks

| Task | Topic | Deliverables & Description |
|---|---|---|
| **Task 1** | Single-Column `GROUP BY` | Queried `tiffin_orders` for per-area `orders` (`COUNT`), `revenue_inr` (`SUM(quantity * price_inr)`), and `avg_rating`, sorted by `revenue_inr DESC` (confirmed **8 rows**). |
| **Task 2** | Multi-Column `GROUP BY` | Grouped orders by `area` and `meal_type`, returning `orders`, `total_quantity`, and `avg_delivery_minutes` rounded to 1 decimal, sorted by `area, meal_type` (**29 rows**, $\le 32$). |
| **Task 3** | Group Filtering with `HAVING` | Filtered areas with `COUNT(*) >= 30` and `AVG(delivery_minutes) > 40`, returning **3 areas** (`Bopal`, `SG Highway`, `Prahlad Nagar`). |
| **Task 4** | `WHERE` + `HAVING` Report (`february_area_report`) | Filtered February 2026 orders with `WHERE`, computed per-area `orders` and `revenue_inr`, kept areas with `revenue_inr > 5000` via `HAVING`, and sorted by `revenue_inr DESC` (**4 areas**). |

---

## Task Details & Solutions

### Task 1: Per-Area Orders, Revenue & Average Rating (`GROUP BY area`)
> **Prompt:** Create `tiffin_groups.sql` with a query on `tiffin_orders` that returns one row per area with `orders` (`COUNT`), `revenue_inr` (`SUM` of `quantity * price_inr`) and `avg_rating`, sorted by `revenue_inr` descending. Confirm it returns exactly 8 rows.
>
> *Hint: Every non-aggregated column in `SELECT` must also be in `GROUP BY`, or PostgreSQL will refuse the query.*

```sql
SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(rating), 2) AS avg_rating
FROM tiffin_orders
GROUP BY area
ORDER BY revenue_inr DESC;
```

#### Output (8 rows):
| area | orders | revenue_inr | avg_rating |
|---|---:|---:|---:|
| SG Highway | 38 | 10250 | 4.44 |
| Prahlad Nagar | 32 | 10045 | 4.50 |
| Bopal | 36 | 9700 | 4.28 |
| Satellite | 34 | 9115 | 4.61 |
| Vastrapur | 26 | 6350 | 4.28 |
| CG Road | 24 | 6295 | 4.37 |
| Navrangpura | 30 | 5605 | 4.37 |
| Maninagar | 22 | 5120 | 4.10 |

---

### Task 2: Group by Area & Meal Type (`GROUP BY area, meal_type`)
> **Prompt:** Add a query to `tiffin_groups.sql` that groups orders by `area` and `meal_type` and returns `orders`, `total_quantity` and `avg_delivery_minutes` rounded to 1 decimal, sorted by `area` then `meal_type`. Run it and write the row count in a comment; it should be at most 32.

```sql
-- Verified Row Count: 29 rows (at most 32)
SELECT
    area,
    meal_type,
    COUNT(*) AS orders,
    SUM(quantity) AS total_quantity,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area, meal_type
ORDER BY area ASC, meal_type ASC;
```

- **Row Count:** `29` rows (5 areas with all 4 meal types + 3 areas with 3 meal types each = $20 + 9 = 29 \le 32$).

---

### Task 3: Filtering Groups with `HAVING`
> **Prompt:** Add a `HAVING` query to `tiffin_groups.sql` that lists areas with at least 30 orders and an average `delivery_minutes` above 40. If it returns fewer than 2 or more than 5 areas, change the two thresholds until it returns between 2 and 5, and keep the final values with the area names as a comment.

```sql
-- Final thresholds: COUNT(*) >= 30 AND AVG(delivery_minutes) > 40
-- Matching areas (3): Bopal, SG Highway, Prahlad Nagar
SELECT
    area,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area
HAVING COUNT(*) >= 30
   AND AVG(delivery_minutes) > 40
ORDER BY avg_delivery_minutes DESC, orders DESC;
```

#### Output (3 areas — within 2 to 5 range):
| area | orders | avg_delivery_minutes |
|---|---:|---:|
| Bopal | 36 | 46.4 |
| SG Highway | 38 | 44.8 |
| Prahlad Nagar | 32 | 43.0 |

---

### Task 4: `february_area_report` (`WHERE` + `HAVING`)
> **Prompt:** Finish `tiffin_groups.sql` with a report named `february_area_report`: for orders dated in February 2026 only (filtered with `WHERE`), return per-area `orders` and `revenue_inr`, keep only areas whose `revenue_inr` is above 5000 using `HAVING` (adjust the amount so 2 to 6 areas remain), and sort by `revenue_inr` descending. Run the file top to bottom.
>
> *Hint: `WHERE` filters rows before grouping; `HAVING` filters groups after the aggregates are calculated.*

```sql
CREATE VIEW february_area_report AS
SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr
FROM tiffin_orders
WHERE order_date >= '2026-02-01'
  AND order_date < '2026-03-01'
GROUP BY area
HAVING SUM(quantity * price_inr) > 5000
ORDER BY revenue_inr DESC;

SELECT
    area,
    orders,
    revenue_inr
FROM february_area_report
ORDER BY revenue_inr DESC;
```

#### Output (4 areas — within 2 to 6 range):
| area | orders | revenue_inr |
|---|---:|---:|
| Bopal | 24 | 6210 |
| SG Highway | 22 | 5845 |
| Satellite | 22 | 5640 |
| Prahlad Nagar | 18 | 5505 |

---

## File Directory

```
Session 8/
├── README.md                 # Comprehensive session documentation & outputs
├── tiffin_groups.sql         # Standalone SQL script (PostgreSQL & SQLite 3 compatible)
├── session_8.py              # Automated Python execution & verification script
├── session_8.ipynb           # Interactive Jupyter Notebook
└── database/
    └── tiffin_orders.db      # Populated SQLite database (242 orders, 8 areas)
```

---

## How to Run Locally

### 1. Execute the Python Automated Verification Script
```bash
python "Session 8/session_8.py"
```

### 2. Run in PostgreSQL (`psql`)
```bash
psql -U postgres -d your_database -f "Session 8/tiffin_groups.sql"
```

### 3. Run in SQLite CLI
```bash
python -m sqlite3 "Session 8/database/tiffin_orders.db" < "Session 8/tiffin_groups.sql"
```
