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

## Pending
- Baseline build result (run 47006433099): Linux x86_64 tar SUCCESS, Windows x64 building,
  macOS .app cancelled by the platform before steps ran (not a code failure; macOS is not a
  current target - re-run only if macOS becomes one).
- Full upstream test suite (`cargo xtask ci`) on the Tsuki Docs tree.
- DOCX round-trip corpus results (Phase 1).
