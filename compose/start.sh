#!/bin/bash

set -e
exec gunicorn changelog.wsgi:application --workers 3 --bind 0.0.0.0:5000
