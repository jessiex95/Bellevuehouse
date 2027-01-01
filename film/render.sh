#!/bin/sh
# usage: render.sh <python> <exportdir> <framesdir>   resumable: finished frames are skipped
# the plan on the island, first and last, is rendered at full HD so line work and stone veins stay crisp; the moves in between at 1120
go(){ for i in 1 2; do THREADS=2 "$P" "$D/scene.py" "$X" "$O" "$1" $2 $3 & sleep 4; done; wait; }
P="$1";X="$2";O="$3";D="$(dirname "$0")";mkdir -p "$O";rm -f "$O"/*.lock
go "24,1041" 1920 32
go "$( (seq 25 60; seq 1000 1040) | paste -sd,)" 1920 10
go "$( (seq 61 4 999; seq 63 4 999; seq 62 2 999) | paste -sd,)" 1120 12
