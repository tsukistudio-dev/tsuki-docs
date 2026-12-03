# Crash-recovery audit

Status: first pass, 2026-12-03. `docs/recovery.md` is the specification; this file records which of
its claims a test holds, which rest on reading the code, and which are not verified here.

All the tests named below ran and passed in the CI gate on `76fe02e8`
(https://github.com/tsukistudio-dev/tsuki-docs/actions/runs/47144181854), in the workspace test
step: 25 distinct tests in `wordcraft-engine recovery::desktop::tests`, 5 in
`wordcraft-engine::it recovery_format`, and 4 in `wordcraft-ui-egui backstage::tests` (34 in all,
counted from the run's own PASS lines). None of them needs a Windows machine, a real crash, or the
desktop app.

## Claims held by tests

| Claim in `docs/recovery.md` | Test |
|---|---|
| A crash leaves a copy of every dirty document | `a_crash_leaves_every_dirty_document_s_copy`, `each_open_document_keeps_its_own_copy`, `parked_documents_keep_their_copies` |
| Save deletes that document's copy, and only its copy | `existing_file_is_unchanged_and_successful_save_removes_copy`, `closing_or_saving_a_document_deletes_only_its_copy` |
| A clean exit waits for the worker and keeps dirty documents' copies | `finish_recovery_covers_every_open_document`, `finish_recovery_discards_its_own_copy_for_a_document_saved_right_before_exit`, `finish_recovery_does_not_discard_a_previous_document_s_copy_after_switching` |
| A failed write keeps the last valid generation, and discovery falls back to it | `failed_write_keeps_last_valid_generation_and_discovery_falls_back` |
| A crashed first write is reclaimed, and does not consume a record slot | `discovery_reclaims_a_crashed_first_write_but_keeps_valid_records`, `failed_first_write_does_not_consume_a_record_slot` |
| Over-limit writes report an error and keep the previous copy | `size_limit_and_lossy_values_fail_without_committing`, `failed_pruning_cannot_push_a_record_beyond_the_discovery_limit` |
| A snapshot failure is not retried until the document changes | `snapshot_that_cannot_be_copied_is_not_retried_until_the_document_changes` |
| Live records are locked; discard releases the storage | `live_records_are_locked_and_discard_releases_storage`, `removing_a_record_folder_waits_for_files_still_being_deleted` |
| A new draft restarts into a restore, and an explicit discard stays discarded | `new_draft_restarts_restores_unsaved_and_explicitly_discards`, `recovery_page_keeps_dismissed_copies_and_confirms_discard` |
| Recovery never writes to the original document | `existing_file_is_unchanged_and_successful_save_removes_copy` |
| A restore cannot replace new edits, and lands in the document that asked | `delayed_restore_cannot_replace_new_edits`, `delayed_restore_lands_in_the_document_that_asked_for_it`, `recovery_restore_opens_beside_unsaved_work_without_autosave_permission` |
| Protecting a document after switching away does not discard another draft | `protection_after_document_switch_does_not_discard_another_draft` |
| A protected document leaves no plaintext copy, and a failed cleanup refuses protection | `password_barrier_clears_in_flight_plaintext_and_blocks_new_copies`, `failed_password_cleanup_rejects_protection_and_preserves_snapshot`, `opening_protected_file_and_password_save_never_leave_plaintext_copies` |
| Recovery commands address known records only, never paths | `recovery_commands_only_address_known_profile_records` |
| Snapshots written by an older version still open | `copies_with_byte_arrays_written_before_still_restore`, and the 5 `recovery_format` tests |
| The page opens at startup and keeps an explicitly requested document | `recovery_does_not_replace_an_explicit_new_document`, `recovery_does_not_replace_an_explicitly_opened_file` |

## Claims that rest on reading the code

- Directory synchronization on Unix, and file mode `0700`/`0600` on Unix folders and files.
- Windows uses the profile's inherited permissions and does not explicitly synchronize directory
  metadata.
- The worker compares revisions every frame without making the document active, and queues at most
  one job.
- The browser and headless sessions never write recovery files implicitly.

## Not verified, and cannot be from here

- **Power-loss durability on Windows.** No Windows machine. The documented statement that Windows
  synchronizes the file but not directory metadata, so durability is unverified, stands.
- **The native SIGKILL/restart replay** described in `docs/recovery.md` belongs to the original
  upstream contribution. It has not been rerun on this fork; the crash claims here rest on the
  in-process tests above, not on a killed process.
- **Antivirus locking, OneDrive placeholder files, very long paths** on Windows (also listed in
  `TASKS.md` as needing a Windows machine).
- **Daily-driver use.** Nobody has run this build as their main editor with a live recovery folder.

## Reading of the design

The shape is sound: a copy is written to a temporary file, flushed, decoded and compared with the
source, then renamed, and the previous generation is kept until its successor is valid. That is the
same discipline as safe save (`SAFE_SAVE_REPORT.md`), and it is what makes the "a crash leaves a
whole copy or an ignorable pending file" claim true without needing to interrupt a real process.
