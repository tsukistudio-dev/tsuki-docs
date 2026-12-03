# Tasks

Phase 0 - Source audit (in progress)
- [x] Fork + clone upstream at f3d88f5da372
- [x] Read README, AGENTS.md, architecture docs, Cargo workspace, CI workflows
- [x] Verify license (MIT OR Apache-2.0)
- [x] Dispatch baseline CI build of unmodified upstream
- [ ] Verify baseline build artifacts (Windows x64 ZIP)
- [ ] Complete USER_FEEDBACK.md (all listed sources)
- [ ] FEATURE_PARITY_MATRIX.md first assessment

Phase 1 - Critical stability and security
- [ ] #3694 (MCP unconfined file access): code at HEAD refuses unconfined mcp start (#7124);
      confirm with a regression test run, document in MCP_SECURITY_REPORT.md
- [ ] Safe-save / DOCX round-trip audit (crates/docx, crates/docbin)
- [ ] Crash-recovery audit (docs/recovery.md)

Phase 2 - Word compatibility (pagination, typography, styles, lists, tables, floating objects,
Arabic/RTL #66, headers/footers)
Phase 3 - Professional writing (Track Changes, comments, references, fields, equations,
proofing incl. #56 language packs, mail merge, printing, PDF)
Phase 4 - Productivity (brand kits, templates, compare, health check, contract review,
data-driven docs, batch generator, Tsuki Office integration)
Phase 5 - Competitive (Tsuki Designer, one-click redesign, automation, optional AI)
Phase 6 - Release readiness (security review, benchmarks, installer, docs, packaging)
