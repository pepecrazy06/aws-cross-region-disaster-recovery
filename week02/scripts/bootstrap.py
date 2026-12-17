"""Interactive setup on EC2. Never pass credentials in arguments."""
import getpass
import os
import re
import subprocess
import sys
from pathlib import Path

import pymysql


def connect(user, password, host):
    return pymysql.connect(host=host, database="drdb", user=user, password=password,
                           ssl_ca="/opt/dr/global-bundle.pem", ssl_verify_cert=True,
                           ssl_verify_identity=True, connect_timeout=8, autocommit=True)


def main():
    host, mode = sys.argv[1:]
    if not sys.stdin.isatty() or os.geteuid() != 0:
        sys.exit("Run interactively with sudo.")
    match = re.fullmatch(r"dr-(primary|recovery)-db\.[a-z0-9-]+\.(us-east-1|us-west-2)\.rds\.amazonaws\.com", host)
    if not match or mode not in ("init", "resume"):
        sys.exit("Check endpoint or mode.")
    role, region = match.groups()
    if (role == "primary") != (region == "us-east-1") or (mode == "init" and role != "primary"):
        sys.exit("Unexpected region.")
    env = Path("/run/dr.env")
    if env.exists():
        sys.exit("Runtime already configured.")
    if mode == "init":
        admin = getpass.getpass("1/3 RDS admin password: ")
        password = getpass.getpass("2/3 NEW drapp password (16+ characters, save privately): ")
        if len(password) < 16 or password == admin or not password.isascii() or not password.isprintable():
            sys.exit("Choose a different printable ASCII password with at least 16 characters.")
        if getpass.getpass("3/3 Repeat drapp password: ") != password:
            sys.exit("Passwords differ.")
        with connect("admin", admin, host) as db:
            with db.cursor() as cur:
                sql = Path(__file__).with_name("init-db.sql").read_text()
                for statement in sql.split(";"):
                    if not statement.strip():
                        continue
                    if "IDENTIFIED BY RANDOM PASSWORD" in statement:
                        cur.execute("CREATE USER 'drapp'@'%%' IDENTIFIED BY %s REQUIRE SSL", (password,))
                    else:
                        cur.execute(statement)
    else:
        password = getpass.getpass("drapp password: ")
    with connect("drapp", password, host) as db:
        db.cursor().execute("SELECT id FROM markers LIMIT 1")
    escaped = password.replace(chr(92), chr(92)*2).replace('"', chr(92)+'"')
    os.umask(0o077)
    with env.open("x") as f:
        f.write(f"AWS_REGION={region}\nDB_HOST={host}\nDB_NAME=drdb\nDB_USER=drapp\n")
        f.write(f'DB_PASSWORD="{escaped}"\nDB_CA=/opt/dr/global-bundle.pem\n')
        f.write(f"S3_BUCKET=dr-{role}-huy-24110227\n")
    subprocess.run(["systemctl", "start", "dr"], check=True)
    print("Service started.")


if __name__ == "__main__":
    try:
        main()
    except pymysql.MySQLError as error:
        sys.exit(f"MySQL error {error.args[0]}. Verify hostname, credentials and grants.")
