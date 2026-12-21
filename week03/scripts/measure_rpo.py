"""Measure observed MySQL RPO from the restored application's real markers."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen


def utc(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Use an explicit UTC offset for each timestamp")
    return parsed.astimezone(timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("t0", help="Recorded incident timestamp in UTC")
    parser.add_argument("--primary-inventory", type=Path, required=True,
                        help="JSON inventory read from Primary via SSM")
    args = parser.parse_args()
    t0 = utc(args.t0)

    with urlopen("http://127.0.0.1:8000/inventory", timeout=20) as response:
        data = json.load(response)
    if data["region"] != "us-west-2":
        raise RuntimeError("Run the RPO measurement on Recovery in Oregon")
    primary = json.loads(args.primary_inventory.read_text(encoding="utf-8"))
    if primary["region"] != "us-east-1":
        raise RuntimeError("Primary inventory is from an unexpected region")

    records = [(row[0], utc(row[1])) for row in data["records"]]
    eligible = [(marker_id, written) for marker_id, written in records if written <= t0]
    if not eligible:
        raise RuntimeError("No recovered marker dated at or before T0")
    marker_id, written = max(eligible, key=lambda record: record[1])
    rpo = (t0 - written).total_seconds()

    print("Region:", data["region"])
    print("T0 UTC:", t0.isoformat())
    print("Latest recovered marker:", marker_id, written.isoformat())
    print(f"MySQL observed RPO: {rpo:.6f} seconds ({int(rpo // 60)} min {rpo % 60:.3f} sec)")
    print("Target <= 1800 seconds:", "PASS" if rpo <= 1800 else "FAIL")
    recovered_ids = {record[0] for record in records}
    expected = [row for row in primary["records"]
                if row[2].startswith("Week03-RPO-") and utc(row[1]) <= t0]
    if not expected:
        raise RuntimeError("Primary inventory contains no Week 03 test markers at T0")
    for marker, written, _ in expected:
        print("Primary marker:", marker, written,
              "PRESENT" if marker in recovered_ids else "ABSENT")


if __name__ == "__main__":
    main()
