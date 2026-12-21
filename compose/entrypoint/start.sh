#!/bin/bash

./start_gunicorn.sh &
./start_tasks_db_worker.sh &

# wait for a process to exit
wait -n

# exit with status of exited process
exit $?
