"""Verify the local DR application, optional MySQL marker, and S3 object hashes."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from uuid import uuid4


BASE = "http://127.0.0.1:8000"


def get_json(path):
    with urlopen(BASE + path, timeout=20) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("region", choices=["us-east-1", "us-west-2"])
    parser.add_argument("--marker", action="store_true", help="Insert one new test marker")
    parser.add_argument("--hash", action="store_true", help="Download and hash S3 test objects")
    args = parser.parse_args()

    print("Observed UTC:", datetime.now(timezone.utc).isoformat(), flush=True)
    health = get_json("/health")
    ready = get_json("/ready")
    print("Health:", json.dumps(health), "Ready:", json.dumps(ready), flush=True)
    if health != {"region": args.region, "status": "ok"} or ready != {
        "region": args.region, "mysql": "read", "s3": "list"
    }:
        raise RuntimeError("Unexpected region or dependency status")

    note = None
    if args.marker:
        if args.region != "us-east-1":
            raise RuntimeError("Markers must be written on Primary during the RPO test")
        note = "Week03-RPO-" + str(uuid4())
        request = Request(BASE + "/record", data=urlencode({"note": note}).encode(),
                          headers={"Origin": BASE})
        with urlopen(request, timeout=20) as response:
            if response.status != 200:
                raise RuntimeError("Unexpected marker response")

    inventory = get_json("/inventory")
    if inventory["region"] != args.region:
        raise RuntimeError("Inventory returned an unexpected region")
    print("MySQL records:", len(inventory["records"]))
    for marker_id, marker_utc, marker_note in inventory["records"]:
        if marker_note.startswith("Week03-RPO-"):
            print("Week03 marker:", marker_id, marker_utc)
    if note is not None:
        inserted = [row for row in inventory["records"] if row[2] == note]
        if len(inserted) != 1:
            raise RuntimeError("New test marker could not be uniquely verified")
        print("Inserted:", inserted[0][0], inserted[0][1], flush=True)

    print("S3 objects:", len(inventory["objects"]))
    if args.hash:
        for obj in inventory["objects"]:
            filename = obj["key"].split("/")[-1]
            digest = hashlib.sha256()
            with urlopen(BASE + "/download/" + filename, timeout=20) as response:
                while chunk := response.read(65536):
                    digest.update(chunk)
            actual = digest.hexdigest()
            print("S3:", obj["key"], actual, "match" if actual == obj["sha256"] else "MISMATCH")
            if actual != obj["sha256"]:
                raise RuntimeError("S3 object hash mismatch")


if __name__ == "__main__":
    main()
