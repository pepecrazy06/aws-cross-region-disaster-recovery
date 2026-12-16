#!/usr/bin/env bash
set -euo pipefail
base="http://127.0.0.1:${PORT:-8000}"
date -u +%FT%TZ
for path in health ready inventory; do
  curl --max-time 25 -fsS "$base/$path"
done
