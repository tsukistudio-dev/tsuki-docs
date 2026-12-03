# Project status
Updated 2026-12-03 (EET). Only verified items are marked done.

- [x] Spec received and verified: 68/68 sections present (see MASTER_REQUIREMENTS.md)
- [x] Upstream audited: storytold/wordcraft, HEAD f3d88f5da372 (2026-12-03), workspace version 0.18.1,
      latest published release v0.19.1-nightly.20261201 (nightly series; no newer stable tag)
- [x] License verified: MIT OR Apache-2.0, LICENSE-MIT / LICENSE-APACHE / NOTICE / ATTRIBUTION.md present
- [x] Fork: https://github.com/tsukistudio-dev/tsuki-docs (fork of storytold/wordcraft)
- [x] Baseline Windows x64 build dispatched in CI (run 47006433099, unmodified upstream HEAD)
- [x] Baseline build VERIFIED (run 47006433099): Windows x86_64 nightly ZIP (106.9 MB) and
      Linux x86_64 tar (115.2 MB) built from unmodified upstream, packaging + signing contract
      tests passed; macOS job cancelled by the platform pre-steps (not a code failure)
- [x] Rebrand build VERIFIED (run 47025380119, commit 2ad305b9): Windows x86_64 nightly ZIP
      (106.9 MB) and Linux x86_64 tar (115.2 MB) green; macOS cancelled by platform pre-steps.
      wordcraft.exe inspected from the artifact: ProductName "Tsuki Docs Nightly",
      FileDescription "Tsuki Docs Nightly word processor", copyright "Tsuki Studio and the
      WordCraft authors", and all nine embedded icon frames byte-identical to the committed
      Tsuki nightly wordcraft-nightly.ico (16-256 px)
- [x] Icon pipeline through the packaging contract (run 47023369229 Packaging lint green):
      stable renders regenerated from the Tsuki SVG masters in the exact container formats,
      nightly set derived by the committed generator (recolor math extended from upstream's
      flat 3-colour palette to the Tsuki palette so the gold crescent survives),
      nightly-provenance.json regenerated; nightly-icons-tests.py 4/4
- [x] #3694 MCP confinement regression tests GREEN in CI (run 47007348183, 3/3 passed)
- [x] Rebrand to Tsuki Docs (name, icon, About, installer identity, PDF/MCP/sample metadata).
      Remaining upstream names (tracked in TASKS.md): LaTeX header and DOCX <Application>
      (external craft-libs dependency), profile/install dir names, default author name,
      i18n catalog entries for the new About label
- [ ] USER_FEEDBACK.md full research pass (issues, Reddit, HN, docs/gaps.md)
- [ ] P0/P1 fixes per TASKS.md

Build environment: no local Rust toolchain (1 CPU / 2 GB RAM sandbox); all compiles run in
GitHub Actions on the fork. No Windows machine available for manual testing; Windows behavior
is verified through CI artifacts and upstream's own packaging test scripts only.
