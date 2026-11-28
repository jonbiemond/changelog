#!/bin/bash

set -e

chown -R appuser:appuser /app/database /app/static_root

# run commands as appuser so any output files belong to appuser
setpriv --reuid=appuser --regid=appuser --init-groups python /app/manage.py check
setpriv --reuid=appuser --regid=appuser --init-groups python /app/manage.py migrate
setpriv --reuid=appuser --regid=appuser --init-groups python /app/manage.py collectstatic --no-input

# run CMD with non-root user
exec setpriv --reuid=appuser --regid=appuser --init-groups "$@"
