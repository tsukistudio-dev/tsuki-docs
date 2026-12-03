# Upstream synchronization

- Upstream: https://github.com/storytold/wordcraft (added as read-only fetch source)
- Fork: https://github.com/tsukistudio-dev/tsuki-docs
- Baseline commit: f3d88f5da372dcd058d7d144123298d30c0893f7 (2026-12-03,
  "perf(layout,ui-egui): memoize env_hash... (#7901) (#7911)")
- Workspace version at baseline: 0.18.1; latest published artifact: nightly v0.19.1-20261201.
- Shared deps: storytold/craft-libs pinned to rev d73e274a0140 (all craft-* git deps);
  craft-i18n pinned in craft-i18n.rev (217f4130d7d3); craft-fonts CI pin b076417b5880.

Policy (from the spec, section 61):
- Tsuki Docs changes live on main of the fork; branding is separated from compatibility and
  security fixes in distinct commits.
- Sync procedure: fetch upstream main, review commits since baseline, merge or cherry-pick,
  run CI, record the new baseline here.
- Fixes that belong in shared craft-libs code are evaluated for upstream contribution instead
  of carrying incompatible local copies.
