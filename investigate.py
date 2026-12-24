"""Screen a work order for prior occurrences of the same task."""
import argparse
import json
from datetime import date
from pathlib import Path


def investigate(rows, code, days=30):
    if days < 1:
        raise ValueError("Use a positive lookback.")
    orders = {r["evt_code"]: r for r in rows}
    if len(orders) != len(rows):
        raise ValueError("Duplicate order IDs. Check source data.")
    if code not in orders:
        raise ValueError("Order absent from snapshot.")
    target = orders[code]
    end = date.fromisoformat(target["evt_date"][:10])
    matches = []
    for row in rows:
        if row["evt_object"] != target["evt_object"]:
            continue
        if row["evt_standwork"].strip().casefold() != target["evt_standwork"].strip().casefold():
            continue
        gap = (end - date.fromisoformat(row["evt_date"][:10])).days
        if 0 < gap <= days:
            matches.append({"order": row["evt_code"], "days_before": gap})
    return {
        "target": target,
        "lookback_days": days,
        "prior_matches": sorted(matches, key=lambda x: x["days_before"]),
        "review": "Compare location and closeout notes for possible recurrence or duplicate requests."
        if matches else "No matches in sample. Check broader history before ruling out recurrence.",
        "source": "https://data.cityofnewyork.us/d/8sdw-8vja",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order")
    parser.add_argument("--days", type=int, default=30)
    args = parser.parse_args()
    path = Path(__file__).parent / "data/orders.json"
    try:
        print(json.dumps(investigate(json.loads(path.read_text()), args.order, args.days), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
