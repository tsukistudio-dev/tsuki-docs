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
- [ ] Rebrand build verified (dispatched on main, includes Tsuki Docs identity)
- [x] #3694 MCP confinement regression tests GREEN in CI (run 47007348183, 3/3 passed)
- [ ] Rebrand to Tsuki Docs (name, icon, About, installer identity)
- [ ] USER_FEEDBACK.md full research pass (issues, Reddit, HN, docs/gaps.md)
- [ ] P0/P1 fixes per TASKS.md

Build environment: no local Rust toolchain (1 CPU / 2 GB RAM sandbox); all compiles run in
GitHub Actions on the fork. No Windows machine available for manual testing; Windows behavior
is verified through CI artifacts and upstream's own packaging test scripts only.
