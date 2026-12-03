# Known limitations

Honest list, updated as verified. Nothing here is marketing.

- No local build machine: 1 CPU / 2 GB RAM sandbox, no Rust toolchain. All builds run in
  GitHub Actions. Iteration speed is limited by CI latency.
- No Windows machine: the app is not manually tested on Windows 11. Verification is limited
  to CI-built artifacts, upstream packaging contract tests, and code-level tests. GUI behavior
  on real Windows hardware (High-DPI, snap layouts, native printing) is unverified until a
  Windows test pass happens.
- Baseline build result pending verification (run 47006433099 dispatched 2026-12-03).
- Upstream gaps: see docs/gaps.md (upstream's own list) and FEATURE_PARITY_MATRIX.md. Word
  compatibility is partial upstream; Tsuki Docs inherits that baseline and improves it
  incrementally. No overall "Word compatibility percentage" is claimed.
- Arabic/RTL (#66) and UI language switching (#56) are open upstream problems; fixes are
  planned but not yet implemented or verified.
- VBA execution, SmartArt editing, and equations editing are limited upstream; Stage A
  (preservation) is the first target.
