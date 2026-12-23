#!/bin/sh
# Docker HEALTHCHECK for rolling deploys. Swarm keeps the old container serving until the new
# one is healthy, so this must fail until gunicorn answers. After the first success it always
# passes: a slow or overloaded server should not be killed by this check.
set -eu

ready_file="${READY_FILE:-/tmp/awesome-ready}"
[ -f "$ready_file" ] && exit 0

host="${SITE_URL#*://}"
curl -fsS --max-time 5 -o /dev/null -H "Host: ${host%%/*}" "http://127.0.0.1:${PORT:-80}/robots.txt"
touch "$ready_file"
