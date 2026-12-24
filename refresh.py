"""Refresh the bounded NYC Parks work order sample."""
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

URL = "https://data.cityofnewyork.us/resource/8sdw-8vja.json"
QUERY = {
    "$select": "evt_code,evt_object,evt_date,evt_standwork",
    "$where": "evt_object='REC-B058-ZN01-BLG0984' AND evt_date <= '2026-10-21T00:00:00' AND evt_standwork IS NOT NULL",
    "$order": "evt_date DESC,evt_code DESC",
    "$limit": 100,
}

if __name__ == "__main__":
    with urlopen(URL + "?" + urlencode(QUERY), timeout=60) as response:
        rows = json.load(response)
    if not rows or not all(set(QUERY["$select"].split(",")) <= row.keys() for row in rows):
        raise ValueError("Missing records or fields. Keeping existing snapshot.")
    path = Path(__file__).parent / "data/orders.json"
    path.with_suffix(".tmp").write_text(json.dumps(rows, indent=2), encoding="utf8")
    path.with_suffix(".tmp").replace(path)
