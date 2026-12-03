#!/bin/sh
# Run a Tsuki Docs GUI binary under the current X display, drive it through its control channel
# and keep the screenshots. Used by .github/workflows/tsuki-screenshots.yml (inside xvfb-run).
#
# Usage: tsuki_screenshots_run.sh <app-binary> <out-dir>
set -eu

bin=$1
out=$2

mkdir -p "$out/home"
out=$(cd "$out" && pwd)
HOME=$(cd "$out/home" && pwd)
export HOME
export LIBGL_ALWAYS_SOFTWARE=1

# Any 64 hex digits will do; the app is told the token up front, so no key file is read.
token=$(python3 -c 'print("00" * 32)')
export WORDCRAFT_CONTROL_TOKEN=$token

"$bin" --sample --control 7981 >"$out/app.log" 2>&1 &
app_pid=$!

status=0
python3 tools/tsuki_shots.py "$out" || status=$?

kill "$app_pid" 2>/dev/null || true
wait "$app_pid" 2>/dev/null || true

cat "$out/app.log"
exit "$status"
