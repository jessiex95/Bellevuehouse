#!/bin/sh
# usage: render.sh <python> <exportdir> <framesdir>   resumable: finished frames are skipped
L=$( (seq 24 4 1297; seq 26 4 1297; seq 25 2 1297) | paste -sd,)
rm -f "$3"/*.lock
for i in 1 2; do THREADS=2 "$1" "$(dirname "$0")/scene.py" "$2" "$3" "$L" 1120 12 & sleep 4; done; wait
