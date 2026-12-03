# DOCX_COMPATIBILITY

Updated 2026-12-03. Evidence-based; untested items are marked.

## What exists (verified by reading the repository and CI)
- Reader and writer: `crates/docx` (WordprocessingML, ECMA-376), delegating to the external
  `craft-docx` crate and adapting to the application model (`model_bridge.rs`).
- Test coverage in this crate: 51 integration test files under `crates/docx/tests/it` and about
  463 `#[test]` functions in the crate. Areas covered by file name include round trip, passthrough
  of unknown parts, bidi runs, comments and notes, content controls, custom XML, text boxes,
  VML shapes, strict drawings, malformed input, missing pictures, section properties (text
  direction, vertical alignment, line numbering, page number type, form protection), privacy,
  alt chunks, glossary, citations, TOC ranges.
- Encryption: password-protected DOCX read/write (`encrypt`, `check_password`, `decrypt`).
- `crates/validate` holds a Word-compatibility corpus with EVIDENCE.md and MANIFEST.md.

## CI evidence
- The full workspace test run (nextest, 6046 tests) passes on commit cc8fbc5b and later
  (CI gate run 47035635989; tip 2e08cd58 run 47043159416).
- Tests assert behaviour against fixtures, not against real Microsoft Word. No test in this
  fork opens a file in Word.

## Known gaps and limits (not yet verified by us)
- Round-trip fidelity against real Word documents is **untested by us**: no Word, no Windows
  machine. Upstream fixtures are the only evidence.
- `<Application>` in docProps/app.xml is written by `craft-docx` and still says WordCraft
  (needs a craft-libs fork, see TASKS.md).
- Arabic/RTL: bidi run tests exist; kashida and RTL-in-HTML are pending upstream (docs/gaps.md).

## Next audit steps
1. The `wordcraft-validate` crate's tests already run in the CI gate (seen in the nextest output of run 47050853208, commit 3a74b5ce, green). The stress-corpus binaries are not committed; regenerating them with `gen_stress.py --all` and checking against MANIFEST.md is not yet wired into CI.
2. Arabic/RTL: `crates/docx/tests/it/bidi.rs` and `bidi_runs.rs` already cover RTL runs and mixed Latin/Hebrew/Arabic text in DOCX round trips. New Rust tests are not added blind: there is no local Rust toolchain, so every added test costs a CI cycle and risks a red gate. Add them in a batch with real Arabic sample documents once there is a way to compare against Word.
3. Safe-save review: temp-file-then-rename behaviour, crash recovery, autosave.
