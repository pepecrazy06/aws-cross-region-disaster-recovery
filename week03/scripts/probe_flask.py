"""Sample the local Flask readiness endpoint and optionally publish its state."""
import argparse
import json
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def check_ready():
    try:
        with urlopen("http://127.0.0.1:8000/ready", timeout=15) as response:
            payload = json.load(response)
            ready = response.status == 200 and payload == {
                "region": "us-east-1", "mysql": "read", "s3": "list"
            }
            return int(ready), response.status
    except HTTPError as error:
        return 0, error.code
    except (URLError, TimeoutError, ValueError):
        return 0, 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="Publish AppReady metric")
    parser.add_argument("--log", action="store_true", help="Write a sanitized readiness log")
    args = parser.parse_args()

    value, http_status = check_ready()
    now = datetime.now(timezone.utc)
    record = {
        "utc": now.isoformat(), "region": "us-east-1", "endpoint": "/ready",
        "http_status": http_status, "ready": value,
        "instance_id": "i-0f968ef4505a5d3a5",
    }
    message = json.dumps(record, separators=(",", ":"))
    print(message, flush=True)

    if args.publish or args.log:
        import boto3
        session = boto3.Session(region_name=record["region"])
        if args.publish:
            session.client("cloudwatch").put_metric_data(
                Namespace="DisasterRecovery/Flask",
                MetricData=[{
                    "MetricName": "AppReady", "Timestamp": now, "Value": value,
                    "Unit": "Count", "Dimensions": [{
                        "Name": "InstanceId", "Value": record["instance_id"]
                    }],
                }],
            )
            print("Metric accepted", flush=True)
        if args.log:
            result = session.client("logs").put_log_events(
                logGroupName="/dr-week03/flask", logStreamName=record["instance_id"],
                logEvents=[{"timestamp": int(now.timestamp() * 1000), "message": message}],
            )
            if result.get("rejectedLogEventsInfo"):
                raise RuntimeError("CloudWatch Logs rejected the event")
            print("Log accepted", flush=True)


if __name__ == "__main__":
    main()
