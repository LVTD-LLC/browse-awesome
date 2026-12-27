#!/bin/sh
set -eu

export PROJECT_NAME=awesome_repos
export DJANGO_SETTINGS_MODULE="awesome_repos.settings"
APP_PORT="${PORT:-80}"
READY_FILE="${READY_FILE:-/tmp/awesome-ready}"
# A restarted container keeps its files, so readiness must be proven again.
rm -f "$READY_FILE"

process_type="${APP_PROCESS_TYPE:-}"

while getopts ":sw" option; do
    case "${option}" in
        s) process_type="server" ;;
        w) process_type="worker" ;;
        *)
            echo "Invalid option: -$OPTARG" >&2
            exit 1
            ;;
    esac
done
shift $((OPTIND - 1))

if [ -z "$process_type" ]; then
    if [ "${ENVIRONMENT:-}" = "prod" ]; then
        echo "APP_PROCESS_TYPE must be set to 'server' or 'worker' when ENVIRONMENT=prod." >&2
        exit 1
    fi

    process_type="server"
fi

wait_for_database() {
    echo "Waiting for database..."
    uv run --no-sync python - <<'PY'
import os
import sys
import time

import django
from django.db import connections

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "awesome_repos.settings")
django.setup()

last_error = None
for attempt in range(1, 61):
    try:
        connections["default"].ensure_connection()
        print("Database is ready.")
        sys.exit(0)
    except Exception as exc:
        last_error = exc
        print(f"Database unavailable, retrying ({attempt}/60): {exc}", flush=True)
        time.sleep(2)

print(f"Database did not become ready: {last_error}", file=sys.stderr)
sys.exit(1)
PY
}

wait_for_database

case "$process_type" in
    server)
        echo "Starting Awesome server..."
        uv run --no-sync python manage.py collectstatic --noinput
        if [ -n "${FLY_APP_NAME:-}" ]; then
            echo "Skipping startup migrations on Fly.io; fly.toml release_command runs them before promotion."
        else
            uv run --no-sync python manage.py migrate --noinput
        fi
        # Bound connections per ASGI process, not in migrations or forked Q workers.
        export WEB_DB_POOL_SIZE="${WEB_DB_POOL_SIZE:-8}"
        exec uv run --no-sync gunicorn "${PROJECT_NAME}.asgi:application" \
            --worker-class uvicorn.workers.UvicornWorker \
            --bind "0.0.0.0:${APP_PORT}" \
            --workers 3 \
            --timeout 120

        ;;
    worker)
        echo "Starting Awesome workers..."
        # Workers serve no HTTP; they count as ready once the database answers.
        touch "$READY_FILE"
        # For the deploy check only; workers must start even if this fails.
        for _attempt in 1 2 3; do
            uv run --no-sync python manage.py record_worker_revision && break
            echo "Could not record the worker revision." >&2
            sleep 5
        done
        exec uv run --no-sync python manage.py qcluster
        ;;
    *)
        echo "Invalid APP_PROCESS_TYPE: $process_type. Expected 'server' or 'worker'." >&2
        exit 1
        ;;
esac
