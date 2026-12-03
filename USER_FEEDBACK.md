# User feedback research

Scope: confirmed user-reported problems with WordCraft, from the upstream issue tracker,
upstream docs, and public discussions. "Reproducible at HEAD" is only marked after an actual
test; nothing below is assumed fixed or broken without evidence.

## GitHub issues

### #66 - Full Arabic and RTL Support (OPEN)
- Source: https://github.com/storytold/wordcraft/issues/66
- Reported: 2026-10-09. Comments: 10. Status: open.
- Severity: High for Arabic users (Tsuki Docs targets Arabic as first-class).
- Summary: asks for complete RTL support: mirrored RTL interface, correct Arabic shaping and
  bidi handling, RTL paragraphs/tables/lists, natural cursor movement, RTL keyboard workflows.
- Expected (Word): full RTL document and UI support. Actual (WordCraft): partial; see
  docs/localization-parity.md for the measured state.
- Plan: audit current RTL/shaping code (crates/layout, crates/render, ui-egui), test with
  Arabic-only, mixed Arabic-English, and Arabic table documents; fix reproducible gaps first.

### #56 - Language pack issue (OPEN)
- Source: https://github.com/storytold/wordcraft/issues/56
- Reported: 2026-10-09. Comments: 2. Status: open.
- Severity: High for non-English UI users.
- Summary: "Wordcraft wasn't able to change to other languages to be used normally like Arabic."
  UI language switching appears broken or incomplete for Arabic.
- Plan: reproduce via the i18n audit tooling (crates/ui-egui/src/i18n), check craft-i18n pin
  (craft-i18n.rev = 217f4130d7d3), fix and add regression coverage.

### #3694 - [WC-01a] Headless `wordcraft-cli mcp` gives agents unconfined file access unless roots are passed (OPEN)
- Source: https://github.com/storytold/wordcraft/issues/3694
- Reported: 2026-10-22 (re-filed from an audit at eae2421; earlier #2745/#2779 closed unfixed).
- Severity: High (security).
- Summary: without --automation-read-root/--automation-write-root, every file read/write check
  passed, so a headless MCP session had unconfined filesystem access.
- Current code check (2026-12-03, at f3d88f5): apps/wordcraft-cli/src/main.rs now REFUSES to
  start `mcp` without both roots ("Shared rule 18 (#7124)"), and refuses `--connect` outright
  because the desktop app's control channel is not confined yet (#3695, #5819).
  crates/engine/src/file_access.rs still documents "without roots nothing is checked", which is
  now unreachable through the mcp entry point.
- Verification needed: run the CLI without roots and confirm refusal; add/confirm a regression
  test; check no other agent entry point bypasses confinement. See MCP_SECURITY_REPORT.md.

## Upstream documentation
- docs/gaps.md - upstream's own ranked list of where WordCraft falls short of Word.
- docs/localization-parity.md - measured localization parity vs Word (what ships, what doesn't).
- docs/file-format-parity.md, docs/layout-parity.md, docs/ui-parity.md - parity audits.
These are the baseline for FEATURE_PARITY_MATRIX.md.

## Public discussions (listed in the spec; review pending)
- reddit.com/r/software/comments/1x4vrf4 (viability thread)
- reddit.com/r/ArtCraftAI/comments/1xg2t81, 1xnrm6y, 1xhoa9z, 1y5d3m6
Rule: treat discussion claims as leads; only reproducible problems become work items.

## Upstream gap audit highlights (docs/gaps.md, measured 2026-11-04)
- Rank 1: DOCX never tested on a real-world corpus; no Word page-by-page comparison exists.
  Tsuki Docs must build that harness and corpus (spec sections 8, 62).
- Rank 3: field crashes still open upstream: #170 (startup crash, Intel UHD), #979 (macOS
  12.7.6 Intel), #59 (freeze, Thai fonts), #31 (font selector freeze), #142 (broken shape
  tool). These are P0 candidates; reproduction needed before any fix claim.
- Rank 4: pagination differs from Word; Aptos has no metric-matched substitute.
- Rank 16: RTL completeness - kashida missing, RTL in HTML/ODT/RTF pending merge (#2695),
  six older RTL reports (#211, #199, #66, #63, #48, #19) need re-verification.
- Rank 11: Arabic UI landed (#1195, mirrored shell) but issue #56 says language switching
  fails in practice - reproduce before assuming the landed feature works.
