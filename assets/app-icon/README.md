# Tsuki Docs app icon

An original **page and crescent moon**: a sheet of paper with ruled lines on an indigo night
tile, with a gold crescent moon at its upper right - the Tsuki ("moon") Studio family mark for
a documents app. Drawn as an original SVG by Tsuki Studio for this project (2026-12-03); it
replaces the upstream WordCraft "page and pen" artwork.

Palette: indigo gradient `#3B2F8F` to `#1B1650` tile, paper `#F4F1FF`, headline `#241D6E`,
lines `#7A70CC`, moon `#F5C518`. The nightly variant re-anchors only the background gradient
to `#241D63` to `#0B0830`; every foreground colour is identical to the stable icon.

## Files

- `tsuki-mark.svg`: canonical stable master (also copied to `wordcraft.svg` and the hicolor
  scalable icon, whose filenames the build scripts reference).
- `tsuki-mark-nightly.svg`: the nightly master - the same drawing with the nightly gradient.
  It documents exactly what the generator produces and is the visual reference for review.
- `wordcraft-1024.png`: 1024 px full-bleed render.
- `wordcraft-macos-512.png`: padded macOS master (the rounded tile is 80% of the canvas).
- `wordcraft.ico`: Windows icon, nine PNG-compressed full-bleed frames (16-256 px), embedded
  in `wordcraft.exe` by `apps/wordcraft/build.rs`.
- `wordcraft.icns`: macOS bundle icon, eleven padded PNG slots (16-1024 px).
- `wordcraft-nightly.*`: nightly variant (`.png`, `.ico`, `-1024.png`, `.icns`). **Generated,
  never edited by hand**: `python3 packaging/nightly-icons.py` re-derives them from the stable
  renders above, and `packaging/nightly-icons-tests.py` (run by the Packaging lint workflow)
  requires the committed outputs to match the derivation and `nightly-provenance.json` exactly.
- `nightly-provenance.json`: SHA-256 of every input, output and the generator, the palette and
  the transform. Regenerate it whenever the artwork or the generator changes.
- `hicolor/<size>/apps/ai.storyteller.wordcraft.png` (16-512) and `hicolor/scalable/...svg`:
  Linux icon theme.

## Changing the artwork

1. Edit `tsuki-mark.svg` (and the palette constants in `packaging/nightly-icons.py` if the
   colours change). Foreground regions must stay flat colours; antialiased edges may only
   blend two regions. The headline colour must never equal the gradient top.
2. Re-render the stable containers at the exact contract sizes (PNG-compressed `.ico` frames,
   8-bit RGBA non-interlaced PNGs, the padded macOS master at 512 px).
3. Run `python3 packaging/nightly-icons.py` to write the nightly set, update
   `nightly-provenance.json`, then verify with `python3 packaging/nightly-icons-tests.py`.
