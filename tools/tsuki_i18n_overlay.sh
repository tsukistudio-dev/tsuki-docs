#!/bin/sh
# Overlay Tsuki Docs' craft-i18n fork on the upstream checkout CI already made.
#
# The shared actions check out storytold/craft-i18n at craft-i18n.rev. Tsuki Docs keeps its own
# catalog changes in tsukistudio-dev/craft-i18n, on top of that same upstream commit, and records
# the commit it wants in craft-i18n.tsuki.rev. This script moves the checkout to that commit.
# With no craft-i18n.tsuki.rev, or no checkout, it does nothing.
set -eu
[ -f craft-i18n.tsuki.rev ] || exit 0
dir=${CRAFT_I18N_DIR:-craft-i18n}
[ -d "$dir/.git" ] || { echo "no craft-i18n checkout at $dir"; exit 0; }
rev=$(tr -d '[:space:]' < craft-i18n.tsuki.rev)
case "$rev" in
  *[!0-9a-f]*) echo "craft-i18n.tsuki.rev must be a 40-character SHA" >&2; exit 1 ;;
esac
[ "${#rev}" -eq 40 ] || { echo "craft-i18n.tsuki.rev must be a 40-character SHA" >&2; exit 1; }
git -C "$dir" fetch --depth 1 https://github.com/tsukistudio-dev/craft-i18n "$rev"
git -C "$dir" checkout --detach "$rev"
echo "craft-i18n is at $(git -C "$dir" rev-parse HEAD) (Tsuki Docs fork)"
