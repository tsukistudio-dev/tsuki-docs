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

## Verification pending
- [ ] Run `wordcraft-cli mcp` without roots in CI and assert the refusal (regression test).
- [ ] Confirm no other agent-facing entry point (web app, ui control channel) bypasses roots.
- [ ] Unauthorized read/write denial tests (spec section 62, security tests).

## Policy for Tsuki Docs
Secure by default stands: no unconfined automation entry point ships. Document content is
treated as untrusted data and never grants permissions.
