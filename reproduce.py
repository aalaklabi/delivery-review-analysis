"""Recompute the delivery and review study from the Olist source CSVs."""

import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from pathlib import Path


def read_csv(folder, name):
    with (folder / f"olist_{name}_dataset.csv").open(encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle)


def summarize(folder):
    states = {r["customer_id"]: r["customer_state"] for r in read_csv(folder, "customers")}
    latest = {}
    for row in read_csv(folder, "order_reviews"):
        order = row["order_id"]
        score = int(row["review_score"])
        if not 1 <= score <= 5:
            raise ValueError(f"Invalid score for order {order}")
        review = (row["review_answer_timestamp"], row["review_id"], score)
        if order not in latest or review > latest[order]:
            latest[order] = review
    groups = defaultdict(lambda: [0, 0, 0])
    covered, late_days, cohort, late_orders, low_scores, scores = 0, 0, 0, 0, 0, 0
    seen = set()
    for row in read_csv(folder, "orders"):
        order = row["order_id"]
        if order in seen:
            raise ValueError(f"Duplicate order {order}")
        seen.add(order)
        if not "2017-01-01" <= row["order_purchase_timestamp"][:10] < "2018-09-01":
            continue
        covered += 1
        review = latest.get(order)
        if not review or row["order_status"] != "delivered" or not row["order_delivered_customer_date"]:
            continue
        actual = date.fromisoformat(row["order_delivered_customer_date"][:10])
        promised = date.fromisoformat(row["order_estimated_delivery_date"][:10])
        days = (actual - promised).days
        score = review[-1]
        cohort += 1
        scores += score
        low_scores += score <= 2
        late_orders += days > 0
        late_days += max(0, days)
        group = groups[states[row["customer_id"]], "late" if days > 0 else "on_time"]
        group[0] += 1
        group[1] += score
        group[2] += score <= 2
    summary = dict(orders_in_window=covered, analysed_orders=cohort, excluded=covered-cohort,
                   late_orders=late_orders, low_scores=low_scores, score_total=scores,
                   late_days_total=late_days, mean_score=round(scores/cohort, 4))
    return summary, groups


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Location of the three original Olist CSVs")
    parser.add_argument("--by-state", action="store_true", help="Print reproducible state/cohort totals")
    args = parser.parse_args()
    summary, groups = summarize(args.input)
    expected = dict(orders_in_window=99092, analysed_orders=95560, excluded=3532, late_orders=6378,
                    low_scores=12228, score_total=397176, late_days_total=67063)
    if any(summary[key] != value for key, value in expected.items()):
        raise SystemExit(f"Snapshot mismatch: {summary}")
    if args.by_state:
        summary["by_state"] = [
            dict(state=state, group=group, orders=orders, score_sum=score_sum, low_scores=low)
            for (state, group), (orders, score_sum, low) in sorted(groups.items())
        ]
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
