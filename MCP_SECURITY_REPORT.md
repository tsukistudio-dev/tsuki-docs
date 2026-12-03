# MCP and automation security report

Scope: spec section 48 and upstream issue #3694.

## Finding status (2026-12-03, at f3d88f5da372)
- `wordcraft-cli mcp` without `--automation-read-root` and `--automation-write-root`:
  REFUSED at startup (apps/wordcraft-cli/src/main.rs, MCP_NEEDS_ROOTS, "Shared rule 18 (#7124)").
- `mcp --connect` (attaching to the running desktop app): REFUSED outright, because the desktop
  control channel does not confine file access yet (upstream #3695, #5819).
- When roots are given, confinement is process-wide (confine_process), paths are canonicalized
  with symlink handling, root matching is by whole path components, and read/write roots grant
  only their own kind of access (crates/engine/src/file_access.rs).
- Residual: file_access.rs still documents "without roots nothing is checked"; that state is
  unreachable through the mcp entry point at HEAD, but any future entry point must not
  reintroduce it. Issue #3694 is still OPEN upstream.

## Verification done
- Code reading of the mcp dispatch path and file_access.rs at the baseline commit.

## Regression coverage (found upstream)
- apps/wordcraft-cli/tests/it/mcp_roots.rs: refuses start without both roots, refuses
  `--connect`, and with both roots denies reads/writes outside them (symlink and `..` cases).
- The `tsuki-checks.yml` workflow runs `cargo test -p wordcraft-cli --test it mcp_roots` in CI;
  the result is recorded here once run.

## Verification pending
- [x] Regression tests exist upstream (mcp_roots.rs)
- [x] Test run executed in CI and GREEN (2026-12-03):
  https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47007348183
  `cargo test -p wordcraft-cli --test it mcp_roots`: 3 passed, 0 failed -
  mcp_refuses_to_start_without_both_roots, mcp_connect_is_refused_until_the_app_confines_its_control_channel,
  mcp_with_both_roots_refuses_files_outside_them.
- [ ] Confirm no other agent-facing entry point (web app, ui control channel) bypasses roots.

## Policy for Tsuki Docs
Secure by default stands: no unconfined automation entry point ships. Document content is
treated as untrusted data and never grants permissions.
