#!/usr/bin/env python3
"""Take real screenshots of a running Tsuki Docs window.

Drives the window through its loopback control channel (docs/control-protocol.md) and saves
PNGs with the app's own `ui.screenshot`, falling back to `scrot` if that command is refused.
Used by .github/workflows/tsuki-screenshots.yml under Xvfb.

Usage: tsuki_shots.py OUT_DIR [PORT]
"""
import json
import os
import socket
import subprocess
import sys
import time

OUT = os.path.abspath(sys.argv[1])
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 7981
TOKEN = "00" * 32


def connect():
    last = None
    for _ in range(90):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), timeout=15)
            f = s.makefile("rw", encoding="utf-8")
            call(f, 0, "auth", {"token": TOKEN})
            return f
        except OSError as exc:
            last = exc
            time.sleep(1)
    log_tail()
    sys.exit(f"control channel never came up: {last}")


def call(f, i, method, params=None):
    f.write(json.dumps({"id": i, "method": method, "params": params or {}}) + "\n")
    f.flush()
    line = f.readline()
    if not line:
        sys.exit(f"{method}: the control connection closed with no reply")
    r = json.loads(line)
    shown = "" if method == "auth" else json.dumps(params or {})
    print(f"{method} {shown} -> {json.dumps(r)[:200]}", flush=True)
    return r


def log_tail():
    for path in (f"{OUT}/app.log", f"{OUT}/home/.config/wordcraft/logs/wordcraft.log"):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()[-3000:]
            print(f"--- {path} ---\n" + text, flush=True)
        except OSError:
            pass


_n = 0


def run(f, cmd, params=None):
    global _n
    _n += 1
    return call(f, _n, "engine.execute", {"command": cmd, "params": params or {}})


def shot(f, name):
    time.sleep(2.5)
    path = f"{OUT}/{name}.png"
    r = run(f, "ui.screenshot", {"path": path})
    if not r.get("ok"):
        print(f"ui.screenshot refused for {name}; falling back to scrot", flush=True)
        subprocess.run(["scrot", "-o", path], check=False)
    try:
        size = os.path.getsize(path)
    except OSError:
        size = 0
    print(f"shot {path}: {size} bytes", flush=True)
    if size < 5000:
        sys.exit(f"{path} is missing or too small ({size} bytes)")
    return path


def main():
    f = connect()
    # A steady, wide window keeps the screenshots consistent between runs.
    run(f, "ui.resize", {"width": 1400, "height": 900})
    time.sleep(3)

    shot(f, "1-document")

    run(f, "ui.backstage", {"value": True, "page": "home"})
    shot(f, "2-file-home")

    run(f, "ui.backstage", {"value": False})
    run(f, "file.new", {"template": "blank"})
    time.sleep(2)
    run(f, "text.insert", {"text": "خطة الربع الأول"})
    run(f, "text.newParagraph")
    run(f, "text.insert", {"text": "Tsuki Docs يفتح ملفات .docx ويحفظها مع الحفاظ على التنسيق، ويصدّر PDF."})
    run(f, "text.newParagraph")
    run(f, "text.insert", {"text": "Right-to-left and left-to-right text sit in the same paragraph: mixed runs, lists and tables."})
    shot(f, "3-rtl")

    log_tail()
    print("done", flush=True)


main()
