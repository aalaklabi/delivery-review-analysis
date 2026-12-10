# Delivery & Review Analysis

An executable companion to the [delivery performance and customer satisfaction case study](https://aalaklabi.com/en/work/delivery-reviews/). The published Power BI study uses public Olist marketplace data.

## Business question

How do review scores differ between orders that meet their promised delivery date and orders that arrive at least one calendar day late?

## Analysis

```mermaid
flowchart LR
    A[Synthetic orders] --> C[Delivered and reviewed cohort]
    B[Synthetic reviews] --> D[Latest review per order]
    D --> C
    C --> E[On-time and late score summaries]
```

Keep the latest review for each order, breaking timestamp ties with the review ID. Compare actual and promised calendar dates for the delivered and reviewed cohort. Report the order count, average review score, and share of scores at or below two for each delivery group.

**Stack** · SQLite and Python 3 standard library for this companion. Power BI, DAX, and SQL for the published report.

## Run the example

```sh
python analyze.py
```

Use Python 3.9 or later. The script runs offline against the embedded synthetic fixture in an in-memory database.

| Delivery group | Orders | Average score / 5 | Scores of 1 or 2 |
| --- | ---: | ---: | ---: |
| On time | 2 | 4.50 | 0% |
| Late | 2 | 2.00 | 50% |

The table is the verified output of the **synthetic example**. See the [live report](https://aalaklabi.com/en/work/delivery-reviews/) for the Olist demonstration. The comparison describes association. Reviews do not identify the cause of a low score.
