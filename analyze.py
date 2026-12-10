"""Run and verify the synthetic delivery and review example."""

import sqlite3
from contextlib import closing
from pathlib import Path


def main():
    sql = Path(__file__).with_name("analysis.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(sql)
        cohort = db.execute(
            "SELECT order_id, score, delivery_group FROM delivered_reviewed ORDER BY order_id"
        ).fetchall()
        rows = db.execute("SELECT * FROM delivery_review_summary ORDER BY delivery_group").fetchall()

    expected_cohort = [(101, 5, "On time"), (102, 4, "On time"), (103, 1, "Late"), (104, 3, "Late")]
    if cohort != expected_cohort:
        raise SystemExit(f"Cohort mismatch: {cohort!r}")
    if rows != [("Late", 2, 2.0, 50.0), ("On time", 2, 4.5, 0.0)]:
        raise SystemExit(f"Fixture mismatch: {rows!r}")

    print("delivery_group,orders,average_score,low_score_pct")
    for group, orders, score, low_score_pct in rows:
        print(f"{group},{orders},{score:.2f},{low_score_pct:.2f}")


if __name__ == "__main__":
    main()
