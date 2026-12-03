# Safe-save and recovery review

Reviewed 2026-12-03 by reading the source. Nothing here was run on Windows; behaviour claims
come from code and upstream tests only (the full workspace test run passes in CI).

## Save path (crates/engine/src/io.rs, io/safe_save.rs)
- `save_path_with` checks write permission, builds the bytes in memory first, then calls
  `safe_save::write`. A failed encode never touches the destination.
- `safe_save::write` writes a sibling temporary file, applies the original file's permissions,
  `sync_all` (full flush on Apple), then renames over the destination. Concurrent saves use
  separate temp files; the last successful replace wins. 15 unit tests in the module.
- If the folder refuses the temp file, an existing document is never written in place: it
  stays as it was and the error suggests Save As. Only a new file is created directly and
  removed again on failure.
- Documented non-guarantees: directory fsync and power-loss behaviour on network file systems.
  This is an honest limit, not a bug.

## Recovery (crates/engine/src/recovery.rs and recovery/desktop.rs)
- Desktop only. Encoding and file I/O run on a worker thread, outside typing.
- Copies are written as `pending-<id>.tmp`, synced, then renamed to the final name, so a crash
  leaves either a whole copy or an ignorable pending file. Stale pending files are cleaned up.
- Headless sessions and the browser never write recovery files implicitly.
- On start the app lists copies left by an earlier run and offers restore.
- AutoSave only rewrites files that were saved in the app, only for .docx/.odt/.rtf, and is
  off when the format cannot keep all formatting (state.rs `AutoSaveBlock`).

## Findings
- No data-loss defect found by reading. The design matches the spec's safe-save intent
  (temp file, flush, atomic replace, never overwrite on failure).
- Untested by us: crash and power-loss behaviour, antivirus locking on Windows, OneDrive
  placeholder files, very long paths. These need a Windows machine; listed as open in TASKS.md.
