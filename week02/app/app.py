import hashlib
import os
from datetime import datetime, timezone
from uuid import uuid4
from functools import lru_cache

import boto3
import pymysql
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError
from flask import Flask, abort, jsonify, redirect, render_template, request, Response

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
region = os.environ["AWS_REGION"]
bucket = os.environ["S3_BUCKET"]
if (region, bucket) not in {
    ("us-east-1", "dr-primary-huy-24110227"),
    ("us-west-2", "dr-recovery-huy-24110227"),
} or not os.environ["DB_HOST"].endswith("." + region + ".rds.amazonaws.com"):
    raise RuntimeError("Check regional settings")


def storage():
    return boto3.client("s3", region_name=region, config=Config(
        connect_timeout=3, read_timeout=5, retries={"total_max_attempts": 2}))


def query(sql, args=()):
    with pymysql.connect(host=os.environ["DB_HOST"], user=os.environ["DB_USER"],
                         password=os.environ["DB_PASSWORD"], database=os.environ["DB_NAME"],
                         ssl_ca=os.environ["DB_CA"], ssl_verify_cert=True,
                         ssl_verify_identity=True, connect_timeout=4, read_timeout=5,
                         autocommit=True, charset="utf8mb4") as conn:
        with conn.cursor() as cur:
            cur.execute(sql, args)
            return cur.fetchall()


@app.before_request
def local_only():
    if request.host.split(":")[0] not in {"localhost", "127.0.0.1"}:
        abort(403)
    if request.method == "POST" and request.headers.get("Origin") != request.host_url.rstrip("/"):
        abort(403)


@app.errorhandler(pymysql.MySQLError)
@app.errorhandler(BotoCoreError)
@app.errorhandler(ClientError)
def failed(exc):
    app.logger.warning("Dependency failure: %s", type(exc).__name__)
    return jsonify(error="Dependency unavailable"), 503


@app.get("/health")
def health():
    return jsonify(region=region, status="ok")


@app.get("/ready")
def ready():
    query("SELECT id FROM markers LIMIT 1")
    storage().list_objects_v2(Bucket=bucket, Prefix="dr/", MaxKeys=1)
    return jsonify(region=region, mysql="read", s3="list")


def inventory():
    rows = query("SELECT id,utc,note FROM markers ORDER BY utc,id")
    objects = []
    client = storage()
    for page in client.get_paginator("list_objects_v2").paginate(Bucket=bucket, Prefix="dr/"):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if not key.endswith(".bin"):
                continue
            meta = client.head_object(Bucket=bucket, Key=key)["Metadata"]
            if "utc" in meta and "sha256" in meta:
                objects.append(dict(key=key, utc=meta["utc"], sha256=meta["sha256"]))
    return dict(region=region, records=rows, objects=objects)


@lru_cache(maxsize=1)
def account_id():
    return boto3.client("sts", region_name=region,
                        config=Config(connect_timeout=3, read_timeout=5,
                                      retries={"total_max_attempts": 2})).get_caller_identity()["Account"]


@app.get("/")
def home():
    return render_template("index.html", **inventory(), account=account_id(),
                           observed=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"))


@app.get("/inventory")
def manifest():
    return jsonify(inventory())


@app.post("/record")
def record():
    note = request.form.get("note", "").strip()
    if not 1 <= len(note) <= 200:
        abort(400)
    query("INSERT INTO markers(id,utc,note) VALUES (%s,%s,%s)",
          (str(uuid4()), datetime.now(timezone.utc).isoformat(), note))
    return redirect("/", 303)


@app.post("/upload")
def upload():
    data = request.files["file"].read()
    if not data:
        abort(400)
    storage().put_object(Bucket=bucket, Key=f"dr/{uuid4()}.bin", Body=data,
                         Metadata={"utc": datetime.now(timezone.utc).isoformat(),
                                   "sha256": hashlib.sha256(data).hexdigest()})
    return redirect("/", 303)


@app.get("/download/<uuid:uid>.bin")
def download(uid):
    obj = storage().get_object(Bucket=bucket, Key=f"dr/{uid}.bin")
    with obj["Body"] as stream:
        data = stream.read(1024 * 1024 + 1)
    if len(data) > 1024 * 1024 or hashlib.sha256(data).hexdigest() != obj["Metadata"].get("sha256"):
        abort(502)
    return Response(data, mimetype="application/octet-stream",
                    headers={"Content-Disposition": f"attachment; filename={uid}.bin"})
