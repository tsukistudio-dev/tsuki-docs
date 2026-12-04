#!/bin/sh
# Run the app under the current X display and compare its page counts with LibreOffice's.
# Usage: tsuki_pagination_run.sh <app-binary> <out-dir> <docx-dir>...
set -eu
bin=$1
out=$2
shift 2
mkdir -p "$out/home"
out=$(cd "$out" && pwd)
HOME=$(cd "$out/home" && pwd)
export HOME
export LIBGL_ALWAYS_SOFTWARE=1
export WORDCRAFT_CONTROL_TOKEN=$(python3 -c 'print("00" * 32)')
python3 tools/tsuki_pagination_fixtures.py "$out/probes"
python3 tools/tsuki_pagination_bisect.py crates/validate/corpus/corpus/small-valid.docx "$out/probes"
"$bin" --sample --control 7982 >"$out/app.log" 2>&1 &
app_pid=$!
status=0
python3 tools/tsuki_pagination_check.py "$out" 7982 "$@" "$out/probes" || status=$?
kill "$app_pid" 2>/dev/null || true
wait "$app_pid" 2>/dev/null || true
tail -40 "$out/app.log"
exit "$status"
