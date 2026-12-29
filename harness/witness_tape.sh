#!/usr/bin/env bash
# Witness tape: the tape records for RECORD_S seconds and stops cleanly; the
# witness keeps going for WITNESS_S. The join must find the planted tail.
set -u
A="$(cd "$(dirname "$0")" && pwd)"
RECORD_S="${RECORD_S:-720}"; WITNESS_S="${WITNESS_S:-900}"; EVERY="${EVERY:-10}"; SYSFS="${SYSFS:-/sys/class/thermal}"
echo "zones:"; for z in "$SYSFS"/thermal_zone*; do printf '%s %s %s\n' "$z" "$(cat "$z/type" 2>&1)" "$(cat "$z/temp" 2>&1)"; done
python3 "$A/witness.py" --out witness.jsonl --seconds "$WITNESS_S" --every "$EVERY" &
WPID=$!
python3 "$A/record.py" --out tape.jsonl --seconds "$RECORD_S" --sysfs "$SYSFS"
echo "recorder exit $?"
wait "$WPID"; echo "witness exit $?"
wc -l tape.jsonl witness.jsonl
python3 "$A/join.py" tape.jsonl witness.jsonl --out-dir . --planted-tail "$((WITNESS_S - RECORD_S))" --same-host
