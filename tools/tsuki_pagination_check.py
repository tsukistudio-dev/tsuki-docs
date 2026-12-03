#!/usr/bin/env python3
"""Pagination comparison harness: Tsuki Docs page counts against LibreOffice.

BASELINE ONLY. LibreOffice is the reference here, not Word. Its page counts differ from Word's
in known ways (fonts, compatibility options), so a mismatch is a lead to look at, not proof that
Tsuki Docs is wrong, and a match is not proof it agrees with Word. When real Word PDFs exist,
drop them in WORD_PDF_DIR (<name>.pdf next to the docx name) and they replace LibreOffice for
that file.

Drives a running app through the loopback control channel (docs/control-protocol.md):
file.open each document, file.printPdf it, and read the page count the engine returns.

Usage: tsuki_pagination_check.py OUT_DIR PORT DOCX_DIR [DOCX_DIR ...]
"""
import glob
import json
import os
import socket
import subprocess
import sys
import time

OUT = os.path.abspath(sys.argv[1])
PORT = int(sys.argv[2])
DIRS = sys.argv[3:]
TOKEN = "00" * 32
WORD_PDF_DIR = os.environ.get("WORD_PDF_DIR", "")
_n = 0


def call(f, method, params=None):
    global _n
    _n += 1
    f.write(json.dumps({"id": _n, "method": method, "params": params or {}}) + "\n")
    f.flush()
    line = f.readline()
    if not line:
        sys.exit(f"{method}: the control connection closed with no reply")
    return json.loads(line)


def connect():
    last = None
    for _ in range(90):
        try:
            s = socket.create_connection(("127.0.0.1", PORT), timeout=60)
            f = s.makefile("rw", encoding="utf-8")
            call(f, "auth", {"token": TOKEN})
            return f
        except OSError as exc:
            last = exc
            time.sleep(1)
    sys.exit(f"control channel never came up: {last}")


def pdf_pages(path):
    r = subprocess.run(["pdfinfo", path], capture_output=True, text=True)
    for line in r.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    return None


def pdf_fonts(path):
    r = subprocess.run(["pdffonts", path], capture_output=True, text=True)
    names = {l.split()[0].split("+")[-1].split("-")[0] for l in r.stdout.splitlines()[2:] if l.strip()}
    return ",".join(sorted(names))


def reference_pages(docx, name):
    if WORD_PDF_DIR:
        w = os.path.join(WORD_PDF_DIR, name + ".pdf")
        if os.path.exists(w):
            return "word", pdf_pages(w), pdf_fonts(w)
    lo = os.path.join(OUT, "lo")
    os.makedirs(lo, exist_ok=True)
    subprocess.run(["soffice", "--headless", "-env:UserInstallation=file://" + OUT + "/lo-profile", "--convert-to", "pdf", "--outdir", lo, docx],
                   capture_output=True, text=True, timeout=300)
    p = os.path.join(lo, name + ".pdf")
    return "libreoffice", (pdf_pages(p) if os.path.exists(p) else None), (pdf_fonts(p) if os.path.exists(p) else "")


def main():
    docs = sorted(d for base in DIRS for d in glob.glob(os.path.join(base, "*.docx")))
    if not docs:
        sys.exit("no .docx files found")
    f = connect()
    time.sleep(5)
    rows = []
    for docx in docs:
        name = os.path.splitext(os.path.basename(docx))[0]
        opened = call(f, "engine.execute", {"command": "file.open", "params": {"path": os.path.abspath(docx)}})
        doc_id = (opened.get("result") or {}).get("id")
        tsuki = None
        err = ""
        if opened.get("ok") and doc_id is not None:
            pdf = os.path.join(OUT, "tsuki", name + ".pdf")
            os.makedirs(os.path.dirname(pdf), exist_ok=True)
            printed = call(f, "engine.execute", {"command": "file.printPdf", "params": {"path": pdf}, "doc": doc_id})
            tsuki = (printed.get("result") or {}).get("pages")
            if tsuki is None:
                err = json.dumps(printed)[:160]
        else:
            err = json.dumps(opened)[:160]
        src, ref, ref_fonts = reference_pages(docx, name)
        rows.append({"file": name, "tsuki": tsuki, "reference": ref, "source": src, "error": err,
                     "tsuki_fonts": pdf_fonts(os.path.join(OUT, "tsuki", name + ".pdf")) if tsuki is not None else "", "reference_fonts": ref_fonts})
        print(rows[-1], flush=True)

    ok = [r for r in rows if r["tsuki"] is not None and r["reference"] is not None]
    same = [r for r in ok if r["tsuki"] == r["reference"]]
    lines = ["# Pagination comparison (baseline: LibreOffice, not Word)", "",
             f"{len(same)} of {len(ok)} comparable documents have the same page count; {len(rows) - len(ok)} could not be compared.", "",
             "| document | Tsuki Docs pages | reference pages | reference | note | fonts used (Tsuki Docs / reference) |", "|---|---|---|---|---|---|"]
    for r in rows:
        note = r["error"] or ("same" if r["tsuki"] == r["reference"] else "differs")
        lines.append(f"| {r['file']} | {r['tsuki']} | {r['reference']} | {r['source']} | {note} | {r['tsuki_fonts']} / {r['reference_fonts']} |")
    with open(os.path.join(OUT, "PAGINATION_REPORT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT, "pagination.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1)
    print("\n".join(lines), flush=True)
    if not ok:
        sys.exit("nothing could be compared")


main()
