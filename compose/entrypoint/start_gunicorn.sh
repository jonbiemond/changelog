#!/bin/bash

set -e
exec gunicorn changelog.wsgi:application \
    --workers 3 \
    --bind 0.0.0.0:8000 \
    --access-logfile - \
    --error-logfile -
