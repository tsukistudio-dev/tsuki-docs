#!/usr/bin/env python3
"""Regenerate the wordcraft-validate stress corpus and check it against MANIFEST.md.

The corpus binaries are not committed: `crates/validate/corpus/gen_stress.py` is the source of
truth, and MANIFEST.md records the size and SHA-256 every file must have. This script rebuilds
them and fails when a single byte moved, so a generator change that is not written into the
manifest cannot pass unnoticed.

Usage: tools/tsuki_corpus_check.py [--manifest PATH] [--out DIR]
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(ROOT, "crates", "validate", "corpus")


def manifest_rows(path):
    """name -> (size, parts, sha256) from the stress-corpus table."""
    rows = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"\| `([^`]+\.docx)` \| (\d+) \| ([\d,]+) \| (\d+) \| [^|]+ \| `([0-9a-f]{64})` \|", line)
            if m:
                rows[m.group(1)] = (int(m.group(3).replace(",", "")), int(m.group(4)), m.group(5))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=os.path.join(CORPUS, "MANIFEST.md"))
    ap.add_argument("--out", default=os.path.join(CORPUS, "corpus"))
    args = ap.parse_args()

    rows = manifest_rows(args.manifest)
    if not rows:
        sys.exit(f"{args.manifest}: no stress-corpus rows found")

    gen = os.path.join(CORPUS, "gen_stress.py")
    print(f"generating with {gen}", flush=True)
    done = subprocess.run([sys.executable, gen, "--all"], cwd=CORPUS, check=False)
    if done.returncode != 0:
        sys.exit(f"gen_stress.py --all failed with {done.returncode}")

    failures = []
    for name in sorted(rows):
        want_size, want_parts, want_sha = rows[name]
        path = os.path.join(args.out, name)
        if not os.path.exists(path):
            failures.append(f"{name}: missing from {args.out}")
            continue
        size = os.path.getsize(path)
        with open(path, "rb") as fh:
            sha = hashlib.sha256(fh.read()).hexdigest()
        state = "OK" if (size, sha) == (want_size, want_sha) else "MISMATCH"
        print(f"{state:8} {name:24} {size:>9} bytes  {sha[:16]}", flush=True)
        if state != "OK":
            failures.append(f"{name}: {size} bytes / {sha} (manifest {want_size} bytes / {want_sha})")

    print(f"\n{len(rows) - len(failures)} of {len(rows)} corpus files match MANIFEST.md")
    if failures:
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        sys.exit(1)


main()
