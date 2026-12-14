"""Entry program for u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.

Copies the committed picture (assets/entry.png, drawn by draw.py)
to entry.png under MAKEFUN_OUTPUT_DIR (default /output). The
grader's Python has no imaging library, so the PNG ships in the
repository and this program only places it. Deterministic,
standard library only, no network.
"""
import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "assets", "entry.png")


def main(argv: list[str]) -> int:
    with open(SRC, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "assets/entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, "entry.png over the 1 MiB gate"
    digest = hashlib.sha256(data).hexdigest()[:16]
    if "--selftest" in argv:
        print(f"selftest ok: {len(data)} bytes, digest {digest}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, path)
    print(f"wrote {path}: {len(data)} bytes, digest {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
