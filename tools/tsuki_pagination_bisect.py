#!/usr/bin/env python3
"""Bisect a pagination difference: write copies of a .docx with one feature stripped each.

Generated at run time, not committed. Each variant keeps the zip and the XML well formed
(checked) so both Tsuki Docs and LibreOffice can open it. Compare the page counts of the
variants to see which feature moves the break.

Usage: tsuki_pagination_bisect.py SOURCE.docx OUT_DIR
"""
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
base = os.path.splitext(os.path.basename(src))[0]


def strip_nested_tables(d):
    toks = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"<w:tbl>|</w:tbl>", d)]
    depth, spans, start = 0, [], None
    for s, e, t in toks:
        if t == "<w:tbl>":
            depth += 1
            if depth == 2:
                start = s
        else:
            if depth == 2:
                spans.append((start, e))
            depth -= 1
    for s, e in reversed(spans):
        d = d[:s] + "<w:p/>" + d[e:]
    return d


def rx(pattern):
    return lambda d: re.sub(pattern, "", d, flags=re.S)


STRIPS = {
    "nested-table": strip_nested_tables,
    "textbox": lambda d: re.sub(r"<w:pict>.*?</w:pict>", "", re.sub(r"<mc:AlternateContent>.*?</mc:AlternateContent>", "", d, flags=re.S), flags=re.S),
    "drawing": rx(r"<w:drawing>.*?</w:drawing>"),
    "notes": rx(r"<w:(?:endnote|footnote)Reference[^>]*/>"),
    "comments": rx(r"<w:comment(?:RangeStart|RangeEnd|Reference)[^>]*/>"),
}


def write(name, fn):
    with zipfile.ZipFile(src) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    path = os.path.join(out, f"{base}-{name}.docx")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as o:
        for info, data in items:
            if info.filename == "word/document.xml":
                data = fn(data.decode("utf-8")).encode("utf-8")
                ET.fromstring(data)
            o.writestr(info.filename, data)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None


write("none", lambda d: d)
for k, fn in STRIPS.items():
    write(f"no-{k}", fn)


def everything(d):
    for fn in STRIPS.values():
        d = fn(d)
    return d


write("no-all", everything)
print(f"wrote {len(os.listdir(out))} variants to {out}")
