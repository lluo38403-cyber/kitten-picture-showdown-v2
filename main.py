"""Cutest kitten picture entry (Python 3.13, standard library only).

The picture beside this program, entry.png, is an AI-generated portrait of
an orange tabby kitten sitting in a wildflower meadow in golden-hour light:
big eyes, pink nose, warm fur, a small scene rather than a plain portrait.
It is 768 by 768 pixels and under the 1 MiB gate cap.

The grader runs this program twice, with no network, and both runs must
write identical bytes, so the program only copies the finished picture into
the output directory and checks it first; it never re-encodes or redraws it.

Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as handle:
        head = handle.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[12:16] != b"IHDR":
        print("entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"entry.png is {width}x{height}, over the 1024x1024 cap",
              file=sys.stderr)
        return 1
    print(f"entry.png is {width}x{height}, within the caps")
    shutil.copyfile(SOURCE, target)
    with open(target, "rb") as handle:
        digest = hashlib.sha256(handle.read()).hexdigest()
    print(f"wrote {target} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
