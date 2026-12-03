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
- [x] Confirm no other agent-facing entry point (web app, ui control channel) bypasses roots
  (2026-12-03): see the entry-point audit below.

## Policy for Tsuki Docs
Secure by default stands: no unconfined automation entry point ships. Document content is
treated as untrusted data and never grants permissions.

## Entry-point audit (2026-12-03)

Every way an agent could drive Tsuki Docs, and what confines it.

1. **`wordcraft-cli mcp`** — confined. Without both `--automation-read-root` and
   `--automation-write-root` it refuses to start (`MCP_NEEDS_ROOTS`, shared rule 18 / #7124).
   With both, `confine_process` makes the scope process-wide, paths are canonicalized with
   symlink handling, matching is by whole path components, and read and write roots grant only
   their own kind of access (`crates/engine/src/file_access.rs`). The three regression tests in
   `apps/wordcraft-cli/tests/it/mcp_roots.rs` pass in CI (run 47007348183, and again in the gate
   on 5c5b7fa1): refusing to start without both roots, refusing `--connect`, and denying
   reads and writes outside the roots including symlink and `..` forms.
2. **`wordcraft-cli mcp --connect`** (attaching to the running desktop app) — refused outright,
   because the desktop control channel does not confine file access (upstream #3695, #5819).
3. **The desktop control channel** (`docs/control-protocol.md`) — not an agent entry point while
   `--connect` is refused, and not confined by design: methods such as `file.open`, `doc.save`,
   `ui.screenshot` with a `path` and `ui.render` with a `path` take arbitrary filesystem paths.
   What bounds it is the transport, not a root: it binds `127.0.0.1` only and requires a
   256-bit token written to `<settings>/control-key.<instance>` (mode 0600 on Unix), so the
   boundary is the user's own account. Consequence, stated plainly: any process running as the
   user that can read that token file can read and write any file the user can. That is the
   same-user threat model the protocol documents, and it is why an agent must not attach to it:
   an agent is not the user. Keep `--connect` refused until roots are enforced over the channel.
4. **The web app** (`apps/wordcraft-web`) — no TCP control channel at all. It installs
   `window.wordcraft` for the page that embeds it (same-origin, `craft-web-api`), and its `Files`
   implementation serves the bytes the file picker or the host page supplied, with saves going
   back as downloads or to the host (`apps/wordcraft-web/src/host.rs`). There is no filesystem in
   the browser sandbox, so a `path` in a page-API call cannot reach a local file. Limit of this
   claim: it rests on `craft`'s `BrowserFiles`, which lives outside this repository, so it is read
   from the code here and not exercised by a test in this repo.

Conclusion: no agent-facing entry point ships unconfined. The one unconfined surface, the desktop
control channel, is reachable only by a process running as the user holding a 0600 token file, and
no agent path attaches to it.
