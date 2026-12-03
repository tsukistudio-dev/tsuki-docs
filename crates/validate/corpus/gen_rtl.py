#!/usr/bin/env python3
"""Deterministic Arabic/right-to-left fixture generator for the validate corpus.

Four complete WordprocessingML packages written the way a right-to-left document
arrives from a word processor: Arabic prose with the complex-script font, size,
bold and italic, `w:bidi` paragraphs, `w:rtl` runs, an RTL section, a
`w:bidiVisual` table, Arabic numbering formats, Arabic-Indic and Western digits,
Latin embedded in Arabic, and the directional marks (RLM/LRM) real Arabic text
carries.

These are inputs, not stress files: small, committed, and stable. They serve two
purposes:
  - `wordcraft-validate` must PASS every one of them (they are valid by
    construction, audited the same way as the stress corpus);
  - `crates/docx/tests/it/rtl_documents.rs` reads them through the reader and
    asserts the Arabic text, direction and structure survive a save.

Deterministic: pinned zip timestamps, no RNG, so the same source reproduces the
same bytes. `tools/tsuki_rtl_check.py` regenerates into a temporary directory and
compares byte for byte, so a fixture edited by hand or a generator change that was
not re-run fails CI.

Usage:
  python3 gen_rtl.py              # write rtl/*.docx beside this script
  python3 gen_rtl.py --out DIR    # write elsewhere (used by the check script)
"""
import argparse
import hashlib
import os
import sys

import gen_stress as gs

HERE = os.path.dirname(os.path.abspath(__file__))
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_ATTRS = f'xmlns:w="{W_NS}" xmlns:r="{R_NS}"'
CT = "application/vnd.openxmlformats-officedocument"
DEFAULT_DATE = "2026-12-03T09:00:00Z"

# --------------------------------------------------------------- small helpers
def esc(s):
    """Escape XML text content."""
    return gs.esc(s)


def rpr(rtl=True, bold=False, italic=False, size_cs=None, font_cs="Traditional Arabic", lang_bidi="ar-EG"):
    """Run properties for Arabic (complex-script) text, in CT_RPr sequence order."""
    out = []
    if font_cs:
        out.append(f'<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="{gs.esca(font_cs)}"/>')
    if bold:
        out.append("<w:b/><w:bCs/>")
    if italic:
        out.append("<w:i/><w:iCs/>")
    if size_cs:
        out.append(f'<w:sz w:val="{int(size_cs * 2)}"/><w:szCs w:val="{int(size_cs * 2)}"/>')
    if rtl:
        out.append("<w:rtl/><w:cs/>")
    out.append(f'<w:lang w:val="en-US" w:bidi="{lang_bidi}"/>')
    return "<w:rPr>" + "".join(out) + "</w:rPr>"


def run(text, rtl=True, **kw):
    """A single run of Arabic (or embedded Latin) text."""
    return f'<w:r>{rpr(rtl=rtl, **kw)}<w:t xml:space="preserve">{esc(text)}</w:t></w:r>'


def para(runs, style=None, bidi=True, align=None, num=None, extra_ppr="", keep_next=False):
    """A paragraph; `runs` is one run string or a list of them."""
    ppr = []
    if style:
        ppr.append(f'<w:pStyle w:val="{style}"/>')
    if keep_next:
        ppr.append("<w:keepNext/>")
    if num:
        ppr.append(f'<w:numPr><w:ilvl w:val="0"/><w:numId w:val="{num}"/></w:numPr>')
    if bidi:
        ppr.append("<w:bidi/>")
    ppr.append(extra_ppr)
    if align:
        ppr.append(f'<w:jc w:val="{align}"/>')
    body = "".join(runs) if isinstance(runs, (list, tuple)) else runs
    return f"<w:p><w:pPr>{''.join(ppr)}</w:pPr>{body}</w:p>"


def field(instr, result):
    """A complex field (PAGE, NUMPAGES) as Word writes it."""
    return (
        f'<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
        f'<w:r><w:instrText xml:space="preserve"> {instr} </w:instrText></w:r>'
        f'<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        f'<w:r>{rpr()}<w:t>{result}</w:t></w:r>'
        f'<w:r><w:fldChar w:fldCharType="end"/></w:r>'
    )


def sectpr(header_rid=None, footer_rid=None, bidi=True):
    """Section properties: page size, margins, RTL section direction."""
    refs = ""
    if header_rid:
        refs += f'<w:headerReference w:type="default" r:id="{header_rid}"/>'
    if footer_rid:
        refs += f'<w:footerReference w:type="default" r:id="{footer_rid}"/>'
    bidi_xml = "<w:bidi/>" if bidi else ""
    return (
        f"<w:sectPr>{refs}"
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/>'
        f"{bidi_xml}"
        '<w:docGrid w:linePitch="360"/>'
        "</w:sectPr>"
    )


def cell(text, width, bold=False, align=None, shade=None):
    """A table cell holding one Arabic paragraph."""
    tcpr = f'<w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>'
    if shade:
        tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{shade}"/>'
    tcpr += "</w:tcPr>"
    return f"<w:tc>{tcpr}{para(run(text, bold=bold), align=align)}</w:tc>"


def table(rows, widths, bidi_visual=True):
    """A table; `bidi_visual` puts the first logical column at the right edge."""
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    visual = "<w:bidiVisual/>" if bidi_visual else ""
    body = ""
    for row in rows:
        cells = "".join(cell(*c) for c in row)
        body += f"<w:tr>{cells}</w:tr>"
    return (
        f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/>{visual}'
        f'<w:tblW w:w="{sum(widths)}" w:type="dxa"/>'
        '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/>'
        f"</w:tblPr><w:tblGrid>{grid}</w:tblGrid>{body}</w:tbl>"
    )


# ------------------------------------------------------------------- the parts
STYLES = (
    f'{gs.XML_DECL}<w:styles {NS_ATTRS}>'
    "<w:docDefaults>"
    '<w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Traditional Arabic"/>'
    '<w:sz w:val="22"/><w:szCs w:val="24"/><w:lang w:val="en-US" w:bidi="ar-EG"/></w:rPr></w:rPrDefault>'
    '<w:pPrDefault><w:pPr><w:spacing w:after="160" w:line="259" w:lineRule="auto"/><w:bidi/></w:pPr></w:pPrDefault>'
    "</w:docDefaults>"
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
    '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:bidi/><w:jc w:val="center"/><w:outlineLvl w:val="0"/></w:pPr>'
    '<w:rPr><w:b/><w:bCs/><w:sz w:val="44"/><w:szCs w:val="48"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Subtitle"><w:name w:val="Subtitle"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:bidi/><w:jc w:val="center"/></w:pPr>'
    '<w:rPr><w:i/><w:iCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:bidi/><w:spacing w:before="240" w:after="120"/>'
    '<w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:bCs/><w:sz w:val="32"/><w:szCs w:val="32"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:bidi/><w:spacing w:before="200" w:after="100"/>'
    '<w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:bCs/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:bidi/><w:ind w:right="720"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Header"><w:name w:val="header"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:bidi/><w:jc w:val="right"/></w:pPr><w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:bidi/><w:jc w:val="center"/></w:pPr><w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
    '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/>'
    '<w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:top w:w="0" w:type="dxa"/>'
    '<w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/>'
    "</w:tblCellMar></w:tblPr></w:style>"
    '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/>'
    '<w:pPr><w:bidi/></w:pPr><w:tblPr><w:tblBorders>'
    '<w:top w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    '<w:left w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    '<w:right w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
    "</w:tblBorders></w:tblPr></w:style>"
    "</w:styles>"
)

NUMBERING = (
    f'{gs.XML_DECL}<w:numbering {NS_ATTRS}>'
    # Arabic alphabetic list: أ) ب) ج) — what an Arabic word processor offers as "أبجد".
    '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/>'
    '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="arabicAlpha"/><w:lvlText w:val="%1)"/>'
    '<w:lvlJc w:val="right"/><w:pPr><w:bidi/><w:ind w:right="360" w:hanging="360"/></w:pPr>'
    '<w:rPr><w:rtl/><w:cs/><w:szCs w:val="24"/></w:rPr></w:lvl></w:abstractNum>'
    # Western decimal numbering, right-aligned in a right-to-left list.
    '<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="singleLevel"/>'
    '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/>'
    '<w:lvlJc w:val="right"/><w:pPr><w:bidi/><w:ind w:right="360" w:hanging="360"/></w:pPr>'
    '<w:rPr><w:rtl/><w:cs/></w:rPr></w:lvl></w:abstractNum>'
    '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    '<w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num>'
    "</w:numbering>"
)

SETTINGS = (
    f'{gs.XML_DECL}<w:settings {NS_ATTRS}>'
    '<w:zoom w:percent="100"/>'
    '<w:defaultTabStop w:val="720"/>'
    '<w:characterSpacingControl w:val="doNotCompress"/>'
    '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
    '<w:themeFontLang w:val="en-US" w:bidi="ar-EG"/>'
    "</w:settings>"
)

FONT_TABLE = (
    f'{gs.XML_DECL}<w:fonts {NS_ATTRS}>'
    '<w:font w:name="Arial"><w:charset w:val="00"/><w:family w:val="swiss"/><w:pitch w:val="variable"/></w:font>'
    '<w:font w:name="Traditional Arabic"><w:charset w:val="B2"/><w:family w:val="roman"/>'
    '<w:pitch w:val="variable"/></w:font>'
    "</w:fonts>"
)


def core(title, subject):
    """docProps/core.xml, as a right-to-left document carries it."""
    return (
        f'{gs.XML_DECL}<cp:coreProperties '
        'xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f"<dc:title>{esc(title)}</dc:title><dc:subject>{esc(subject)}</dc:subject>"
        "<dc:creator>مصطفى أمين</dc:creator><cp:lastModifiedBy>مصطفى أمين</cp:lastModifiedBy>"
        '<cp:revision>3</cp:revision>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{DEFAULT_DATE}</dcterms:created>'
        f'<dcterms:modified xsi:type="dcterms:W3CDTF">{DEFAULT_DATE}</dcterms:modified>'
        "<cp:language>ar-EG</cp:language>"
        "</cp:coreProperties>"
    )


def app():
    """docProps/app.xml."""
    return (
        f'{gs.XML_DECL}<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        "<Application>Microsoft Office Word</Application><DocSecurity>0</DocSecurity>"
        "<ScaleCrop>false</ScaleCrop><Company></Company><LinksUpToDate>false</LinksUpToDate>"
        "<SharedDoc>false</SharedDoc><HyperlinksChanged>false</HyperlinksChanged>"
        "<AppVersion>16.0000</AppVersion></Properties>"
    )


def package(body, header=None, footer=None, title="", subject=""):
    """Assemble a complete package: content types, rels, document, styles, and friends."""
    doc_rels = gs.Rels()
    doc_rels.add(gs.REL + "/styles", "styles.xml")
    doc_rels.add(gs.REL + "/numbering", "numbering.xml")
    doc_rels.add(gs.REL + "/settings", "settings.xml")
    doc_rels.add(gs.REL + "/fontTable", "fontTable.xml")
    header_rid = doc_rels.add(gs.REL + "/header", "header1.xml") if header else None
    footer_rid = doc_rels.add(gs.REL + "/footer", "footer1.xml") if footer else None

    overrides = [
        ("/word/document.xml", f"{CT}.wordprocessingml.document.main+xml"),
        ("/word/styles.xml", f"{CT}.wordprocessingml.styles+xml"),
        ("/word/numbering.xml", f"{CT}.wordprocessingml.numbering+xml"),
        ("/word/settings.xml", f"{CT}.wordprocessingml.settings+xml"),
        ("/word/fontTable.xml", f"{CT}.wordprocessingml.fontTable+xml"),
        ("/docProps/core.xml", "application/vnd.openxmlformats-package.core-properties+xml"),
        ("/docProps/app.xml", "application/vnd.openxmlformats-officedocument.extended-properties+xml"),
    ]
    if header:
        overrides.append(("/word/header1.xml", f"{CT}.wordprocessingml.header+xml"))
    if footer:
        overrides.append(("/word/footer1.xml", f"{CT}.wordprocessingml.footer+xml"))
    ct = (
        f'{gs.XML_DECL}<Types xmlns="{gs.CT_NS}">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        + "".join(f'<Override PartName="{p}" ContentType="{t}"/>' for p, t in overrides)
        + "</Types>"
    )

    root_rels = gs.Rels()
    root_rels.add(gs.REL + "/officeDocument", "word/document.xml")
    root_rels.add(gs.PKG_REL + "/metadata/core-properties", "docProps/core.xml")
    root_rels.add(gs.REL + "/extended-properties", "docProps/app.xml")

    document = f'{gs.XML_DECL}<w:document {NS_ATTRS}><w:body>{body}</w:body></w:document>'

    parts = {
        "[Content_Types].xml": ct.encode("utf-8"),
        "_rels/.rels": root_rels.render().encode("utf-8"),
        "word/document.xml": document.encode("utf-8"),
        "word/_rels/document.xml.rels": doc_rels.render().encode("utf-8"),
        "word/styles.xml": STYLES.encode("utf-8"),
        "word/numbering.xml": NUMBERING.encode("utf-8"),
        "word/settings.xml": SETTINGS.encode("utf-8"),
        "word/fontTable.xml": FONT_TABLE.encode("utf-8"),
        "docProps/core.xml": core(title, subject).encode("utf-8"),
        "docProps/app.xml": app().encode("utf-8"),
    }
    if header:
        parts["word/header1.xml"] = f'{gs.XML_DECL}<w:hdr {NS_ATTRS}>{header}</w:hdr>'.encode("utf-8")
    if footer:
        parts["word/footer1.xml"] = f'{gs.XML_DECL}<w:ftr {NS_ATTRS}>{footer}</w:ftr>'.encode("utf-8")
    return parts


# ------------------------------------------------------------------ fixtures
def rtl_report():
    """An Arabic quarterly report: headings, justified body text, two lists, RTL header/footer."""
    header = para([run("تقرير الأداء الربعي — سري", bold=True)], style="Header")
    footer = para([run("صفحة "), field("PAGE", "1"), run(" من "), field("NUMPAGES", "4")], style="Footer")
    body = "".join(
        [
            para([run("تقرير الأداء الربعي", bold=True, size_cs=22)], style="Title"),
            para([run("إدارة التخطيط والمتابعة — الربع الرابع ٢٠٢٦", italic=True)], style="Subtitle"),
            para([run("١. ملخص تنفيذي", bold=True)], style="Heading1"),
            para(
                [
                    run(
                        "شهد الربع الرابع نموًّا في الإيرادات بنسبة 12.4% مقارنة بالربع الثالث، "
                        "مع ارتفاع عدد المستخدمين النشطين إلى 48,300 مستخدم. وجاء هذا النمو من السوق "
                        "المحلي بشكل أساسي، بينما ظلّ الأداء في الأسواق الخارجية دون المستهدف."
                    )
                ],
                align="both",
            ),
            para(
                [
                    run(
                        "أُنجزت خطة التوطين بنسبة 80%، وتأجّل إطلاق النسخة الثانية إلى الربع الأول من "
                        "العام القادم بسبب ضيق الوقت في فريق ضمان الجودة."
                    )
                ],
                align="both",
            ),
            para([run("٢. أبرز المؤشرات", bold=True)], style="Heading1"),
            para([run("نمو الإيرادات: 12.4%")], style="ListParagraph", num="1"),
            para([run("هامش الربح الإجمالي: 38.6%")], style="ListParagraph", num="1"),
            para([run("معدل الاحتفاظ بالعملاء: 91.2%")], style="ListParagraph", num="1"),
            para([run("٣. التوصيات", bold=True)], style="Heading1"),
            para(
                [run("تثبيت ميزانية التسويق عند مستواها الحالي حتى نهاية الربع الأول.")],
                style="ListParagraph",
                num="2",
            ),
            para(
                [run("إعادة توزيع اثنين من مطوري الفريق على مسار ضمان الجودة قبل الإطلاق.")],
                style="ListParagraph",
                num="2",
            ),
            para(
                [run("مراجعة أسعار السوق الخارجي في فبراير، ورفع تقرير مستقل عنها.")],
                style="ListParagraph",
                num="2",
            ),
            sectpr(header_rid="rId5", footer_rid="rId6"),
        ]
    )
    return package(body, header=header, footer=footer, title="تقرير الأداء الربعي", subject="الربع الرابع ٢٠٢٦")


def rtl_letter():
    """A formal Arabic letter: right-aligned lines, an embedded Latin email and phone, a signature."""
    body = "".join(
        [
            para([run("شركة تسوكي للبرمجيات", bold=True, size_cs=18)], style="Title"),
            para([run("التاريخ: ٣ ديسمبر ٢٠٢٦")], align="right"),
            para([run("الرقم المرجعي: TS-2026-0412")], align="right"),
            para([run("إلى: السيد المدير التنفيذي لشركة النيل للتجارة")], align="right"),
            para([run("تحية طيبة وبعد،")], align="right"),
            para(
                [
                    run(
                        "يسرّنا أن نُحيطكم علمًا بأن النسخة الأولى من برنامجنا قد اكتملت، وأن فريق "
                        "التطوير بدأ مرحلة الاختبار الداخلي. ونودّ أن نُطلعكم على الخطوات القادمة قبل "
                        "إعلان الموعد النهائي."
                    )
                ],
                align="both",
            ),
            para(
                [
                    run(
                        "نرجو التكرّم بمراجعة الملحق المرفق وإبداء الملاحظات في موعد أقصاه الخامس عشر "
                        "من الشهر الجاري، حتى يتسنّى لنا مراعاة تعديلاتكم قبل الإصدار."
                    )
                ],
                align="both",
            ),
            # Latin text inside an Arabic paragraph: the phone and the address keep their own direction.
            para(
                [
                    run("للتواصل: هاتف "),
                    run("01001234567", rtl=False, font_cs=None),
                    run(" — بريد إلكتروني: "),
                    run("info@example.com", rtl=False, font_cs=None),
                ],
                align="right",
            ),
            para([run("وتفضلوا بقبول فائق الاحترام،")], align="right"),
            para([run("مصطفى أمين", bold=True)], align="right"),
            para([run("مدير التطوير")], align="right"),
            sectpr(),
        ]
    )
    return package(body, title="خطاب رسمي", subject="خطاب إلى شركة النيل للتجارة")


def rtl_table_numbers():
    """A right-to-left table with Arabic-Indic and Western digits, and a totals row."""
    rows = [
        [
            (("البند", 2800, True, "center", "D9E2F3")),
            (("الكمية", 1400, True, "center", "D9E2F3")),
            (("سعر الوحدة (ج.م)", 2200, True, "center", "D9E2F3")),
            (("الإجمالي (ج.م)", 2200, True, "center", "D9E2F3")),
        ],
        [
            ("أجهزة حاسب محمولة", 2800, False, None, None),
            ("١٢", 1400, False, "center", None),
            ("18,500", 2200, False, "left", None),
            ("222,000", 2200, False, "left", None),
        ],
        [
            ("شاشات عرض 27 بوصة", 2800, False, None, None),
            ("٢٤", 1400, False, "center", None),
            ("7,250", 2200, False, "left", None),
            ("174,000", 2200, False, "left", None),
        ],
        [
            ("كراسي مكتبية", 2800, False, None, None),
            ("30", 1400, False, "center", None),
            ("3,100", 2200, False, "left", None),
            ("93,000", 2200, False, "left", None),
        ],
        [
            ("الإجمالي", 2800, True, None, "F2F2F2"),
            ("", 1400, False, None, "F2F2F2"),
            ("", 2200, False, None, "F2F2F2"),
            ("489,000", 2200, True, "left", "F2F2F2"),
        ],
    ]
    body = "".join(
        [
            para([run("مشتريات الربع الرابع", bold=True, size_cs=18)], style="Heading1"),
            para(
                [run("يوضّح الجدول التالي المشتريات المعتمدة للربع الرابع، والأسعار بالجنيه المصري.")],
                align="both",
            ),
            table(rows, [2800, 1400, 2200, 2200]),
            para([run("ملاحظة: الأرقام العربية-الهندية (١٢، ٢٤) مستخدمة في عمود الكمية كما وردت من إدارة المخازن.")], align="both"),
            para([run("أُعدّ هذا الجدول بتاريخ ٣ ديسمبر ٢٠٢٦.")], align="right"),
            sectpr(),
        ]
    )
    return package(body, title="مشتريات الربع الرابع", subject="جدول المشتريات")


def rtl_mixed_scripts():
    """Arabic and English in one right-to-left section, with directional marks and mirrored brackets."""
    body = "".join(
        [
            para([run("دليل التشغيل السريع", bold=True, size_cs=20)], style="Heading1"),
            para(
                [
                    run(
                        "يعمل البرنامج على ثلاثة أنظمة: ويندوز وماك ولينكس، ويُبنى تلقائيًّا عبر "
                        "GitHub Actions في كل مرة يُدفع فيها تغيير إلى الفرع الرئيسي."
                    )
                ],
                align="both",
            ),
            # An English paragraph inside the same right-to-left section.
            para(
                [
                    run(
                        "The same document can hold a left-to-right paragraph: this one is English, "
                        "and it keeps its own direction inside the right-to-left section.",
                        rtl=False,
                        font_cs=None,
                    )
                ],
                bidi=False,
                align="left",
            ),
            para(
                [
                    run(
                        "لتنزيل النسخة: افتح الرابط (https://example.com/tsuki) ثم اختر النظام المناسب "
                        "لك (Windows أو macOS أو Linux)."
                    )
                ],
                align="both",
            ),
            # Directional marks: RLM (U+200F) around an embedded Latin number, LRM (U+200E) inside Arabic.
            para(
                [
                    run("نسبة الإنجاز "),
                    run("\u200f92%\u200f"),
                    run(" حسب تقرير الأسبوع "),
                    run("\u200eW49\u200e"),
                    run(" المنتهي."),
                ],
                align="right",
            ),
            para([run("شروط الاستخدام", bold=True)], style="Heading2"),
            para([run("يُمنع إعادة توزيع النسخة التجريبية دون إذن كتابي مسبق.")], style="ListParagraph", num="2"),
            para([run("تُحفظ البيانات محليًّا على جهاز المستخدم ولا تُرسل إلى أي خادم.")], style="ListParagraph", num="2"),
            sectpr(),
        ]
    )
    return package(body, title="دليل التشغيل السريع", subject="مستند مختلط العربية والإنجليزية")


FIXTURES = [
    ("rtl-report.docx", rtl_report),
    ("rtl-letter.docx", rtl_letter),
    ("rtl-table-numbers.docx", rtl_table_numbers),
    ("rtl-mixed-scripts.docx", rtl_mixed_scripts),
]


def build(out_dir):
    """Write every fixture into `out_dir`; return [(name, size, sha256)]."""
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for name, make in FIXTURES:
        parts = make()
        path = os.path.join(out_dir, name)
        size = gs.write_docx(parts, path)
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        chk = gs.check_file(path)
        if not chk["ok"]:
            sys.exit(f"{name}: construction audit failed: {chk}")
        rows.append((name, size, digest, chk["parts"]))
    return rows


def main(argv=None):
    """Entry point: build into --out (default rtl/ beside this script)."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "rtl"))
    args = ap.parse_args(argv)
    for name, size, digest, parts in build(args.out):
        print(f"OK {name}: {size} bytes, {parts} parts, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
