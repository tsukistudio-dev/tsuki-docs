# TEST_REPORT

## 2026-12-03 - MCP confinement tests (issue #3694, spec section 48/62 security tests)
- Run: https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47007348183 (tsuki-checks.yml, ubuntu-latest)
- Command: `cargo test -p wordcraft-cli --test it mcp_roots`
- Result: PASS - 3 passed, 0 failed:
  - mcp_refuses_to_start_without_both_roots
  - mcp_connect_is_refused_until_the_app_confines_its_control_channel
  - mcp_with_both_roots_refuses_files_outside_them
- Verifies: headless `wordcraft-cli mcp` cannot start unconfined; reads/writes outside the
  approved roots are denied, including symlink and `..` traversal attempts.

## 2026-12-03 - Baseline build (unmodified upstream HEAD f3d88f5)
- Run: https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47006433099
- Windows x86_64: SUCCESS. Artifact wordcraft-nightly-windows-x86_64-unsigned (106.9 MB),
  built via packaging/windows/package.ps1 -Nightly; upstream packaging contract tests
  (nightly-package-tests.ps1) and signing contract tests (nightly-signing-tests.ps1) PASSED.
- Linux x86_64: SUCCESS. Artifact wordcraft-nightly-linux-x86_64-unsigned (115.2 MB); the
  archive passed the Launcher unpack check.
- macOS aarch64: CANCELLED by the platform before steps ran (no code failure; not a current
  target).

## Pending
- Rebrand build (Tsuki Docs identity) on main: dispatched; artifact verification of the
  product name and icon follows.
- Full upstream test suite (`cargo xtask ci`) on the Tsuki Docs tree.
- DOCX round-trip corpus results (Phase 1).
