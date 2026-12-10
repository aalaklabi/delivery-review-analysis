PRAGMA foreign_keys = ON;

CREATE TABLE marketplace_order (
    order_id INTEGER PRIMARY KEY,
    promised_date TEXT NOT NULL,
    delivered_date TEXT
);

CREATE TABLE review (
    review_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES marketplace_order (order_id),
    reviewed_at TEXT NOT NULL,
    score INTEGER NOT NULL CHECK (score BETWEEN 1 AND 5)
);

INSERT INTO marketplace_order VALUES
    (101, '2025-01-08', '2025-01-08'),
    (102, '2025-01-08', '2025-01-07'),
    (103, '2025-01-08', '2025-01-10'),
    (104, '2025-01-08', '2025-01-09'),
    (105, '2025-01-08', NULL),
    (106, '2025-01-08', '2025-01-08');

INSERT INTO review VALUES
    (1, 101, '2025-01-09 09:00:00', 3),
    (2, 101, '2025-01-10 09:00:00', 5),
    (3, 102, '2025-01-09 09:00:00', 4),
    (4, 103, '2025-01-11 09:00:00', 5),
    (5, 103, '2025-01-11 09:00:00', 1),
    (6, 104, '2025-01-10 09:00:00', 3),
    (7, 105, '2025-01-10 09:00:00', 1);

CREATE VIEW delivered_reviewed AS
WITH ranked_review AS (
    SELECT order_id, score,
           ROW_NUMBER() OVER (
               PARTITION BY order_id ORDER BY reviewed_at DESC, review_id DESC
           ) AS review_rank
    FROM review
)
SELECT orders.order_id, reviews.score,
       CASE WHEN JULIANDAY(orders.delivered_date) - JULIANDAY(orders.promised_date) >= 1
            THEN 'Late' ELSE 'On time' END AS delivery_group
FROM marketplace_order AS orders
JOIN ranked_review AS reviews ON reviews.order_id = orders.order_id AND reviews.review_rank = 1
WHERE orders.delivered_date IS NOT NULL;

CREATE VIEW delivery_review_summary AS
SELECT delivery_group,
       COUNT(*) AS orders,
       ROUND(AVG(score), 2) AS average_score,
       ROUND(100.0 * AVG(CASE WHEN score <= 2 THEN 1.0 ELSE 0.0 END), 2) AS low_score_pct
FROM delivered_reviewed
GROUP BY delivery_group;
