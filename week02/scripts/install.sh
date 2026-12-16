#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Amazon Linux 2023, execute as root
dnf install -y python3.11 python3.11-pip mariadb105
install -d /opt/dr/templates
install -m 644 app/{app.py,requirements.txt} /opt/dr/
install -m 644 app/templates/index.html /opt/dr/templates/
cd /opt/dr
python3.11 -m venv venv
venv/bin/pip install -r requirements.txt
curl -fsS https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem -o global-bundle.pem
cat >/etc/systemd/system/dr.service <<'UNIT'
[Unit]
Description=DR lab Flask
After=network-online.target
Wants=network-online.target
[Service]
WorkingDirectory=/opt/dr
DynamicUser=yes
EnvironmentFile=/run/dr.env
ExecStart=/opt/dr/venv/bin/gunicorn --workers 2 --bind 127.0.0.1:8000 app:app
Restart=on-failure
RestartSec=10
NoNewPrivileges=true
PrivateTmp=true
[Install]
WantedBy=multi-user.target
UNIT
systemctl daemon-reload
systemctl enable dr.service
