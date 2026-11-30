-- ============================================================================
-- SQL for Data Science: Session 8 - GROUP BY + HAVING
-- File: tiffin_groups.sql
-- Table: tiffin_orders
-- Dialect: PostgreSQL & SQLite 3 compatible (standard ANSI SQL)
-- ============================================================================

-- ============================================================================
-- SETUP: Create and Populate 'tiffin_orders' Table (242 Orders across 8 Areas)
-- ============================================================================
DROP VIEW IF EXISTS february_area_report;
DROP TABLE IF EXISTS tiffin_orders;

CREATE TABLE tiffin_orders (
    order_id INTEGER PRIMARY KEY,
    area VARCHAR(100) NOT NULL,
    meal_type VARCHAR(30) NOT NULL,
    quantity INTEGER NOT NULL,
    price_inr DECIMAL(10, 2) NOT NULL,
    rating DECIMAL(3, 2) NOT NULL,
    delivery_minutes INTEGER NOT NULL,
    order_date DATE NOT NULL
);

INSERT INTO tiffin_orders (
    order_id, area, meal_type, quantity, price_inr, rating, delivery_minutes, order_date
) VALUES
    (1, 'SG Highway', 'Breakfast', 1, 120.00, 4.6, 43, '2026-02-08'),
    (2, 'SG Highway', 'Lunch', 1, 170.00, 4.5, 48, '2026-02-03'),
    (3, 'SG Highway', 'Snacks', 3, 130.00, 4.0, 41, '2026-02-07'),
    (4, 'SG Highway', 'Dinner', 1, 180.00, 4.4, 51, '2026-02-21'),
    (5, 'SG Highway', 'Breakfast', 3, 145.00, 4.2, 49, '2026-02-09'),
    (6, 'SG Highway', 'Lunch', 1, 180.00, 4.6, 45, '2026-02-09'),
    (7, 'SG Highway', 'Snacks', 1, 115.00, 4.8, 45, '2026-02-04'),
    (8, 'SG Highway', 'Dinner', 1, 205.00, 4.1, 45, '2026-02-20'),
    (9, 'SG Highway', 'Breakfast', 2, 120.00, 4.6, 48, '2026-02-04'),
    (10, 'SG Highway', 'Lunch', 2, 170.00, 4.4, 50, '2026-02-20'),
    (11, 'SG Highway', 'Snacks', 2, 115.00, 4.6, 40, '2026-02-22'),
    (12, 'SG Highway', 'Dinner', 1, 200.00, 4.8, 43, '2026-02-28'),
    (13, 'SG Highway', 'Breakfast', 1, 145.00, 4.2, 50, '2026-02-27'),
    (14, 'SG Highway', 'Lunch', 2, 180.00, 4.3, 43, '2026-02-22'),
    (15, 'SG Highway', 'Snacks', 2, 105.00, 4.5, 42, '2026-02-18'),
    (16, 'SG Highway', 'Dinner', 1, 190.00, 4.4, 44, '2026-02-21'),
    (17, 'SG Highway', 'Breakfast', 3, 130.00, 4.5, 40, '2026-02-08'),
    (18, 'SG Highway', 'Lunch', 1, 190.00, 4.3, 41, '2026-02-07'),
    (19, 'SG Highway', 'Snacks', 3, 125.00, 4.2, 47, '2026-02-13'),
    (20, 'SG Highway', 'Dinner', 2, 190.00, 4.2, 43, '2026-02-24'),
    (21, 'SG Highway', 'Breakfast', 3, 140.00, 4.6, 46, '2026-02-19'),
    (22, 'SG Highway', 'Lunch', 2, 190.00, 4.2, 42, '2026-02-17'),
    (23, 'SG Highway', 'Snacks', 2, 105.00, 4.6, 41, '2026-01-09'),
    (24, 'SG Highway', 'Dinner', 1, 205.00, 4.5, 46, '2026-03-13'),
    (25, 'SG Highway', 'Breakfast', 3, 145.00, 4.4, 48, '2026-01-05'),
    (26, 'SG Highway', 'Lunch', 1, 190.00, 4.6, 45, '2026-03-04'),
    (27, 'SG Highway', 'Snacks', 2, 130.00, 4.1, 40, '2026-01-28'),
    (28, 'SG Highway', 'Dinner', 2, 190.00, 4.4, 41, '2026-03-10'),
    (29, 'SG Highway', 'Breakfast', 3, 130.00, 4.1, 42, '2026-01-22'),
    (30, 'SG Highway', 'Lunch', 3, 170.00, 4.5, 47, '2026-03-01'),
    (31, 'SG Highway', 'Snacks', 1, 125.00, 4.7, 44, '2026-01-12'),
    (32, 'SG Highway', 'Dinner', 1, 190.00, 4.7, 41, '2026-03-03'),
    (33, 'SG Highway', 'Breakfast', 2, 120.00, 4.8, 48, '2026-01-29'),
    (34, 'SG Highway', 'Lunch', 1, 180.00, 4.5, 48, '2026-03-06'),
    (35, 'SG Highway', 'Snacks', 2, 130.00, 4.8, 48, '2026-01-29'),
    (36, 'SG Highway', 'Dinner', 1, 200.00, 4.3, 50, '2026-03-12'),
    (37, 'SG Highway', 'Breakfast', 2, 145.00, 4.1, 43, '2026-01-07'),
    (38, 'SG Highway', 'Lunch', 2, 170.00, 4.5, 43, '2026-03-19'),
    (39, 'Bopal', 'Breakfast', 1, 110.00, 4.0, 51, '2026-02-02'),
    (40, 'Bopal', 'Lunch', 1, 160.00, 4.6, 46, '2026-02-03'),
    (41, 'Bopal', 'Snacks', 3, 105.00, 4.1, 48, '2026-02-07'),
    (42, 'Bopal', 'Dinner', 3, 180.00, 4.5, 50, '2026-02-19'),
    (43, 'Bopal', 'Breakfast', 2, 120.00, 4.5, 47, '2026-02-07'),
    (44, 'Bopal', 'Lunch', 1, 160.00, 4.4, 46, '2026-02-14'),
    (45, 'Bopal', 'Snacks', 2, 120.00, 4.6, 41, '2026-02-22'),
    (46, 'Bopal', 'Dinner', 1, 170.00, 4.2, 46, '2026-02-26'),
    (47, 'Bopal', 'Breakfast', 1, 120.00, 4.1, 49, '2026-02-15'),
    (48, 'Bopal', 'Lunch', 1, 185.00, 4.0, 48, '2026-02-08'),
    (49, 'Bopal', 'Snacks', 1, 120.00, 4.5, 49, '2026-02-04'),
    (50, 'Bopal', 'Dinner', 1, 170.00, 4.7, 44, '2026-02-06'),
    (51, 'Bopal', 'Breakfast', 2, 135.00, 4.3, 47, '2026-02-02'),
    (52, 'Bopal', 'Lunch', 1, 185.00, 3.9, 47, '2026-02-09'),
    (53, 'Bopal', 'Snacks', 2, 115.00, 4.2, 52, '2026-02-26'),
    (54, 'Bopal', 'Dinner', 3, 195.00, 4.0, 45, '2026-02-07'),
    (55, 'Bopal', 'Breakfast', 1, 110.00, 4.5, 41, '2026-02-02'),
    (56, 'Bopal', 'Lunch', 3, 185.00, 4.3, 49, '2026-02-06'),
    (57, 'Bopal', 'Snacks', 1, 95.00, 4.6, 42, '2026-02-20'),
    (58, 'Bopal', 'Dinner', 1, 180.00, 4.2, 50, '2026-02-08'),
    (59, 'Bopal', 'Breakfast', 3, 110.00, 4.4, 47, '2026-02-22'),
    (60, 'Bopal', 'Lunch', 3, 180.00, 4.6, 44, '2026-02-22'),
    (61, 'Bopal', 'Snacks', 2, 105.00, 4.1, 43, '2026-02-22'),
    (62, 'Bopal', 'Dinner', 2, 195.00, 4.2, 42, '2026-02-01'),
    (63, 'Bopal', 'Breakfast', 2, 110.00, 4.0, 44, '2026-01-21'),
    (64, 'Bopal', 'Lunch', 2, 170.00, 4.6, 42, '2026-03-08'),
    (65, 'Bopal', 'Snacks', 2, 115.00, 4.0, 49, '2026-01-27'),
    (66, 'Bopal', 'Dinner', 2, 170.00, 4.4, 49, '2026-03-10'),
    (67, 'Bopal', 'Breakfast', 1, 120.00, 4.1, 42, '2026-01-28'),
    (68, 'Bopal', 'Lunch', 3, 170.00, 4.1, 50, '2026-03-07'),
    (69, 'Bopal', 'Snacks', 2, 105.00, 4.4, 45, '2026-01-21'),
    (70, 'Bopal', 'Dinner', 2, 190.00, 4.6, 41, '2026-03-03'),
    (71, 'Bopal', 'Breakfast', 2, 130.00, 3.9, 46, '2026-01-29'),
    (72, 'Bopal', 'Lunch', 1, 180.00, 4.0, 48, '2026-03-18'),
    (73, 'Bopal', 'Snacks', 2, 95.00, 4.0, 52, '2026-01-09'),
    (74, 'Bopal', 'Dinner', 3, 170.00, 4.6, 50, '2026-03-18'),
    (75, 'Satellite', 'Breakfast', 1, 140.00, 4.3, 34, '2026-02-12'),
    (76, 'Satellite', 'Lunch', 1, 185.00, 4.4, 33, '2026-02-22'),
    (77, 'Satellite', 'Snacks', 1, 120.00, 4.8, 36, '2026-02-20'),
    (78, 'Satellite', 'Dinner', 1, 185.00, 4.9, 32, '2026-02-14'),
    (79, 'Satellite', 'Breakfast', 1, 125.00, 4.8, 35, '2026-02-26'),
    (80, 'Satellite', 'Lunch', 2, 175.00, 4.4, 41, '2026-02-04'),
    (81, 'Satellite', 'Snacks', 2, 100.00, 4.9, 33, '2026-02-07'),
    (82, 'Satellite', 'Dinner', 2, 195.00, 4.4, 33, '2026-02-08'),
    (83, 'Satellite', 'Breakfast', 1, 125.00, 4.5, 34, '2026-02-28'),
    (84, 'Satellite', 'Lunch', 1, 185.00, 4.5, 38, '2026-02-13'),
    (85, 'Satellite', 'Snacks', 3, 120.00, 5.0, 31, '2026-02-09'),
    (86, 'Satellite', 'Dinner', 1, 195.00, 4.2, 39, '2026-02-14'),
    (87, 'Satellite', 'Breakfast', 2, 135.00, 4.5, 38, '2026-02-04'),
    (88, 'Satellite', 'Lunch', 2, 175.00, 4.4, 41, '2026-02-14'),
    (89, 'Satellite', 'Snacks', 1, 110.00, 4.5, 31, '2026-02-22'),
    (90, 'Satellite', 'Dinner', 2, 195.00, 4.7, 31, '2026-02-24'),
    (91, 'Satellite', 'Breakfast', 2, 135.00, 4.7, 35, '2026-02-13'),
    (92, 'Satellite', 'Lunch', 2, 175.00, 4.4, 40, '2026-02-13'),
    (93, 'Satellite', 'Snacks', 1, 120.00, 4.5, 30, '2026-02-10'),
    (94, 'Satellite', 'Dinner', 2, 185.00, 4.5, 39, '2026-02-20'),
    (95, 'Satellite', 'Breakfast', 2, 140.00, 4.6, 40, '2026-02-07'),
    (96, 'Satellite', 'Lunch', 3, 190.00, 4.8, 41, '2026-02-06'),
    (97, 'Satellite', 'Snacks', 1, 120.00, 4.6, 40, '2026-01-24'),
    (98, 'Satellite', 'Dinner', 2, 175.00, 4.9, 33, '2026-03-10'),
    (99, 'Satellite', 'Breakfast', 1, 125.00, 4.3, 30, '2026-01-12'),
    (100, 'Satellite', 'Lunch', 2, 165.00, 4.6, 40, '2026-03-19'),
    (101, 'Satellite', 'Snacks', 1, 125.00, 4.6, 33, '2026-01-09'),
    (102, 'Satellite', 'Dinner', 1, 175.00, 4.8, 33, '2026-03-06'),
    (103, 'Satellite', 'Breakfast', 3, 140.00, 4.2, 33, '2026-01-08'),
    (104, 'Satellite', 'Lunch', 2, 175.00, 4.8, 40, '2026-03-17'),
    (105, 'Satellite', 'Snacks', 3, 120.00, 5.0, 37, '2026-01-24'),
    (106, 'Satellite', 'Dinner', 3, 200.00, 4.9, 38, '2026-03-15'),
    (107, 'Satellite', 'Breakfast', 1, 140.00, 4.6, 33, '2026-01-31'),
    (108, 'Satellite', 'Lunch', 2, 190.00, 4.7, 34, '2026-03-15'),
    (109, 'Prahlad Nagar', 'Breakfast', 1, 145.00, 4.3, 42, '2026-02-11'),
    (110, 'Prahlad Nagar', 'Lunch', 3, 175.00, 4.2, 40, '2026-02-13'),
    (111, 'Prahlad Nagar', 'Snacks', 1, 120.00, 4.2, 43, '2026-02-11'),
    (112, 'Prahlad Nagar', 'Dinner', 3, 210.00, 4.4, 40, '2026-02-27'),
    (113, 'Prahlad Nagar', 'Breakfast', 2, 150.00, 4.8, 46, '2026-02-23'),
    (114, 'Prahlad Nagar', 'Lunch', 1, 200.00, 4.5, 42, '2026-02-10'),
    (115, 'Prahlad Nagar', 'Snacks', 2, 135.00, 4.5, 48, '2026-02-18'),
    (116, 'Prahlad Nagar', 'Dinner', 3, 195.00, 4.5, 41, '2026-02-14'),
    (117, 'Prahlad Nagar', 'Breakfast', 2, 125.00, 4.4, 47, '2026-02-22'),
    (118, 'Prahlad Nagar', 'Lunch', 2, 185.00, 4.8, 39, '2026-02-20'),
    (119, 'Prahlad Nagar', 'Snacks', 3, 110.00, 4.8, 46, '2026-02-19'),
    (120, 'Prahlad Nagar', 'Dinner', 1, 185.00, 4.6, 39, '2026-02-28'),
    (121, 'Prahlad Nagar', 'Breakfast', 2, 135.00, 4.1, 43, '2026-02-11'),
    (122, 'Prahlad Nagar', 'Lunch', 1, 200.00, 4.4, 43, '2026-02-09'),
    (123, 'Prahlad Nagar', 'Snacks', 2, 130.00, 4.8, 44, '2026-02-01'),
    (124, 'Prahlad Nagar', 'Dinner', 3, 185.00, 4.9, 42, '2026-02-08'),
    (125, 'Prahlad Nagar', 'Breakfast', 1, 125.00, 4.7, 40, '2026-02-07'),
    (126, 'Prahlad Nagar', 'Lunch', 1, 185.00, 4.3, 44, '2026-02-22'),
    (127, 'Prahlad Nagar', 'Snacks', 1, 120.00, 4.5, 41, '2026-01-29'),
    (128, 'Prahlad Nagar', 'Dinner', 2, 195.00, 4.6, 48, '2026-03-04'),
    (129, 'Prahlad Nagar', 'Breakfast', 1, 145.00, 4.2, 37, '2026-01-14'),
    (130, 'Prahlad Nagar', 'Lunch', 3, 200.00, 4.4, 48, '2026-03-07'),
    (131, 'Prahlad Nagar', 'Snacks', 1, 120.00, 4.2, 41, '2026-01-26'),
    (132, 'Prahlad Nagar', 'Dinner', 3, 185.00, 4.7, 46, '2026-03-02'),
    (133, 'Prahlad Nagar', 'Breakfast', 2, 150.00, 4.6, 38, '2026-01-21'),
    (134, 'Prahlad Nagar', 'Lunch', 2, 175.00, 4.8, 44, '2026-03-04'),
    (135, 'Prahlad Nagar', 'Snacks', 2, 130.00, 4.6, 44, '2026-01-27'),
    (136, 'Prahlad Nagar', 'Dinner', 1, 210.00, 4.2, 45, '2026-03-09'),
    (137, 'Prahlad Nagar', 'Breakfast', 3, 150.00, 4.5, 48, '2026-01-23'),
    (138, 'Prahlad Nagar', 'Lunch', 2, 195.00, 4.8, 38, '2026-03-09'),
    (139, 'Prahlad Nagar', 'Snacks', 2, 120.00, 4.7, 46, '2026-01-24'),
    (140, 'Prahlad Nagar', 'Dinner', 2, 205.00, 4.1, 42, '2026-03-06'),
    (141, 'Navrangpura', 'Breakfast', 2, 90.00, 4.3, 32, '2026-02-11'),
    (142, 'Navrangpura', 'Lunch', 2, 150.00, 4.4, 36, '2026-02-07'),
    (143, 'Navrangpura', 'Snacks', 1, 75.00, 4.6, 35, '2026-02-18'),
    (144, 'Navrangpura', 'Dinner', 1, 165.00, 4.5, 35, '2026-02-15'),
    (145, 'Navrangpura', 'Breakfast', 1, 80.00, 4.2, 34, '2026-02-23'),
    (146, 'Navrangpura', 'Lunch', 1, 150.00, 4.5, 33, '2026-02-16'),
    (147, 'Navrangpura', 'Snacks', 3, 85.00, 4.3, 39, '2026-02-18'),
    (148, 'Navrangpura', 'Dinner', 2, 160.00, 4.6, 32, '2026-02-10'),
    (149, 'Navrangpura', 'Breakfast', 2, 90.00, 4.1, 31, '2026-02-11'),
    (150, 'Navrangpura', 'Lunch', 1, 140.00, 4.2, 39, '2026-02-16'),
    (151, 'Navrangpura', 'Snacks', 2, 85.00, 4.8, 31, '2026-02-10'),
    (152, 'Navrangpura', 'Dinner', 1, 160.00, 4.1, 28, '2026-02-23'),
    (153, 'Navrangpura', 'Breakfast', 3, 90.00, 4.2, 28, '2026-01-22'),
    (154, 'Navrangpura', 'Lunch', 2, 140.00, 4.5, 35, '2026-03-04'),
    (155, 'Navrangpura', 'Snacks', 1, 85.00, 4.4, 35, '2026-01-15'),
    (156, 'Navrangpura', 'Dinner', 1, 140.00, 4.2, 35, '2026-03-04'),
    (157, 'Navrangpura', 'Breakfast', 1, 105.00, 4.4, 37, '2026-01-25'),
    (158, 'Navrangpura', 'Lunch', 1, 140.00, 4.1, 37, '2026-03-10'),
    (159, 'Navrangpura', 'Snacks', 1, 75.00, 4.1, 34, '2026-01-24'),
    (160, 'Navrangpura', 'Dinner', 3, 150.00, 4.6, 34, '2026-03-15'),
    (161, 'Navrangpura', 'Breakfast', 2, 100.00, 4.7, 34, '2026-01-14'),
    (162, 'Navrangpura', 'Lunch', 3, 130.00, 4.5, 39, '2026-03-04'),
    (163, 'Navrangpura', 'Snacks', 1, 75.00, 4.2, 29, '2026-01-10'),
    (164, 'Navrangpura', 'Dinner', 1, 150.00, 4.4, 30, '2026-03-01'),
    (165, 'Navrangpura', 'Breakfast', 2, 105.00, 4.6, 35, '2026-01-14'),
    (166, 'Navrangpura', 'Lunch', 1, 140.00, 4.2, 32, '2026-03-15'),
    (167, 'Navrangpura', 'Snacks', 1, 75.00, 4.7, 38, '2026-01-23'),
    (168, 'Navrangpura', 'Dinner', 1, 165.00, 4.1, 31, '2026-03-05'),
    (169, 'Navrangpura', 'Breakfast', 2, 90.00, 4.1, 30, '2026-01-30'),
    (170, 'Navrangpura', 'Lunch', 2, 150.00, 4.4, 35, '2026-03-10'),
    (171, 'Vastrapur', 'Breakfast', 2, 105.00, 4.2, 45, '2026-02-15'),
    (172, 'Vastrapur', 'Lunch', 1, 135.00, 4.5, 49, '2026-02-11'),
    (173, 'Vastrapur', 'Dinner', 3, 165.00, 3.8, 41, '2026-02-22'),
    (174, 'Vastrapur', 'Breakfast', 3, 85.00, 4.6, 48, '2026-02-27'),
    (175, 'Vastrapur', 'Lunch', 2, 135.00, 4.4, 40, '2026-02-16'),
    (176, 'Vastrapur', 'Dinner', 3, 170.00, 4.5, 40, '2026-02-19'),
    (177, 'Vastrapur', 'Breakfast', 2, 110.00, 4.6, 45, '2026-02-12'),
    (178, 'Vastrapur', 'Lunch', 2, 155.00, 4.1, 39, '2026-02-28'),
    (179, 'Vastrapur', 'Dinner', 1, 165.00, 4.1, 45, '2026-02-10'),
    (180, 'Vastrapur', 'Breakfast', 2, 85.00, 4.2, 43, '2026-03-09'),
    (181, 'Vastrapur', 'Lunch', 2, 135.00, 4.6, 44, '2026-01-21'),
    (182, 'Vastrapur', 'Dinner', 1, 170.00, 4.1, 41, '2026-03-17'),
    (183, 'Vastrapur', 'Breakfast', 2, 110.00, 4.3, 38, '2026-01-11'),
    (184, 'Vastrapur', 'Lunch', 2, 145.00, 4.5, 45, '2026-03-16'),
    (185, 'Vastrapur', 'Dinner', 1, 145.00, 4.6, 47, '2026-01-30'),
    (186, 'Vastrapur', 'Breakfast', 1, 95.00, 4.0, 38, '2026-03-18'),
    (187, 'Vastrapur', 'Lunch', 2, 135.00, 4.0, 39, '2026-01-19'),
    (188, 'Vastrapur', 'Dinner', 1, 155.00, 4.2, 49, '2026-03-10'),
    (189, 'Vastrapur', 'Breakfast', 3, 105.00, 4.1, 45, '2026-01-20'),
    (190, 'Vastrapur', 'Lunch', 1, 160.00, 4.2, 44, '2026-03-07'),
    (191, 'Vastrapur', 'Dinner', 3, 155.00, 4.5, 42, '2026-01-29'),
    (192, 'Vastrapur', 'Breakfast', 2, 105.00, 4.5, 46, '2026-03-09'),
    (193, 'Vastrapur', 'Lunch', 1, 155.00, 4.4, 47, '2026-01-23'),
    (194, 'Vastrapur', 'Dinner', 2, 155.00, 4.2, 45, '2026-03-12'),
    (195, 'Vastrapur', 'Breakfast', 2, 110.00, 4.2, 43, '2026-01-11'),
    (196, 'Vastrapur', 'Lunch', 1, 160.00, 4.0, 44, '2026-03-02'),
    (197, 'CG Road', 'Lunch', 2, 165.00, 4.5, 32, '2026-02-13'),
    (198, 'CG Road', 'Snacks', 1, 100.00, 4.7, 28, '2026-02-17'),
    (199, 'CG Road', 'Dinner', 3, 170.00, 4.6, 33, '2026-02-04'),
    (200, 'CG Road', 'Lunch', 3, 165.00, 3.9, 28, '2026-02-14'),
    (201, 'CG Road', 'Snacks', 1, 75.00, 4.3, 30, '2026-02-11'),
    (202, 'CG Road', 'Dinner', 3, 175.00, 4.4, 31, '2026-02-28'),
    (203, 'CG Road', 'Lunch', 3, 165.00, 4.7, 36, '2026-02-23'),
    (204, 'CG Road', 'Snacks', 2, 75.00, 4.4, 29, '2026-02-21'),
    (205, 'CG Road', 'Dinner', 2, 160.00, 4.5, 32, '2026-01-08'),
    (206, 'CG Road', 'Lunch', 1, 165.00, 4.0, 30, '2026-03-01'),
    (207, 'CG Road', 'Snacks', 1, 95.00, 4.5, 30, '2026-01-16'),
    (208, 'CG Road', 'Dinner', 2, 175.00, 4.0, 34, '2026-03-14'),
    (209, 'CG Road', 'Lunch', 3, 150.00, 4.0, 27, '2026-01-24'),
    (210, 'CG Road', 'Snacks', 2, 85.00, 4.3, 35, '2026-03-05'),
    (211, 'CG Road', 'Dinner', 1, 175.00, 4.4, 33, '2026-01-13'),
    (212, 'CG Road', 'Lunch', 1, 165.00, 4.6, 36, '2026-03-18'),
    (213, 'CG Road', 'Snacks', 1, 75.00, 4.3, 31, '2026-01-23'),
    (214, 'CG Road', 'Dinner', 2, 175.00, 4.5, 33, '2026-03-10'),
    (215, 'CG Road', 'Lunch', 1, 165.00, 4.6, 27, '2026-01-12'),
    (216, 'CG Road', 'Snacks', 2, 95.00, 4.4, 37, '2026-03-10'),
    (217, 'CG Road', 'Dinner', 1, 175.00, 4.1, 35, '2026-01-26'),
    (218, 'CG Road', 'Lunch', 1, 165.00, 4.6, 30, '2026-03-08'),
    (219, 'CG Road', 'Snacks', 3, 95.00, 4.1, 29, '2026-01-24'),
    (220, 'CG Road', 'Dinner', 2, 160.00, 4.4, 36, '2026-03-02'),
    (221, 'Maninagar', 'Breakfast', 2, 100.00, 3.7, 38, '2026-02-24'),
    (222, 'Maninagar', 'Lunch', 1, 125.00, 4.4, 38, '2026-02-24'),
    (223, 'Maninagar', 'Dinner', 2, 145.00, 3.9, 41, '2026-02-12'),
    (224, 'Maninagar', 'Breakfast', 3, 95.00, 4.4, 37, '2026-02-27'),
    (225, 'Maninagar', 'Lunch', 2, 145.00, 4.3, 38, '2026-02-26'),
    (226, 'Maninagar', 'Dinner', 1, 160.00, 4.5, 35, '2026-02-25'),
    (227, 'Maninagar', 'Breakfast', 1, 100.00, 4.5, 41, '2026-02-12'),
    (228, 'Maninagar', 'Lunch', 1, 150.00, 3.7, 41, '2026-02-04'),
    (229, 'Maninagar', 'Dinner', 2, 155.00, 4.2, 43, '2026-01-13'),
    (230, 'Maninagar', 'Breakfast', 3, 100.00, 4.4, 38, '2026-03-04'),
    (231, 'Maninagar', 'Lunch', 1, 150.00, 3.7, 41, '2026-01-15'),
    (232, 'Maninagar', 'Dinner', 3, 145.00, 4.2, 43, '2026-03-15'),
    (233, 'Maninagar', 'Breakfast', 2, 100.00, 3.8, 33, '2026-01-06'),
    (234, 'Maninagar', 'Lunch', 2, 150.00, 3.8, 36, '2026-03-18'),
    (235, 'Maninagar', 'Dinner', 1, 160.00, 4.1, 43, '2026-01-28'),
    (236, 'Maninagar', 'Breakfast', 3, 100.00, 4.2, 44, '2026-03-05'),
    (237, 'Maninagar', 'Lunch', 2, 125.00, 4.4, 42, '2026-01-18'),
    (238, 'Maninagar', 'Dinner', 2, 135.00, 4.3, 36, '2026-03-15'),
    (239, 'Maninagar', 'Breakfast', 2, 85.00, 4.4, 34, '2026-01-26'),
    (240, 'Maninagar', 'Lunch', 2, 145.00, 3.7, 37, '2026-03-07'),
    (241, 'Maninagar', 'Dinner', 1, 160.00, 3.8, 36, '2026-01-25'),
    (242, 'Maninagar', 'Breakfast', 3, 75.00, 3.7, 38, '2026-03-08');

-- ============================================================================
-- TASK 1: Per-Area Orders, Revenue (INR), and Average Rating
-- Hint: Every non-aggregated column in SELECT must also be in GROUP BY,
--       or PostgreSQL will refuse the query.
-- Confirmed: Returns exactly 8 rows (one row per area).
-- ============================================================================
SELECT
    area,
    COUNT(*) AS orders,
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(rating), 2) AS avg_rating
FROM tiffin_orders
GROUP BY area
ORDER BY revenue_inr DESC;

-- ============================================================================
-- TASK 2: Group Orders by Area and Meal Type
-- Returns: area, meal_type, orders, total_quantity, avg_delivery_minutes (1 dec)
-- Sorted by: area ASC, meal_type ASC
-- Verified Row Count: 29 rows (at most 32)
-- ============================================================================
SELECT
    area,
    meal_type,
    COUNT(*) AS orders,
    SUM(quantity) AS total_quantity,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area, meal_type
ORDER BY area ASC, meal_type ASC;

-- ============================================================================
-- TASK 3: HAVING Query - High-Volume Areas with Slow Average Delivery
-- Thresholds tested:
--   Minimum orders         : COUNT(*) >= 30
--   Minimum avg delivery   : AVG(delivery_minutes) > 40
-- Result count: 3 areas (within required 2 to 5 range; no threshold change needed)
-- Final threshold values & matching area names:
--   Thresholds : orders >= 30 AND avg_delivery_minutes > 40
--   Areas (3)  : Bopal (36 orders, 46.4 min),
--                SG Highway (38 orders, 44.8 min),
--                Prahlad Nagar (32 orders, 43.0 min)
-- ============================================================================
SELECT
    area,
    COUNT(*) AS orders,
    ROUND(AVG(delivery_minutes), 1) AS avg_delivery_minutes
FROM tiffin_orders
GROUP BY area
HAVING COUNT(*) >= 30
   AND AVG(delivery_minutes) > 40
ORDER BY avg_delivery_minutes DESC, orders DESC;

-- ============================================================================
-- TASK 4: Report 'february_area_report' (February 2026 Orders Only)
-- Hint: WHERE filters rows before grouping; HAVING filters groups after the
--       aggregates are calculated.
-- Threshold used: HAVING SUM(quantity * price_inr) > 5000
-- Verified Result: 4 areas remain (within required 2 to 6 range):
--   Bopal (24 orders, 6210), SG Highway (22 orders, 5845),
--   Satellite (22 orders, 5640), Prahlad Nagar (18 orders, 5505)
-- ============================================================================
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
