# DOCX round-trip audit

Status: first pass, 2026-12-03. What the reader and writer guarantee, what the tests hold them to,
and what is still open. Safe-save itself is covered in `SAFE_SAVE_REPORT.md`.

## What a save must preserve

The reader (`crates/docx`) builds a document model; the writer turns that model back into a
package. A save is correct when the second model says the same thing as the first: the same text
in the same order, the same tables and their shapes, the same pictures, the same sections and
styles. Byte-for-byte equality is not the goal (a package may be re-zipped, re-ordered and
re-serialized); the document's meaning is.

## Covered by tests

`crates/docx/tests/it/roundtrip.rs` (about 70 tests) builds a document per feature family, saves it
and reads it back: every character and paragraph property, styles and lists, table merges and
table styles, sections with headers and footers, images, hyperlinks and bookmarks, comments,
footnotes and endnotes, TOC fields, tracked changes and tracked equations, shapes, text boxes, drop
caps, groups and drawing canvases, watermarks, bibliography sources, settings, compatibility mode,
and flat OPC. Two of them go further: `kitchen_sink` combines the families in one document, and
`second_generation_is_stable` asserts that saving what was just saved changes nothing.

`crates/docbin` (the native `.docbin` format) has its own round-trip tests over the same model.

## Added by this audit

`crates/docx/tests/it/corpus_roundtrip.rs` takes the validate corpus instead of purpose-built
fixtures: the ten stress-corpus documents (which combine the families at scale, up to a 6.4 MB
package with 89 parts) and the four Arabic documents, each read, saved, read again and compared on
text, table shapes, media parts and section count. It also asserts that a second save is a fixed
point for a control document, the Arabic report and the Arabic table.

The point is coverage of documents nobody wrote for a test: if a save drops or reorders content on
a document with 1,089 threaded comments or a 40x8 nested table, this test says so, where the
single-property tests cannot.

## Not covered

- **Word as the oracle.** No test compares a saved file against what Word itself would save. The
  fidelity claim is internal: what we read, we write back.
- **Pagination and layout.** Nothing here checks that a saved file paginates the same way; that is
  the renderer's business and is covered (or not) elsewhere.
- **Features the model keeps verbatim.** Custom XML and other passthrough parts are carried, not
  modelled, so the round-trip tests cannot assert much about them beyond survival.
- **Word's own repairs.** A file Word had to repair before opening is not modelled as such.
