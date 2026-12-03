# Tasks

Phase 0 - Source audit (in progress)
- [x] Fork + clone upstream at f3d88f5da372
- [x] Read README, AGENTS.md, architecture docs, Cargo workspace, CI workflows
- [x] Verify license (MIT OR Apache-2.0)
- [x] Dispatch baseline CI build of unmodified upstream
- [ ] Verify baseline build artifacts (Windows x64 ZIP)
- [ ] Complete USER_FEEDBACK.md (all listed sources)
- [x] FEATURE_PARITY_MATRIX.md first assessment: 27 areas, each baseline row citing upstream's own measured docs
      (checked against docs/gaps.md ranks), and the Tsuki Docs column updated where our own verified work changes it

Phase 1 - Critical stability and security
- [x] #3694 (MCP unconfined file access): code at HEAD refuses unconfined mcp start (#7124);
      regression tests green in CI (run 47007348183 and the gate on 5c5b7fa1), and the
      entry-point audit written up in MCP_SECURITY_REPORT.md
- [x] Safe-save / DOCX round-trip audit: SAFE_SAVE_REPORT.md plus ROUNDTRIP_AUDIT.md and the
      corpus round-trip test (corpus_roundtrip.rs), green in the gate on 76fe02e8
- [x] Crash-recovery audit: RECOVERY_AUDIT.md maps each claim in docs/recovery.md to the test
      that holds it (34 recovery tests green in the gate on 76fe02e8), and records what stays
      unverified: Windows power-loss durability, the upstream SIGKILL replay not rerun here,
      and no daily-driver use

Phase 2 - Word compatibility (pagination, typography, styles, lists, tables, floating objects,
Arabic/RTL #66, headers/footers)
Phase 3 - Professional writing (Track Changes, comments, references, fields, equations,
proofing incl. #56 language packs, mail merge, printing, PDF)
Phase 4 - Productivity (brand kits, templates, compare, health check, contract review,
data-driven docs, batch generator, Tsuki Office integration)
Phase 5 - Competitive (Tsuki Designer, one-click redesign, automation, optional AI)
Phase 6 - Release readiness (security review, benchmarks, installer, docs, packaging)

## Rebrand follow-ups (upstream-named strings that remain)

- **craft-libs fork needed**: the LaTeX export header ("% Written by WordCraft",
  from `craft-latex`) and the DOCX `<Application>WordCraft</Application>`
  metadata (from `craft-docx`) are emitted by the external storytold/craft-libs
  git dependency. Changing them needs a tsukistudio-dev fork of craft-libs and a
  Cargo.toml repoint. Decision pending; tests currently assert the old strings.
- **Profile/install dir names stay `WordCraft`/`wordcraft`** (profile_root.rs,
  control-key): keeping them preserves profile compatibility with the upstream
  baseline during development. Revisit before release, with a migration plan.
- **Default track-changes author "WordCraft User"** (engine): placeholder until
  the user sets a name. Low priority.
- **i18n catalogs**: the Arabic (and other) catalogs translate "About WordCraft";
  the new "About Tsuki Docs" key falls back to English until catalogs are updated.

## Open verification (needs a Windows machine)
- Safe save and recovery under crash, antivirus locking, OneDrive placeholders, long paths
  (see SAFE_SAVE_REPORT.md).
