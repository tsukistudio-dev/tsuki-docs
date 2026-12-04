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
- `<Application>` in docProps/app.xml says Tsuki Docs (set through craft-docx `set_application_name`)
  (needs a craft-libs fork, see TASKS.md).
- Arabic/RTL: bidi run tests exist; kashida and RTL-in-HTML are pending upstream (docs/gaps.md).

## Next audit steps
1. The `wordcraft-validate` crate's tests already run in the CI gate (seen in the nextest output of run 47050853208, commit 3a74b5ce, green). The stress-corpus binaries are not committed.
   - **Verified locally 2026-12-03:** `python3 crates/validate/corpus/gen_stress.py --all` reproduces all ten corpus files byte for byte: sizes and SHA-256 match `crates/validate/corpus/MANIFEST.md` exactly (monster 2,866,457 bytes / `70d2ba1a...`, axis-revisions 912,376 / `b48264bb...`, axis-comments 1,019,182 / `8171c0bb...`, axis-numbering 899,180 / `3229c2a6...`, axis-styles 851,202 / `d34e2a81...`, axis-tables 1,331,052 / `63fb1f30...`, axis-media 6,473,197 / `79516cc4...`, axis-sections 876,031 / `f5ef0731...`, axis-fields-math 862,499 / `97a63f04...`, small-valid 647,750 / `65f4b058...`). The generator's own construction check passes on every file: XML parsed, every `r:id` resolved, no content-type gaps, no namespace violations.
   - **Now wired into CI:** `tools/tsuki_corpus_check.py` regenerates the corpus and fails on any byte that differs from the manifest, and the `validate-corpus` job in `.github/workflows/tsuki-checks.yml` then runs `cargo test -p wordcraft-validate --test it corpus_hook` with `WORDCRAFT_VALIDATE_CORPUS` pointed at it, so every by-construction-valid file must validate with no Corrupt/Error finding.
2. Arabic/RTL: `crates/docx/tests/it/bidi.rs` and `bidi_runs.rs` already cover RTL runs and mixed Latin/Hebrew/Arabic text in DOCX round trips. New Rust tests are not added blind: there is no local Rust toolchain, so every added test costs a CI cycle and risks a red gate. Add them in a batch with real Arabic sample documents once there is a way to compare against Word.
3. Safe-save review: temp-file-then-rename behaviour, crash recovery, autosave.
