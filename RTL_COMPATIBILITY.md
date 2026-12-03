# RTL_COMPATIBILITY

Status: first assessment, 2026-12-03. Every claim below names the test or fixture that holds it.
Anything not listed is untested, and says so.

## What is verified

### Reading right-to-left documents

- Paragraph and run direction (`w:bidi`, `w:rtl`, `w:cs`), the complex-script font, size, bold and
  italic, the bidi language, and the resolved complex-script formatting Persian text is drawn with:
  `crates/docx/tests/it/bidi.rs`, `crates/docx/tests/it/bidi_runs.rs`,
  `crates/docx/tests/it/complex_script_inheritance.rs`.
- Section direction (`w:sectPr/w:bidi`) and `w:textDirection`, including writing both back in
  schema order: `crates/docx/tests/it/section_text_direction.rs`.
- Whole Arabic documents, not just markup fragments: the four fixtures in
  `crates/validate/corpus/rtl/` (report, formal letter, right-to-left table, mixed scripts), read
  and saved by `crates/docx/tests/it/rtl_documents.rs`. They cover Arabic prose with the
  complex-script font, Arabic-alphabetic and Western numbering, Arabic-Indic digits beside Western
  ones, Latin phone numbers and email addresses inside Arabic lines, directional marks (RLM/LRM),
  mirrored brackets, and an English paragraph inside a right-to-left section.
- The structural validator passes all four fixtures: the `validate-corpus` job in
  `.github/workflows/tsuki-checks.yml` runs `wordcraft-validate` over `crates/validate/corpus/rtl`,
  and `tools/tsuki_rtl_check.py` holds the committed bytes to the generator.

### A real consumer opens them

- LibreOffice 7.3.7.2 (headless, Linux) opens all four and converts them to PDF with the Arabic
  text, the right-to-left layout, the table's column order and both digit sets intact. The rendered
  pages were inspected, not just the exit code. Recorded in `crates/validate/corpus/EVIDENCE.md`.

## What is not verified

- Desktop Word and Word for the web have not opened these fixtures. No claim is made about them.
- The renderer's own drawing of Arabic is not covered by these fixtures: line breaking and bidi
  reordering have unit tests in `crates/layout/src/tests/bidi.rs` that run in the CI gate, but no
  pixel-level comparison against a reference renderer exists.
- Kashida justification, Arabic ligature shaping, automatic Arabic-Indic digit substitution and
  Arabic-aware number formatting are untested.
- PDF export of an Arabic document has not been compared against a reference.
- The mirrored interface (Arabic UI) is exercised by hand only; there is no automated test of the
  mirrored layout.
