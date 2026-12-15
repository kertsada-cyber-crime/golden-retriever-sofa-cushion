"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Copies the pre-rendered editorial cartoon (entry.png, committed with
this repository) to /output/entry.png. The image is produced at build
time, not at runtime: the grader environment has no image libraries,
so this entrypoint is stdlib-only and performs a plain byte copy.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1_048_576:
        print(f"ERROR: output {size} bytes exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    print(f"Wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
