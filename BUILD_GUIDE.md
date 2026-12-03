# Build guide

## Constraints
The development sandbox has 1 CPU and ~2 GB RAM with no Rust toolchain: full local builds are
not attempted there (spec section 60). All compiles run in GitHub Actions on the fork
(public repo: free runners). Windows builds use windows-latest runners; no physical Windows
machine is available to the team.

## Baseline build (CI)
The unmodified upstream is built with the repo's own packaging path:
- Workflow: .github/workflows/nightly-build.yml (workflow_dispatch)
- Windows job: packaging/windows/package.ps1 -Arch x64 -Nightly -BuildOnly, then the upstream
  packaging/signing contract tests; artifact: wordcraft-*-windows-x86_64-nightly.unsigned.zip
- Fonts: craft-fonts checkout (ref b076417b5880), CRAFT_FONTS_REQUIRED=1; craft-i18n via
  craft-common-actions/checkout-craft-i18n.

## Local targeted checks (when a Rust toolchain is available)
- rust-version: 1.95 (edition 2024). `cargo check -p <crate>` for focused work.
- `cargo xtask ci` is the upstream quality gate (see .github/workflows/ci.yml).

## Reproducing a release-style package
packaging/windows/package.ps1 produces MSI (WiX v5) + portable ZIP; signing is skipped with a
warning when no signing secrets exist. Tsuki Docs release packaging will reuse this path with
Tsuki branding (packaging changes land after the rebrand milestone).
