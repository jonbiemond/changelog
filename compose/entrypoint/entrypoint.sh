#!/bin/bash
set -e

python /app/manage.py check
python /app/manage.py migrate
python /app/manage.py createcachetable
python /app/manage.py collectstatic --no-input --clear

exec "$@"
