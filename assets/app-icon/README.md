# Tsuki Docs app icon

An original **page and crescent moon**: a sheet of paper with ruled lines on an indigo night
tile, with a gold crescent moon at its upper right - the Tsuki ("moon") Studio family mark for
a documents app. Drawn as an original SVG by Tsuki Studio for this project (2026-12-03); it
replaces the upstream WordCraft "page and pen" artwork.

Palette: indigo `#3B2F8F` to `#1B1650` tile, paper `#F4F1FF`, lines `#3B2F8F`/`#7A70CC`, moon
`#F5C518`. The nightly variant uses a darker starlit tile (`#241D63` to `#0B0830`).

## Files

- `tsuki-mark.svg`: canonical master (also copied to `wordcraft.svg` and the hicolor scalable
  icon, whose filenames the build scripts reference).
- `wordcraft-1024.png`: 1024 px full-bleed render.
- `wordcraft-macos-512.png`: macOS-sized render.
- `wordcraft.icns`, `wordcraft-nightly.icns`: macOS bundle icons. NOT yet regenerated with the
  Tsuki mark (still upstream art) - macOS is not a current build target; regenerate before any
  macOS release.
- `wordcraft.ico`: Windows icon, 16-256 px, embedded in `wordcraft.exe` by
  `apps/wordcraft/build.rs`. Regenerated with the Tsuki mark.
- `wordcraft-nightly.*`: nightly variant (darker tile), regenerated (`.ico`, `.png`) except
  `.icns`.
- `hicolor/<size>/apps/ai.storyteller.wordcraft.png` (16-512) and `hicolor/scalable/...svg`:
  Linux icon theme, regenerated with the Tsuki mark.
