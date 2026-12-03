#!/usr/bin/env python3
"""Derive the Tsuki Docs Nightly icon set from the committed stable renders.

The stable artwork is untouched: only the background gradient changes, from the app's indigo
(assets/app-icon/tsuki-mark.svg) to the deeper Nightly gradient (tsuki-mark-nightly.svg). Every
pixel is classified as a palette colour, an antialiased blend of two palette colours, or a blend
of a foreground colour with the background gradient, and rebuilt with the Nightly gradient, so
the page, the text lines, the crescent moon, the alpha and the macOS padding stay exactly as
they were drawn. There is no letter, badge or other overlay; the app and the Launcher name the
channel in text.

Sources (all committed, all rendered from assets/app-icon/tsuki-mark.svg):
  * assets/app-icon/wordcraft.ico                    nine full-bleed frames, 16-256 px
  * assets/app-icon/wordcraft.icns                   padded macOS frames, 16-1024 px
  * assets/app-icon/hicolor/256x256/...png           the 256 px full-bleed frame
  * assets/app-icon/wordcraft-macos-512.png          the padded macOS master

Outputs:
  * assets/app-icon/wordcraft-nightly.png            full-bleed 256 px (Windows/Linux tar)
  * assets/app-icon/wordcraft-nightly.ico            nine full-bleed frames, 16-256 px
  * assets/app-icon/wordcraft-nightly-1024.png       padded macOS 1024 px master
  * assets/app-icon/wordcraft-nightly.icns           eleven padded macOS frames, 16-1024 px

Usage: python3 packaging/nightly-icons.py [--check]
`--check` re-derives into memory and compares the committed outputs' SHA-256 instead of writing.
"""
import argparse
import hashlib
import io
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "assets" / "app-icon"

# The stable drawing's palette (assets/app-icon/README.md) and the Nightly gradient. The
# background is a diagonal gradient; every other region is one flat foreground colour, and
# antialiasing only ever blends two regions. HEADLINE is deliberately distinct from the
# gradient top so a headline pixel can never be mistaken for a background pixel.
PAPER = (0xF4, 0xF1, 0xFF)
HEADLINE = (0x24, 0x1D, 0x6E)
LINES = (0x7A, 0x70, 0xCC)
GOLD = (0xF5, 0xC5, 0x18)
BACKGROUND = (0x3B, 0x2F, 0x8F)                # stable gradient, top-left
BACKGROUND_BOTTOM = (0x1B, 0x16, 0x50)         # stable gradient, bottom-right
NIGHTLY_BACKGROUND = (0x24, 0x1D, 0x63)        # nightly gradient, top-left
NIGHTLY_BACKGROUND_BOTTOM = (0x0B, 0x08, 0x30)  # nightly gradient, bottom-right

FOREGROUND = (PAPER, HEADLINE, LINES, GOLD)

ICO_FRAMES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
# Padded macOS slots by pixel size: PNG slots the committed icns already holds, and the three
# small ones derived from the padded 512 px master.
ICNS_FROM_MASTER = {16: "icp4", 32: "icp5", 64: "icp6"}
# The padded frames the committed icns already holds, by slot and pixel size (16@2x, 32@2x, ...).
ICNS_EXISTING = {"ic11": 32, "ic12": 64, "ic07": 128, "ic08": 256, "ic13": 256, "ic09": 512, "ic14": 512, "ic10": 1024}


def read_png(data: bytes):
    """Decode an 8-bit RGB/RGBA, non-interlaced PNG into (width, height, RGBA bytes)."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    offset, header, compressed = 8, None, bytearray()
    while offset < len(data):
        length, kind = struct.unpack_from(">I4s", data, offset)
        body = data[offset + 8:offset + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            compressed += body
        elif kind == b"IEND":
            break
        offset += 12 + length
    width, height, depth, colour, _, _, interlace = header
    if depth != 8 or colour not in (2, 6) or interlace != 0:
        raise ValueError("expected an 8-bit non-interlaced RGB/RGBA PNG")
    channels = 3 if colour == 2 else 4
    stride = width * channels
    raw = zlib.decompress(bytes(compressed))
    if len(raw) != height * (stride + 1):
        raise ValueError("unexpected PNG payload length")
    pixels = bytearray(width * height * 4)
    previous = bytearray(stride)
    for y in range(height):
        start = y * (stride + 1)
        filter_kind = raw[start]
        line = bytearray(raw[start + 1:start + 1 + stride])
        if filter_kind == 1:
            for i in range(channels, stride):
                line[i] = (line[i] + line[i - channels]) & 0xFF
        elif filter_kind == 2:
            for i in range(stride):
                line[i] = (line[i] + previous[i]) & 0xFF
        elif filter_kind == 3:
            for i in range(stride):
                left = line[i - channels] if i >= channels else 0
                line[i] = (line[i] + ((left + previous[i]) >> 1)) & 0xFF
        elif filter_kind == 4:
            for i in range(stride):
                a = line[i - channels] if i >= channels else 0
                b = previous[i]
                c = previous[i - channels] if i >= channels else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 0xFF
        elif filter_kind != 0:
            raise ValueError("unknown PNG filter")
        previous = line
        out = y * width * 4
        if channels == 4:
            pixels[out:out + width * 4] = line
        else:
            for x in range(width):
                pixels[out + x * 4:out + x * 4 + 3] = line[x * 3:x * 3 + 3]
                pixels[out + x * 4 + 3] = 255
    return width, height, pixels


def write_png(width: int, height: int, pixels: bytearray) -> bytes:
    stride = width * 4
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw += pixels[y * stride:(y + 1) * stride]

    def chunk(kind: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


_BG_DELTA = _sub(BACKGROUND_BOTTOM, BACKGROUND)
_NIGHTLY_DELTA = _sub(NIGHTLY_BACKGROUND_BOTTOM, NIGHTLY_BACKGROUND)


def _solve(rows, rhs):
    """Gaussian elimination for a small dense system; None when singular."""
    n = len(rows)
    aug = [list(rows[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot][col]) < 1e-9:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        for r in range(n):
            if r != col:
                factor = aug[r][col] / aug[col][col]
                for k in range(col, n + 1):
                    aug[r][k] -= factor * aug[col][k]
    return [aug[i][n] / aug[i][i] for i in range(n)]


def _clamp8(values):
    return tuple(min(255, max(0, round(v))) for v in values)


def _recolour_rgb(p):
    """Rebuild one pixel with the Nightly gradient, keeping its foreground identity.

    Candidate models for how the pixel was drawn, best (lowest residual) wins:
      * pure background gradient:              p = G(t)
      * pure foreground colour:                p = F
      * antialiased blend of two foregrounds:  p = a*F1 + (1-a)*F2
      * antialiased blend against the gradient: p in the triangle (F, G(0), G(1))
    Only the background gradient component is re-anchored to the Nightly gradient; foreground
    colours pass through unchanged. Blends against transparency keep their rgb; alpha is
    handled by the caller.
    """
    candidates = []

    # Pure background gradient: project onto the segment.
    dd = _dot(_BG_DELTA, _BG_DELTA)
    t = min(1.0, max(0.0, _dot(_sub(p, BACKGROUND), _BG_DELTA) / dd))
    fit = tuple(BACKGROUND[i] + t * _BG_DELTA[i] for i in range(3))
    rebuilt = tuple(NIGHTLY_BACKGROUND[i] + t * _NIGHTLY_DELTA[i] for i in range(3))
    candidates.append((sum((p[i] - fit[i]) ** 2 for i in range(3)), rebuilt))

    # Pure foreground colours.
    for f in FOREGROUND:
        candidates.append((sum((p[i] - f[i]) ** 2 for i in range(3)), tuple(f)))

    # Blends of two foreground colours: project onto each pair's segment.
    for i in range(len(FOREGROUND)):
        for j in range(i + 1, len(FOREGROUND)):
            f1, f2 = FOREGROUND[i], FOREGROUND[j]
            d = _sub(f1, f2)
            dd2 = _dot(d, d)
            if dd2 == 0:
                continue
            a = min(1.0, max(0.0, _dot(_sub(p, f2), d) / dd2))
            fit = tuple(f2[k] + a * d[k] for k in range(3))
            candidates.append((sum((p[k] - fit[k]) ** 2 for k in range(3)), fit))

    # Blends of a foreground with the gradient: barycentric in the triangle (F, G0, G1)
    # plus a normal component h that becomes the residual.
    for f in FOREGROUND:
        n = _cross(_sub(BACKGROUND, f), _sub(BACKGROUND_BOTTOM, f))
        nn = _dot(n, n)
        if nn < 1e-9:
            continue
        sol = _solve([
            (f[0], BACKGROUND[0], BACKGROUND_BOTTOM[0], n[0]),
            (f[1], BACKGROUND[1], BACKGROUND_BOTTOM[1], n[1]),
            (f[2], BACKGROUND[2], BACKGROUND_BOTTOM[2], n[2]),
            (1.0, 1.0, 1.0, 0.0),
        ], (p[0], p[1], p[2], 1.0))
        if sol is None:
            continue
        a, b, c, h = sol
        residual = (h * h) * nn
        if min(a, b, c) < -0.05:
            residual += 255 * 255  # outside the triangle: not this model
        a, b, c = max(0.0, a), max(0.0, b), max(0.0, c)
        total = a + b + c
        if total <= 0:
            continue
        a, b, c = a / total, b / total, c / total
        rebuilt = tuple(a * f[k] + b * NIGHTLY_BACKGROUND[k] + c * NIGHTLY_BACKGROUND_BOTTOM[k] for k in range(3))
        candidates.append((residual, rebuilt))

    _, best = min(candidates, key=lambda entry: entry[0])
    return _clamp8(best)


def recolour(pixels: bytearray) -> bytearray:
    """Rebuild every pixel with the Nightly gradient, keeping foreground colours and alpha."""
    cache = {}
    out = bytearray(len(pixels))
    for i in range(0, len(pixels), 4):
        alpha = pixels[i + 3]
        if alpha == 0:
            continue
        key = (pixels[i], pixels[i + 1], pixels[i + 2])
        rebuilt = cache.get(key)
        if rebuilt is None:
            rebuilt = _recolour_rgb(key)
            cache[key] = rebuilt
        out[i:i + 3] = bytes(rebuilt)
        out[i + 3] = alpha
    return out


def downsample(width: int, height: int, pixels: bytearray, size: int) -> bytearray:
    """Box-filter `pixels` to `size` x `size`: only used to shrink the padded master, never to grow a frame."""
    if size > width or size > height:
        raise ValueError("a frame is never upscaled")
    factor = width // size
    if factor * size != width or height != width:
        raise ValueError("the master must divide evenly into each slot")
    out = bytearray(size * size * 4)
    area = factor * factor
    for y in range(size):
        for x in range(size):
            total = [0, 0, 0, 0]
            for dy in range(factor):
                row = ((y * factor + dy) * width + x * factor) * 4
                for dx in range(factor):
                    at = row + dx * 4
                    total[0] += pixels[at]
                    total[1] += pixels[at + 1]
                    total[2] += pixels[at + 2]
                    total[3] += pixels[at + 3]
            at = (y * size + x) * 4
            alpha = total[3]
            if alpha == 0:
                continue
            out[at] = round(total[0] / area)
            out[at + 1] = round(total[1] / area)
            out[at + 2] = round(total[2] / area)
            out[at + 3] = round(alpha / area)
    return out


def read_ico(data: bytes):
    """Every PNG frame of an .ico as {size: png bytes}."""
    if data[:4] != b"\x00\x00\x01\x00":
        raise ValueError("not an .ico")
    count = struct.unpack_from("<H", data, 4)[0]
    frames = {}
    for index in range(count):
        width, height, _, _, _, _, size, offset = struct.unpack_from("<BBBBHHII", data, 6 + 16 * index)
        body = data[offset:offset + size]
        if body[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError("only PNG-compressed .ico frames are expected")
        size_px = width or 256
        if height and height != width:
            raise ValueError("square .ico frames are expected")
        frames[size_px or 256] = body
    return frames


def write_ico(frames) -> bytes:
    header = struct.pack("<HHH", 0, 1, len(frames))
    entries, bodies, offset = bytearray(), bytearray(), 6 + 16 * len(frames)
    for size in sorted(frames):
        body = frames[size]
        width = 0 if size >= 256 else size
        entries += struct.pack("<BBBBHHII", width, width, 0, 0, 1, 32, len(body), offset)
        bodies += body
        offset += len(body)
    return header + bytes(entries) + bytes(bodies)


def read_icns(data: bytes):
    """The PNG slots of an .icns as {four-letter type: png bytes}, in file order."""
    if data[:4] != b"icns":
        raise ValueError("not an .icns")
    offset, slots = 8, {}
    while offset < len(data):
        kind, length = struct.unpack_from(">4sI", data, offset)
        body = data[offset + 8:offset + length]
        if body[:8] == b"\x89PNG\r\n\x1a\n":
            slots[kind.decode("ascii")] = body
        offset += length
    return slots


def write_icns(slots) -> bytes:
    order = ["icp4", "icp5", "icp6", "ic07", "ic08", "ic09", "ic10", "ic11", "ic12", "ic13", "ic14"]
    body = bytearray()
    for kind in order:
        payload = slots[kind]
        body += kind.encode("ascii") + struct.pack(">I", len(payload) + 8) + payload
    return b"icns" + struct.pack(">I", len(body) + 8) + bytes(body)


def derive():
    """Build every Nightly artifact in memory: {relative path: bytes}."""
    outputs = {}
    ico = read_ico((ICONS / "wordcraft.ico").read_bytes())
    nightly_frames = {}
    for size in ICO_FRAMES:
        width, height, pixels = read_png(ico[size])
        if width != size:
            raise ValueError(f"the {size} px .ico frame is {width} px")
        nightly_frames[size] = write_png(width, height, recolour(pixels))
    outputs["wordcraft-nightly.ico"] = write_ico(nightly_frames)

    two_fifty_six = read_png((ICONS / "hicolor/256x256/apps/ai.storyteller.wordcraft.png").read_bytes())
    outputs["wordcraft-nightly.png"] = write_png(two_fifty_six[0], two_fifty_six[1], recolour(two_fifty_six[2]))

    master = read_png((ICONS / "wordcraft-macos-512.png").read_bytes())
    recoloured_master = recolour(master[2])
    existing = read_icns((ICONS / "wordcraft.icns").read_bytes())
    slots = {}
    for size, kind in ICNS_FROM_MASTER.items():
        slots[kind] = write_png(size, size, downsample(master[0], master[1], recoloured_master, size))
    for kind, size in ICNS_EXISTING.items():
        width, height, pixels = read_png(existing[kind])
        if width != size or height != size:
            raise ValueError(f"the {kind} slot is {width}x{height}, not {size}x{size}")
        slots[kind] = write_png(width, height, recolour(pixels))
        if size == 1024:
            outputs["wordcraft-nightly-1024.png"] = slots[kind]
    outputs["wordcraft-nightly.icns"] = write_icns(slots)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the committed outputs instead of writing")
    args = parser.parse_args()
    outputs = derive()
    failed = False
    for name, content in sorted(outputs.items()):
        path = ICONS / name
        digest = hashlib.sha256(content).hexdigest()
        if args.check:
            current = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"
            status = "ok" if current == digest else "differs"
            failed |= current != digest
            print(f"{status:8} {name} {digest}")
        else:
            path.write_bytes(content)
            print(f"wrote    {name} {digest} ({len(content)} bytes)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
