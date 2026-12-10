# Olist data dictionary and provenance

| File | Fields used | Grain |
| --- | --- | --- |
| olist_orders_dataset.csv | order_id, customer_id, order_status, order_purchase_timestamp, order_delivered_customer_date, order_estimated_delivery_date | One order |
| olist_order_reviews_dataset.csv | review_id, order_id, review_answer_timestamp, review_score (1–5) | Zero or more reviews per order |
| olist_customers_dataset.csv | customer_id, customer_state | One order-linked customer record |

The program reconciles the date-window audit, cohort exclusions, late calendar days, low ratings and summed ratings. Its optional state-level output contains aggregates. The legacy SQLite fixture is synthetic.

| Input | SHA-256 |
| --- | --- |
| Orders | 8df58ef3d2d7e9944010f7beecd9b75367f5588ec6e3c91cec19ae3345ef9ecf |
| Reviews | 012b61c7593e34f51fa614efdf802b9c7056ce6aae5307ddb93236e7cfc797d7 |
| Customers | c26c17f59f3027a6a0dbeb8f1fa373c38f3323ecc84f225a8f4820e5bb288df8 |
