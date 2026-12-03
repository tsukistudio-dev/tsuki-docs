# Pagination baseline (LibreOffice, not Word)

Measured by the `Tsuki pagination` workflow, run https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47219658223 on commit edb198b1 (`tools/tsuki_pagination_check.py`). Tsuki Docs page counts come from the app's own `file.printPdf`; the reference is LibreOffice 's PDF export of the same file.

**This is a baseline, not a Word comparison.** LibreOffice paginates differently from Word (fonts, compatibility options, line breaking), so a difference here is a lead to investigate, and a match does not show agreement with Word. The documents are the generated stress corpus (`crates/validate/corpus`), not real-world files, so the page counts say little about everyday documents. `axis-tables` could not be compared: LibreOffice produced no PDF for it (Tsuki Docs laid it out in 1102 pages). Real Word PDFs, when available, replace this reference through `WORD_PDF_DIR`.

4 of 13 comparable documents have the same page count; 1 could not be compared.

| document | Tsuki Docs pages | reference pages | reference | note |
|---|---|---|---|---|
| axis-comments | 92 | 70 | libreoffice | differs |
| axis-fields-math | 63 | 60 | libreoffice | differs |
| axis-media | 66 | 62 | libreoffice | differs |
| axis-numbering | 67 | 69 | libreoffice | differs |
| axis-revisions | 96 | 104 | libreoffice | differs |
| axis-sections | 47 | 54 | libreoffice | differs |
| axis-styles | 62 | 56 | libreoffice | differs |
| axis-tables | 1102 | None | libreoffice | differs |
| monster | 319 | 317 | libreoffice | differs |
| small-valid | 10 | 6 | libreoffice | differs |
| rtl-letter | 1 | 1 | libreoffice | same |
| rtl-mixed-scripts | 1 | 1 | libreoffice | same |
| rtl-report | 1 | 1 | libreoffice | same |
| rtl-table-numbers | 1 | 1 | libreoffice | same |
