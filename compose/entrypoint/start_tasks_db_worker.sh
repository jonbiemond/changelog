#!/bin/bash

set -e
exec ./manage.py db_worker
