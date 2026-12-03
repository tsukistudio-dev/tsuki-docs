#!/usr/bin/env python3
"""Drive a running Tsuki Docs window through its loopback control channel and take real
screenshots with scrot. Used by .github/workflows/tsuki-screenshots.yml (Xvfb)."""
import json, socket, subprocess, sys, time

PORT, TOKEN, OUT = 7981, "00" * 32, sys.argv[1]

def connect():
    for _ in range(60):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), timeout=10)
            f = s.makefile("rw", encoding="utf-8")
            call(f, 0, "auth", {"token": TOKEN})
            return f
        except OSError:
            time.sleep(1)
    sys.exit("control channel never came up")

def call(f, i, method, params=None):
    f.write(json.dumps({"id": i, "method": method, "params": params or {}}) + "\n"); f.flush()
    r = json.loads(f.readline()); print(method, params if method != "auth" else "", "->", str(r)[:160], flush=True)
    return r

def shot(name):
    time.sleep(3)
    subprocess.run(["scrot", "-o", f"{OUT}/{name}.png"], check=True)

f = connect(); n = 1
def run(cmd, params=None):
    global n; n += 1
    return call(f, n, "engine.execute", {"command": cmd, "params": params or {}})

time.sleep(8)
shot("0-start")
run("file.new"); time.sleep(2)
run("text.insert", {"text": "Quarterly report"})
run("text.newParagraph")
run("text.insert", {"text": "Tsuki Docs opens and saves .docx files and keeps formatting."})
run("text.newParagraph")
run("text.insert", {"text": "مرحبا بكم في تسوكي دوكس: كتابة من اليمين إلى اليسار."})
shot("1-document")
run("ui.backstage", {"value": True}); time.sleep(2)
shot("2-file-page")
run("ui.backstage", {"value": False})
shot("3-back-in-editor")
