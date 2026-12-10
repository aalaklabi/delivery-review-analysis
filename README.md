# Delivery Performance and Customer Satisfaction

**Operations analytics · Power BI, DAX, SQL · January 2017 to August 2018**

How do customer reviews differ when marketplace orders arrive after their promised delivery date? The study uses order, review, and state data from the public Olist marketplace sample.

[Website case study](https://aalaklabi.com/en/work/delivery-reviews/) · [Interactive dashboard](https://aalaklabi.com/dashboards/delivery-reviews/)

![Published Power BI web dashboard for delivery performance and customer reviews](assets/dashboard.jpg)

## Results and KPI definitions

The reproducible cohort contains **95,560 delivered and reviewed orders** out of **99,092** purchase records in the date window. **6,378** arrived late and **12,228** received a score of 1 or 2. The mean review score is **4.1563 / 5**.

| KPI | Definition |
| --- | --- |
| Eligible orders | Purchase in scope, delivered status, recorded delivery date and a review |
| Late order | Actual delivery date at least one calendar day after the promised date |
| Late rate | Late orders ÷ eligible orders |
| Mean review score | Sum of retained scores ÷ eligible orders |
| Low score rate | Retained scores of 1 or 2 ÷ eligible orders |

## Model and methods

The fact grain is one order. Select the latest review answer timestamp within the order, resolving ties by review ID, then join the customer lookup by customer ID to obtain state. Calendar-day comparison treats delivery at any time on the promised day as on time.

~~~mermaid
flowchart LR
  A[Order timeline] --> D[Delivered and reviewed cohort]
  B[Latest review per order] --> D
  C[Customer state] --> D
  D --> E[Date cohorts and review metrics]
~~~

[Data dictionary](DATA.md) · [V1 synthetic SQL companion](analysis.sql)

## Reproduce

Get the three original files from the [Olist repository](https://github.com/olist/work-at-olist-data/tree/d9e49802f3e92d09ee94ab9ccc5e457f207a8959/datasets). Put them together in a local directory.

~~~sh
python reproduce.py /path/to/olist-csv --by-state
~~~

The replay uses Python 3.10+. **python analyze.py** runs the separate V1 SQLite exercise.

The **3,532** exclusions lack an eligible delivery or review. Review scores support a descriptive association with late delivery. The project does not mirror source CSVs or emit review comments or identifiers. Olist’s repository has an MIT notice. The Kaggle distribution separately lists CC BY-NC-SA terms. [Repository source](https://github.com/olist/work-at-olist-data) · [Kaggle data card](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
