# SQL for Data Science

Welcome to the **SQL for Data Science** repository. This repository contains complete solutions, schema architectures, production SQL scripts, interactive Jupyter Notebooks, datasets, and automated verification suites for relational database management and SQL sessions.

---

## Repository Structure

```
sql/
├── .gitignore
├── README.md                          # Main repository index & setup guide
├── Session 1/
│   ├── README.md                      # Detailed Task writeups & conceptual analysis
│   ├── session_1.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── music_streaming_mysql.sql      # Dedicated MySQL 8.0+ production DDL & queries
│   ├── music_streaming_sqlite.sql     # Dedicated SQLite 3 script
│   ├── session_1.py                   # Automated Python test & verification script
│   ├── session_1.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── music_streaming_app.db     # Populated SQLite database file
├── Session 2/
│   ├── README.md                      # Detailed Task writeups, analysis & rationales
│   ├── session_2.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── foodie_app_mysql.sql           # Dedicated MySQL 8.0+ production DDL & seeds
│   ├── foodie_app_sqlite.sql          # Dedicated SQLite 3 script
│   ├── session_2.py                   # Automated Python test & verification script
│   ├── session_2.ipynb                # Interactive Jupyter Notebook
│   ├── generate_screenshot.py         # Screenshot generator script
│   ├── database/
│   │   └── foodie_app.db              # Active SQLite database file
│   └── screenshots/
│       └── task5_sql_error_and_correction.png # Diagnostic error screenshot
├── Session 3/
│   ├── README.md                      # Detailed DML documentation & state transitions
│   ├── session_3.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── playlist_mysql.sql             # Dedicated MySQL 8.0+ production DML script
│   ├── playlist_sqlite.sql            # Dedicated SQLite 3 script
│   ├── session_3.py                   # Automated Python test & verification script
│   ├── session_3.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── spotify_playlist.db        # Populated SQLite database file
├── Session 4/
│   ├── README.md                      # Comprehensive query documentation & grammar debugging
│   ├── session_4.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── music_and_orders_mysql.sql     # Dedicated MySQL 8.0+ production DDL & queries
│   ├── music_and_orders_sqlite.sql    # Dedicated SQLite 3 script
│   ├── session_4.py                   # Automated Python test & verification script
│   ├── session_4.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── music_and_orders.db        # Populated SQLite database file
├── Session 5/
│   ├── README.md                      # Advanced filtering, Boolean logic & pattern matching
│   ├── session_5.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── restaurants_filtering_mysql.sql# Dedicated MySQL 8.0+ production DDL & queries
│   ├── restaurants_filtering_sqlite.sql# Dedicated SQLite 3 script
│   ├── session_5.py                   # Automated Python test & verification script
│   ├── session_5.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── restaurants.db             # Populated SQLite database file
├── Session 6/
│   ├── README.md                      # ORDER BY, multi-column sorting & tie-breaking
│   ├── session_6.sql                  # Complete SQL execution script (Tasks 1 - 5)
│   ├── sorting_mysql.sql              # Dedicated MySQL 8.0+ production DDL & queries
│   ├── sorting_sqlite.sql             # Dedicated SQLite 3 script
│   ├── session_6.py                   # Automated Python test & verification script
│   ├── session_6.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── sorting_db.db              # Populated SQLite database file
├── Session 7/
    ├── README.md                      # Aggregate functions, GROUP BY & NULL handling
    ├── session_7.sql                  # Complete SQL execution script (Tasks 1 - 5)
    ├── orders_aggregates_mysql.sql    # Dedicated MySQL 8.0+ production DDL & queries
    ├── orders_aggregates_sqlite.sql   # Dedicated SQLite 3 script
    ├── session_7.py                   # Automated Python test & verification script
    ├── session_7.ipynb                # Interactive Jupyter Notebook
    └── database/
        └── orders.db                  # Populated SQLite database file
├── Session 8/
    ├── README.md                      # GROUP BY + HAVING documentation & query outputs
    ├── tiffin_groups.sql              # Complete SQL script for tiffin_orders (Tasks 1 - 4)
    ├── session_8.py                   # Automated Python test & verification script
    ├── session_8.ipynb                # Interactive Jupyter Notebook
    └── database/
        └── tiffin_orders.db           # Populated SQLite database file
├── Session 9/
│   ├── README.md                      # JOINS - Part 1 documentation & query outputs
│   ├── make_fest_seed.py              # Seed generator (random.seed(42)) & SQLite loader
│   ├── fest_seed.sql                  # Generated DDL + seed INSERT script (fest_db)
│   ├── fest_joins_part1.sql           # Tasks 2 - 4 JOIN queries (INNER, LEFT, RIGHT)
│   ├── session_9.py                   # Automated Python test & verification script
│   ├── session_9.ipynb                # Interactive Jupyter Notebook
│   └── database/
│       └── fest_db.db                 # Populated SQLite database file
├── Session 10/
│   ├── README.md                      # JOINS - Part 2 documentation & query outputs
│   ├── fest_joins_part2.sql           # Tasks 1 - 4 JOIN queries (SELF, Multi-Join, Duplicates, FULL)
│   ├── session_10.py                  # Automated Python test & verification script
│   ├── session_10.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── fest_db.db                 # Populated SQLite database file
├── Session 11/
│   ├── README.md                      # Subqueries documentation & query outputs
│   ├── make_society_seed.py           # Seed generator (random.seed(42)) & SQLite loader
│   ├── society_seed.sql               # Generated DDL + seed INSERT script (society_db)
│   ├── society_subqueries.sql         # Tasks 2 - 4 subquery queries (WHERE, IN+HAVING, SELECT)
│   ├── session_11.py                  # Automated Python test & verification script
│   ├── session_11.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── society_db.db              # Populated SQLite database file
├── Session 12/
│   ├── README.md                      # CTE (WITH Clause) documentation & query outputs
│   ├── society_cte.sql                # Tasks 1 - 3 CTE queries (single, dual, recursive)
│   ├── society_cte_report.sql         # Task 4 top-5 tower share CTE report
│   ├── session_12.py                  # Automated Python test & verification script
│   ├── session_12.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── society_db.db              # Populated SQLite database file
├── Session 13/
│   ├── README.md                      # Window Functions - Part 1 documentation & outputs
│   ├── make_auto_seed.py              # Seed generator (random.seed(42)) & SQLite loader
│   ├── auto_seed.sql                  # Generated DDL + seed INSERT script (auto_db)
│   ├── auto_windows_part1.sql         # Tasks 2 - 4 window function queries
│   ├── session_13.py                  # Automated Python test & verification script
│   ├── session_13.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── auto_db.db                 # Populated SQLite database file
├── Session 14/
│   ├── README.md                      # Window Functions - Part 2 documentation & outputs
│   ├── auto_windows_part2.sql         # Tasks 1 - 4 queries (LAG, LEAD, Running Total, MA7)
│   ├── session_14.py                  # Automated Python test & verification script
│   ├── session_14.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── auto_db.db                 # Populated SQLite database file
├── Session 15/
│   ├── README.md                      # SQL + Python Integration documentation & outputs
│   ├── sql_python_upi.ipynb           # Executed Jupyter Notebook (Tasks 1 - 4)
│   ├── session_15.py                  # Automated notebook runner & verification script
│   ├── upi_payments.db                # Generated SQLite database (2,000 rows)
│   ├── upi_report_2026-02-05.csv      # Daily parameterised report (2026-02-05)
│   ├── upi_report_2026-02-14.csv      # Daily parameterised report (2026-02-14)
│   └── upi_report_2026-02-28.csv      # Daily parameterised report (2026-02-28)
├── Session 16/
│   ├── README.md                      # SQL Project - Sales Analysis documentation & outputs
│   ├── recharge_project.ipynb         # Executed Jupyter Notebook (Tasks 1 - 4)
│   ├── session_16.py                  # Automated notebook runner & verification script
│   ├── recharge.db                    # Populated SQLite database (6, 150, 1500 rows)
│   ├── plans.csv                      # Source plans seed (6 rows)
│   ├── customers.csv                  # Source customers seed (150 rows)
│   ├── sales.csv                      # Source sales seed (1,500 rows)
│   ├── monthly_channel_revenue.csv    # Monthly x channel revenue (18 rows)
│   ├── top_customers.csv              # Top 10 customers by total spend
│   ├── plan_report.csv                # Plan performance & revenue share (6 rows)
│   └── kpi_summary.csv                # Overall KPI summary (1 row)
├── Session 17/
│   ├── README.md                      # SQL Project - HR Analysis documentation & outputs
│   ├── make_hr_seed.py                # Seed generator (random.seed(42)) & SQLite loader
│   ├── hr_seed.sql                    # Generated DDL + seed INSERT script (nbfc_hr)
│   ├── hr_insights.sql                # Tasks 2 - 4 HR analysis queries
│   ├── session_17.py                  # Automated Python test & verification script
│   ├── session_17.ipynb               # Interactive Jupyter Notebook
│   └── database/
│       └── nbfc_hr.db                 # Populated SQLite database file
└── Session 18/
    ├── README.md                      # Interview Questions + Final Revision documentation
    ├── make_gym_seed.py               # Seed generator (random.seed(42), 1000-row batches)
    ├── gym_seed.sql                   # Generated DDL + 20,304 INSERT rows (gym_db)
    ├── gym_interview.sql              # Tasks 2 - 4 interview answers & EXPLAIN optimization
    ├── session_18.py                  # Automated Python test & verification script
    ├── session_18.ipynb               # Interactive Jupyter Notebook
    └── database/
        └── gym_db.db                  # Populated SQLite database file
```

---

## Curriculum Overview

| Session | Topic | Key Concepts | Status |
|---|---|---|---|
| **[Session 1](Session%201/)** | Database Introduction & SQL Basics | RDBMS Architecture, Table vs Row vs Column (Zomato), DDL `CREATE TABLE`, DML `INSERT`, `SELECT ... WHERE` Filter | **Completed** |
| **[Session 2](Session%202/)** | Database Setup + CREATE TABLE | Engine Setup, Data Types, Constraints (PK, UNIQUE, CHECK), Decimal Precision, Error Diagnosis & Fix | **Completed** |
| **[Session 3](Session%203/)** | INSERT, UPDATE & DELETE | DML Lifecycle, In-Place Updates, Safe Deletions with WHERE, Compound Filtering, String Concatenation | **Completed** |
| **[Session 4](Session%204/)** | SELECT Statement Basics | Column Projection, Row Pagination (`LIMIT`), Deduplication (`DISTINCT`), Column Aliases (`AS`), Grammar & Clause Placement | **Completed** |
| **[Session 5](Session%205/)** | WHERE Clause + LIKE | Boolean Operator Precedence (`AND`/`OR`), Wildcard Matching (`LIKE 'Swa%'`), Inclusive Ranges (`BETWEEN`), Set Membership (`IN`) | **Completed** |
| **[Session 6](Session%206/)** | ORDER BY + Sorting | Ascending/Descending (`ASC`/`DESC`), Multi-Column Sorts, Pagination (`LIMIT`), Collation & Tie-Breaking | **Completed** |
| **[Session 7](Session%207/)** | Aggregate Functions | Aggregations (`COUNT`, `AVG`, `MAX`, `MIN`, `SUM`), Categorical Grouping (`GROUP BY`), Statistical NULL Semantics | **Completed** |
| **[Session 8](Session%208/)** | GROUP BY + HAVING | Single & Multi-Column `GROUP BY`, `HAVING` Group Filtering, `WHERE` vs `HAVING` (`february_area_report`) | **Completed** |
| **[Session 9](Session%209/)** | JOINS - Part 1 | Seed Generation (`make_fest_seed.py`), Multi-Table `INNER JOIN`, `LEFT JOIN` & `RIGHT JOIN` Anti-Joins | **Completed** |
| **[Session 10](Session%2010/)** | JOINS - Part 2 | `SELF JOIN` (`students`), Multi-Join + `LEFT JOIN` Referrer, Duplicate Detection (`HAVING COUNT(*) > 1`), Portable `FULL JOIN` (`UNION`) | **Completed** |
| **[Session 11](Session%2011/)** | Subqueries | Seed Generation (`make_society_seed.py`), Scalar `WHERE` Subquery, Nested `IN` + `HAVING` Subquery, Correlated `SELECT` Subquery | **Completed** |
| **[Session 12](Session%2012/)** | CTE (WITH Clause) | Single CTE (`flat_totals`), Dual CTE + `CROSS JOIN` (`tower_totals`, `grand_total`), `WITH RECURSIVE` Months, Top-5 Report (`society_cte_report.sql`) | **Completed** |
| **[Session 13](Session%2013/)** | Window Functions - Part 1 | Seed Generation (`make_auto_seed.py`), `AVG() OVER ()`, `ROW_NUMBER()` vs `RANK()` vs `DENSE_RANK()`, Partitioned Top-3 per City | **Completed** |
| **[Session 14](Session%2014/)** | Window Functions - Part 2 | `LAG()` Day-over-Day Change, `LEAD()` Drop-Day Filter, Running Total (`SUM() OVER`), 7-Day Moving Average (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`) | **Completed** |
| **[Session 15](Session%2015/)** | SQL + Python Integration | `sqlite3` Batch `executemany`, Parameterised `get_payments`, Pandas `groupby` vs SQL `GROUP BY` (`np.allclose`), Parameterised Daily CSV Reports | **Completed** |
| **[Session 16](Session%2016/)** | SQL Project – Sales Analysis | Synthetic CSV Seeds (`np.random.seed(42)`), `recharge.db` ETL (`executemany`), Monthly Channel Revenue, Dashboard CSV Pack (`top_customers`, `plan_report`, `kpi_summary`) | **Completed** |
| **[Session 17](Session%2017/)** | SQL Project – HR Analysis | NBFC Seed (`make_hr_seed.py`), Department Payroll Report, `DENSE_RANK()` Top-3 Salaries, Compensation-Performance Alignment Insight | **Completed** |
| **[Session 18](Session%2018/)** | Interview Questions + Final Revision | Gym Seed (`make_gym_seed.py`), Anti-Join, 2nd-Highest `MAX`, Shared Emails, `DENSE_RANK()` Top-3 Visitors, `EXPLAIN` + `CREATE INDEX` | **Completed** |

---

## Session Highlights

### [Session 1: Database Introduction & SQL Basics](Session%201/)
- **Music Streaming App (`music_streaming_app`):** Created `playlists` table with `playlist_id`, `name`, and `created_by`.
- **Sample Data Insertion:** Inserted popular playlists ('Bollywood Hits', 'Chill Vibes', 'Workout Mix') by different users.
- **Filtered Queries:** Filtered playlists by user using `SELECT ... WHERE created_by = 'Amit'`.
- **Conceptual Architecture:** Comprehensive breakdown comparing **Table**, **Row**, and **Column** using real-world **Zomato** application analogies.

### [Session 2: Database Setup + CREATE TABLE](Session%202/)
- **Food Delivery Backend (`foodie_app` - Zomato Style):** Implemented `restaurants` table with `id`, `name`, `cuisine`, `rating`, `location` and `CHECK` constraints on ratings.
- **E-Commerce Backend (`users` - Flipkart Style):** Implemented `users` table with `user_id`, `username`, `email`, `phone_number`, `created_at`.
- **Data Type Rationale:** Deep architectural analysis explaining why `VARCHAR(15)` must be used for phone numbers over numeric integers (preserving leading zeroes, supporting `+` international format, preventing overflow).
- **Error Diagnostics:** Intentional syntax error demonstration, parser behavior analysis, corrected SQL, and visual terminal screenshot.

### [Session 3: INSERT, UPDATE & DELETE](Session%203/)
- **Spotify Playlist Table (`Playlist`):** Created table (`id`, `song_name`, `artist`, `duration`) and inserted favorite song.
- **Data Cleansing with UPDATE:** Fixed artist typo from `'Arjit Singh'` to `'Arijit Singh'` using `UPDATE ... WHERE`.
- **Safe Record Deletion:** Purged sub-120s audio interludes using `DELETE ... WHERE duration < 120`.
- **Compound Conditional Concatenation:** Appended `' (Remix)'` to songs by `'AP Dhillon'` with `duration > 180s` across SQLite (`||`) and MySQL (`CONCAT`).

### [Session 4: SELECT Statement Basics](Session%204/)
- **Full & Projected SELECT Queries:** Retrieved all columns (`SELECT *`) and specific subsets (`SELECT song_name, artist`) from `MusicPlaylist`.
- **Pagination with LIMIT:** Extracted top 3 rows using `LIMIT 3`.
- **Unique Records with DISTINCT:** Deduplicated restaurant names across order histories using `SELECT DISTINCT restaurant`.
- **Column Aliasing:** Renamed technical column headers to business terms (`Dish` and `Date Ordered`).
- **Clause Grammar Debugging:** Detailed analysis of `LIMIT` and `DISTINCT` placement, tuple-level uniqueness, and non-deterministic behavior without `ORDER BY`.

### [Session 5: WHERE Clause + LIKE](Session%205/)
- **Restaurants Schema (`Restaurants`):** Seeded 8 realistic restaurants across Gujarat cities (Ahmedabad, Surat, Vadodara, Rajkot).
- **Boolean Precedence:** Demonstrated why parentheses around `(city = 'Ahmedabad' OR city = 'Surat')` are essential due to `AND` evaluating before `OR`.
- **Wildcard Substring Filtering:** Matched names starting with `'Swa'` using `LIKE 'Swa%'`.
- **Range Queries:** Filtered ratings in the closed interval $[3.5, 4.5]$ using `BETWEEN`.
- **Set Membership:** Filtered multiple cuisines cleanly using `IN ('Chinese', 'Italian', 'South Indian')`.

### [Session 6: ORDER BY + Sorting](Session%206/)
- **Ascending Price Sorting:** Ordered e-commerce products from lowest to highest price (`ORDER BY price ASC`).
- **Top 5 Expensive Products:** Combined descending sort with row limiting (`ORDER BY price DESC LIMIT 5`).
- **Multi-Column Movie Sorting:** Sorted by `release_year DESC`, with release-year ties resolved by `rating DESC`.
- **A-Z Directory Ordering:** Implemented alphabetical restaurant listings (`ORDER BY name ASC LIMIT 10`).
- **Trending Chart Tie-Breaks:** Ranked trending songs by `play_count DESC`, resolving play-count ties by `added_date DESC`.

### [Session 7: Aggregate Functions](Session%207/)
- **Orders Table (`Orders`):** Created Flipkart simulation table with intentional `NULL` order amounts.
- **Counting Orders per User:** Grouped and counted order frequency via `COUNT(*) GROUP BY user_name`.
- **Average Amount Calculation:** Computed `AVG(total_amount)`, documenting how standard SQL aggregates drop `NULL`s.
- **Single-Row Extremes:** Extracted `MAX` and `MIN` metrics in a single result row for dashboard KPIs.
- **Total Revenue Summation:** Computed total sales with `SUM(total_amount) WHERE total_amount IS NOT NULL`.

### [Session 8: GROUP BY + HAVING](Session%208/)
- **Per-Area Aggregation (`tiffin_orders`):** Summarized 8 delivery areas with `orders` (`COUNT`), `revenue_inr` (`SUM(quantity * price_inr)`), and `avg_rating` sorted descending.
- **Multi-Column Grouping:** Grouped by `(area, meal_type)` to compute `orders`, `total_quantity`, and 1-decimal `avg_delivery_minutes` (29 rows $\le 32$).
- **Group Filtering with `HAVING`:** Identified high-volume, slow-delivery areas (`COUNT(*) >= 30 AND AVG(delivery_minutes) > 40` -> `Bopal`, `SG Highway`, `Prahlad Nagar`).
- **February 2026 Report (`february_area_report`):** Combined `WHERE` (pre-group February 2026 filter) with `HAVING SUM(quantity * price_inr) > 5000` (post-group aggregate filter).

### [Session 9: JOINS - Part 1](Session%209/)
- **College Fest Seed (`make_fest_seed.py` -> `fest_seed.sql`):** Deterministic generator (`random.seed(42)`) seeding 60 students (25 with `referred_by < student_id`), 8 events, and 200 unique registrations (students 1–50, events 1–6) into `fest_db`.
- **Multi-Table `INNER JOIN`:** Joined `registrations r`, `students s`, and `events e` for all 200 registrations.
- **`LEFT JOIN` Anti-Join (No Subquery):** Identified the 10 unregistered students (IDs 51–60) via `WHERE r.reg_id IS NULL`.
- **`RIGHT JOIN` Anti-Join:** Identified the 2 unregistered events (IDs 7 and 8) via `RIGHT JOIN events e ... WHERE r.reg_id IS NULL`.

### [Session 10: JOINS - Part 2](Session%2010/)
- **`SELF JOIN` on `students`:** Joined `students s` to `students ref` on `s.referred_by = ref.student_id` (25 rows matching non-NULL `referred_by` count).
- **Multiple Join with Optional Referrer:** Joined `registrations`, `students`, `events`, and `LEFT JOIN students ref` for all 200 registrations while retaining unreferred students.
- **Duplicate Registration Detection:** Inserted 5 duplicate registrations (`reg_id` 201–205) and isolated all 5 repeated pairs (`times_registered = 2`) via `GROUP BY ... HAVING COUNT(*) > 1`.
- **Portable `FULL JOIN` (`UNION`):** Combined `LEFT JOIN` and `RIGHT JOIN` via `UNION` (MySQL, PostgreSQL & SQLite 3.39+ compatible) returning 215 rows (205 registrations + 10 unregistered students).

### [Session 11: Subqueries](Session%2011/)
- **Housing Society Seed (`make_society_seed.py` -> `society_seed.sql`):** Deterministic generator (`random.seed(42)`) seeding 50 flats (towers A–D, 1–3 BHK) and 600 monthly meter readings across 2025 (`units_kwh` 40–600 scaling by BHK, `bill_inr = units_kwh * 7.5`) into `society_db`.
- **Scalar `WHERE` Subquery:** Returned 281 readings above the overall average (`292.725` kWh).
- **Nested `IN` + `HAVING` Subquery:** Isolated the 25 flats whose yearly bill exceeds the average yearly bill per flat (`26,345.25` INR).
- **Correlated `SELECT` Subquery:** Computed each flat's yearly `total_units`, verifying all 50 values sum to `175,635` (matching `SUM(units_kwh)`).

### [Session 12: CTE (WITH Clause)](Session%2012/)
- **Single CTE (`flat_totals`):** Filtered flats whose yearly bill exceeds average `total_bill`, returning the exact 25 flats from Session 11.
- **Multiple CTEs (`tower_totals`, `grand_total`):** Joined per-tower totals with `CROSS JOIN grand_total` to compute 1-decimal `share_pct` across towers A–D (summing to `100.0%`).
- **Recursive CTE (`WITH RECURSIVE months`):** Generated months `1`–`12` (`WHERE m < 12`) and joined to `meter_readings` for all 12 monthly totals.
- **CTE Report (`society_cte_report.sql`):** Combined `flat_totals` and `tower_totals` CTEs (no window functions) to return the top 5 flats by share of their own tower's units.

### [Session 13: Window Functions - Part 1](Session%2013/)
- **Auto-Rickshaw Trips Seed (`make_auto_seed.py` -> `auto_seed.sql`):** Deterministic generator (`random.seed(42)`) seeding 30 drivers (`Driver_01`–`Driver_30` split `8, 8, 7, 7` across Ahmedabad, Surat, Vadodara, Rajkot) and 900 trips (`2026-01-01`–`2026-03-31`, `distance_km` 1–25, `fare_inr = 30 + 14 * distance_km`) into `auto_db`.
- **Window Aggregate (`AVG(fare_inr) OVER ()`):** Compared the 20 most expensive trips against the all-900 average (`215.03` INR).
- **Ranking Comparison (`ROW_NUMBER`, `RANK`, `DENSE_RANK`):** Listed the 15 longest trips showing sequential `row_num` (tie-broken by `trip_id`) alongside tied `rnk` and `dense_rnk`.
- **Partitioned Top-N (`PARTITION BY city`):** Ranked drivers within each city using two CTEs and filtered `city_rank <= 3` to return 12 rows (4 cities × 3 drivers).

### [Session 14: Window Functions - Part 2](Session%2014/)
- **`LAG()` Day-over-Day Change:** Computed `prev_day_fare` and `change_inr` across the first 15 days from the `daily` CTE (day 1 = `NULL`).
- **`LEAD()` Drop-Day Filter:** Identified all **18** days where `next_day_fare < 0.85 * total_fare_inr`.
- **Running Total (`SUM(total_fare_inr) OVER`):** Accumulated daily fares over all 90 days, matching `SELECT SUM(fare_inr) FROM trips` (`193,530` INR).
- **Combined 90-Row Daily Report:** Included `prev_day_fare`, `next_day_fare`, `cumulative_fare_inr`, and a 7-day moving average `ma7_fare_inr` (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`).

### [Session 15: SQL + Python Integration](Session%2015/)
- **UPI Database (`sql_python_upi.ipynb` -> `upi_payments.db`):** Built `payments` and inserted 2,000 rows (`random.seed(42)`) via `executemany` with `?` placeholders (398 flagged above `20,000` INR).
- **Parameterised Lookup (`get_payments`):** Used `cursor.execute(sql, params)` without f-strings or concatenation (`('Fuel', 5000)` -> 297, `('Groceries', 10000)` -> 227, `('Bills', 20000)` -> 80).
- **Pandas vs SQL Validation:** Compared `groupby` totals on `SUCCESS` payments against `summary_sql` using `np.allclose` (`True`).
- **Daily CSV Reports (`daily_report`):** Exported parameterised summaries (`upi_report_2026-02-05.csv`, `upi_report_2026-02-14.csv`, `upi_report_2026-02-28.csv`) and closed the connection.

### [Session 16: SQL Project – Sales Analysis](Session%2016/)
- **Synthetic Recharge CSVs (`np.random.seed(42)`):** Generated `plans.csv` (6 plans: `99`–`2999` INR), `customers.csv` (150 customers `C001`–`C150`), and `sales.csv` (1,500 H1 2026 recharges across `App`, `Retail`, `Wallet`).
- **Database ETL (`recharge.db`):** Loaded all three CSVs via `sqlite3` `executemany` and verified counts (`6`, `150`, `1500`).
- **Monthly Channel Revenue:** Exported **18 rows** (`2026-01`–`2026-06` × 3 channels) to `monthly_channel_revenue.csv`.
- **Dashboard CSV Pack:** Generated `top_customers.csv` (top 10), `plan_report.csv` (6 plans with `share_pct`), and `kpi_summary.csv` (`640,580` INR revenue, `1,500` recharges, `150` active customers, `427.05` INR avg).

### [Session 17: SQL Project – HR Analysis](Session%2017/)
- **NBFC Seed (`make_hr_seed.py` -> `hr_seed.sql`):** Deterministic generator (`random.seed(42)`) seeding 5 departments, 120 employees (24 per dept, salaries rounded to 500 across 4 bands), and 240 performance reviews (2024 & 2025) into `nbfc_hr`.
- **Department Payroll Summary:** Reported headcount (24), whole-rupee average, min, max, and total salary bill per department (`dept_name`).
- **Top 3 Paid per Department (`DENSE_RANK`):** Ranked employees within each department and filtered ranks `1`–`3` (15 rows).
- **Compensation-Performance Insight:** Flagged **8** employees earning `> 1.3x` department average with 2025 ratings `<= 2`.

### [Session 18: Interview Questions + Final Revision](Session%2018/)
- **Gym Seed (`make_gym_seed.py` -> `gym_seed.sql`):** Deterministic generator (`random.seed(42)`) seeding 4 plans, 300 members (5 shared-email pairs, members 261–300 never visiting), and 20,000 visits in 1,000-row batches into `gym_db`.
- **Classic Interview Answers:** Returned **40** non-visiting members (`LEFT JOIN`), second-highest fee `3900` (`MAX` subquery without `LIMIT`/`OFFSET`), and **5** shared emails (`HAVING COUNT(*) > 1`).
- **Window Interview Answer (`DENSE_RANK`):** Ranked top 3 visitors per plan (`13` rows due to a rank-3 tie on Plan 1).
- **Index Optimization (`EXPLAIN`):** Demonstrated full-table `SCAN visits` switching to indexed `SEARCH visits USING INDEX idx_visits_member_id` after `CREATE INDEX` and `ANALYZE`.

---

## Getting Started & Execution

### Prerequisites
- Python 3.10+ (SQLite 3 is built-in)
- Optional: MySQL Community Server 8.0+ / MySQL Workbench

### Running Any Session
```bash
python "Session 1/session_1.py"
python "Session 2/session_2.py"
python "Session 3/session_3.py"
python "Session 4/session_4.py"
python "Session 5/session_5.py"
python "Session 6/session_6.py"
python "Session 7/session_7.py"
python "Session 8/session_8.py"
python "Session 9/session_9.py"
python "Session 10/session_10.py"
python "Session 11/session_11.py"
python "Session 12/session_12.py"
python "Session 13/session_13.py"
python "Session 14/session_14.py"
python "Session 15/session_15.py"
python "Session 16/session_16.py"
python "Session 17/session_17.py"
python "Session 18/session_18.py"
```
