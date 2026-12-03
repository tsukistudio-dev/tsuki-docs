#!/bin/sh
# Fallback screenshots for a Nightly binary, which refuses the control channel by design: start
# it on the sample document, then capture the X screen and crop to the app's window. Used by
# .github/workflows/tsuki-screenshots.yml (inside xvfb-run) only when the control-driven job
# cannot run.
#
# The Nightly launcher passes its arguments after `--` as document paths, so `--sample` reaches
# the app as a file name. Point this at the GUI binary itself (wordcraft-bin), not the launcher.
#
# Usage: tsuki_fallback_shots.sh <gui-binary> <out-dir>
set -eu

bin=$1
out=$2

mkdir -p "$out/home"
out=$(cd "$out" && pwd)
HOME=$(cd "$out/home" && pwd)
export HOME
export LIBGL_ALWAYS_SOFTWARE=1

"$bin" --sample >"$out/app.log" 2>&1 &
app_pid=$!

window=""
i=0
while [ "$i" -lt 60 ]; do
  window=$(xdotool search --name "Tsuki Docs" 2>/dev/null | head -n 1 || true)
  if [ -n "$window" ]; then
    break
  fi
  i=$((i + 1))
  sleep 1
done

if [ -z "$window" ]; then
  echo "no Tsuki Docs window appeared"
  cat "$out/app.log"
  kill "$app_pid" 2>/dev/null || true
  exit 1
fi

xdotool windowsize "$window" 1400 900 2>/dev/null || true
xdotool windowmove "$window" 0 0 2>/dev/null || true
sleep 6

scrot -o "$out/screen.png"
geometry=$(xdotool getwindowgeometry --shell "$window")
# shellcheck disable=SC1090
eval "$geometry"
magick "$out/screen.png" -crop "${WIDTH}x${HEIGHT}+${X}+${Y}" +repage "$out/1-document.png"
rm -f "$out/screen.png"

kill "$app_pid" 2>/dev/null || true
wait "$app_pid" 2>/dev/null || true
cat "$out/app.log"
ls -la "$out"
