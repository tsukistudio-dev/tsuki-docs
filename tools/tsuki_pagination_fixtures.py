#!/usr/bin/env python3
"""Generate small pagination probes for tools/tsuki_pagination_check.py (written at run time, not committed).

Each probe is N one-line paragraphs, then a 3-row table, sweeping N so the table starts at
different heights on the first page. Two variants: plain table ("plain") and the same table
whose third column is one vertically merged cell ("vmerge"). If the break rule for a table
after a paragraph differs between Tsuki Docs and the reference, the page counts will differ at
some N for one variant and not the other.

Usage: tsuki_pagination_fixtures.py OUT_DIR
"""
import os
import sys
import zipfile

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
CT = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
      '<Default Extension="xml" ContentType="application/xml"/>'
      '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
      '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>')
RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
DOC_RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
STYLES = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr>'
          '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="22"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style></w:styles>')


def para(text):
    return f'<w:p><w:r><w:t>{text}</w:t></w:r></w:p>'


def cell(text, merge=None):
    vm = {"start": '<w:vMerge w:val="restart"/>', "cont": "<w:vMerge/>"}.get(merge, "")
    body = para(text) if merge != "cont" else '<w:p/>'
    return f'<w:tc><w:tcPr><w:tcW w:w="2880" w:type="dxa"/>{vm}</w:tcPr>{body}</w:tc>'


def table(variant):
    rows = []
    for r in range(3):
        third = (cell("merged cell", "start") if r == 0 else cell("", "cont")) if variant == "vmerge" else cell(f"cell {r},2")
        rows.append(f'<w:tr>{cell(f"cell {r},0 text for the row")}{cell(f"cell {r},1 text for the row")}{third}</w:tr>')
    grid = '<w:tblGrid>' + '<w:gridCol w:w="2880"/>' * 3 + '</w:tblGrid>'
    return ('<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/><w:tblBorders>'
            + "".join(f'<w:{s} w:val="single" w:sz="4" w:color="808080"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + '</w:tblBorders></w:tblPr>' + grid + "".join(rows) + '</w:tbl>')


def build(path, n, variant):
    body = "".join(para(f"Filler line {i + 1}") for i in range(n)) + para("The paragraph before the table.") + table(variant) + para("After the table.")
    sect = '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>'
    doc = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="{W}"><w:body>{body}{sect}</w:body></w:document>'
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CT)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", doc)
        z.writestr("word/_rels/document.xml.rels", DOC_RELS)
        z.writestr("word/styles.xml", STYLES)


out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for variant in ("plain", "vmerge"):
    for n in range(38, 52):
        build(os.path.join(out, f"probe-{variant}-{n}.docx"), n, variant)
print(f"wrote {len(os.listdir(out))} probes to {out}")
