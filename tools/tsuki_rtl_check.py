#!/usr/bin/env python3
"""Hold the committed Arabic/RTL fixtures to the generator that produced them.

`crates/validate/corpus/rtl/*.docx` are committed because they are small and the docx tests read
them straight from the checkout. This script rebuilds them with `gen_rtl.py` in a temporary
directory and compares byte for byte, so a fixture edited by hand, or a generator change that was
not re-run, fails here instead of drifting away from the tests and the manifest.

Usage: tools/tsuki_rtl_check.py
"""
import hashlib
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORPUS = os.path.join(ROOT, "crates", "validate", "corpus")
COMMITTED = os.path.join(CORPUS, "rtl")

sys.path.insert(0, CORPUS)
import gen_rtl  # noqa: E402  (path set up above)


def main():
    """Regenerate into a temp dir and compare with the committed fixtures."""
    with tempfile.TemporaryDirectory() as tmp:
        rows = gen_rtl.build(tmp)
        failures = []
        for name, size, digest, parts in rows:
            path = os.path.join(COMMITTED, name)
            if not os.path.exists(path):
                failures.append(f"{name}: missing from {COMMITTED}")
                continue
            with open(path, "rb") as fh:
                data = fh.read()
            want = hashlib.sha256(data).hexdigest()
            state = "OK" if want == digest and len(data) == size else "MISMATCH"
            print(f"{state:8} {name:24} {len(data):>7} bytes  {want[:16]}  {parts} parts")
            if state != "OK":
                failures.append(f"{name}: committed {len(data)} bytes / {want} (generator {size} bytes / {digest})")
        print(f"\n{len(rows) - len(failures)} of {len(rows)} RTL fixtures match the generator")
        if failures:
            for failure in failures:
                print(f"  {failure}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
