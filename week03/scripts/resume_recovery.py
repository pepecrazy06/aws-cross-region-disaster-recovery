"""Configure the isolated Week 03 Recovery application interactively."""
import getpass
import os
import re
import subprocess
import sys
from pathlib import Path

import pymysql


def main():
    if len(sys.argv) != 2 or os.geteuid() != 0 or not sys.stdin.isatty():
        sys.exit("Run interactively with sudo and supply the Recovery DB endpoint.")
    host = sys.argv[1]
    if not re.fullmatch(r"dr-recovery-week03-db[a-z0-9-]*\.[a-z0-9-]+\.us-west-2\.rds\.amazonaws\.com", host):
        sys.exit("Unexpected Recovery endpoint.")
    env = Path("/run/dr.env")
    if env.exists():
        sys.exit("Runtime already configured.")

    password = getpass.getpass("drapp password: ")
    ca = "/opt/dr/global-bundle.pem"
    with pymysql.connect(host=host, database="drdb", user="drapp", password=password,
                         ssl_ca=ca, ssl_verify_cert=True, ssl_verify_identity=True,
                         connect_timeout=8, autocommit=True) as connection:
        connection.cursor().execute("SELECT id FROM markers LIMIT 1")

    escaped = password.replace("\\", "\\\\").replace('"', '\\"')
    os.umask(0o077)
    with env.open("x") as config:
        config.write(f'AWS_REGION=us-west-2\nDB_HOST={host}\nDB_NAME=drdb\nDB_USER=drapp\n')
        config.write(f'DB_PASSWORD="{escaped}"\nDB_CA={ca}\n')
        config.write("S3_BUCKET=dr-recovery-huy-24110227\n")
    subprocess.run(["systemctl", "start", "dr"], check=True)
    print("Service started.")


if __name__ == "__main__":
    try:
        main()
    except pymysql.MySQLError as error:
        sys.exit(f"MySQL error {error.args[0]}. Verify hostname, credentials and grants.")
