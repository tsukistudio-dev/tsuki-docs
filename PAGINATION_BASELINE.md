# Pagination baseline (LibreOffice, not Word)

Measured by the `Tsuki pagination` workflow, run https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47229518901 on commit 1b31163f (`tools/tsuki_pagination_check.py`). Tsuki Docs page counts come from the app's own `file.printPdf`; the reference is LibreOffice's PDF export of the same file.

**This is a baseline, not a Word comparison.** LibreOffice paginates differently from Word (line breaking, compatibility options), so a difference here is a lead to investigate, and a match does not show agreement with Word. The documents are the generated stress corpus (`crates/validate/corpus`), not real-world files. `axis-tables` could not be compared: LibreOffice produced no PDF for it (Tsuki Docs laid it out in 1079 pages). Real Word PDFs, when available, replace this reference through `WORD_PDF_DIR`.

**Fonts.** An earlier run (commit edb198b1) was confounded: the runner had no Carlito, so LibreOffice drew the Calibri documents in DejaVu Sans. Those numbers are superseded. This run installs Carlito, Liberation and Caladea, and the last column shows the fonts each PDF used. The English documents now use Carlito on both sides. The RTL fixtures still differ in font (Tsuki Docs: Noto Sans Arabic; LibreOffice: DejaVu Sans), so their equal page counts say little.

**Observation, not a finding.** The English stress documents come out with more pages in Tsuki Docs than in LibreOffice with the same font (for example small-valid 9 against 6, axis-comments 84 against 60). In small-valid, pages 1 to 3 hold about the same amount of text on both sides. Page 4 ends early in Tsuki Docs, after the paragraph that precedes a table with vertically merged cells and a nested table, and the table starts the next page; LibreOffice keeps the paragraph and the start of the table on page 4. Whether that is a Tsuki Docs fault or just LibreOffice's different rule is not established: no Word output was compared. Also, NUMPAGES in the footer reads "of 9" in Tsuki Docs and "of VI" in LibreOffice (a roman page-number format in that section), which is a separate difference worth checking.

4 of 13 comparable documents have the same page count; 1 could not be compared.

| document | Tsuki Docs pages | reference pages | reference | note | fonts used (Tsuki Docs / reference) |
|---|---|---|---|---|---|
| axis-comments | 84 | 60 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-fields-math | 65 | 54 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-media | 64 | 56 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-numbering | 65 | 60 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-revisions | 93 | 90 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-sections | 46 | 47 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-styles | 59 | 48 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| axis-tables | 1079 | None | libreoffice | differs | Carlito,DejaVuMathTeXGyre /  |
| monster | 312 | 271 | libreoffice | differs | Carlito,DejaVuMathTeXGyre,LiberationSerif / Carlito |
| small-valid | 9 | 6 | libreoffice | differs | Carlito,DejaVuMathTeXGyre / Carlito |
| rtl-letter | 1 | 1 | libreoffice | same | LiberationSans,NotoSansArabic / DejaVuSans,LiberationSans |
| rtl-mixed-scripts | 1 | 1 | libreoffice | same | LiberationSans,NotoSansArabic / DejaVuSans,LiberationSans |
| rtl-report | 1 | 1 | libreoffice | same | NotoSansArabic / DejaVuSans |
| rtl-table-numbers | 1 | 1 | libreoffice | same | NotoSansArabic / DejaVuSans |

## Probe results: a paragraph then a table (LibreOffice baseline)

Run https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47240268070 on commit a73a2e0f. The probes are generated at run time by `tools/tsuki_pagination_fixtures.py`: N one-line paragraphs (N from 38 to 51), a paragraph, then a 3-row table, in two variants (plain, and with the third column one vertically merged cell).

Result: all 28 probes have the same page count in Tsuki Docs and in LibreOffice (1 page up to N=43, 2 pages from N=44, in both variants). The first-page word count also matches exactly for the probes checked (N=44, 46, 48, 50, both variants). So the early page break seen in small-valid does not come from a plain table or a vertically merged cell after a paragraph. The remaining suspects in that document, none tested yet, are the nested table, the endnote and comment marks, the text box, and floating objects. Still a comparison with LibreOffice only, not Word.

## Bisect of small-valid (LibreOffice baseline)

Run https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47246019503 on commit 0b27ee6a. `tools/tsuki_pagination_bisect.py` writes copies of small-valid with one feature removed from `word/document.xml`, at run time.

| variant | Tsuki Docs pages | LibreOffice pages | difference |
|---|---|---|---|
| unchanged | 9 | 6 | 3 |
| no comments marks | 9 | 6 | 3 |
| no nested table | 9 | 6 | 3 |
| no notes references | 9 | 6 | 3 |
| no text boxes | 9 | 6 | 3 |
| no drawings | 7 | 4 | 3 |
| all of the above removed | 5 | 4 | 1 |

No single feature explains the gap: removing any one leaves the difference at 3 pages (drawings take two pages out of both sides). Removing all five leaves 5 against 4. So the extra pages in Tsuki Docs come from several features together, or from something none of the strips touched (section and header/footer layout, fields, tracked changes, the content-control block). This is against LibreOffice only, not Word, so it is not a list of bugs. The next step would be to remove other features (sections and headers, tracked changes, fields) the same way.
