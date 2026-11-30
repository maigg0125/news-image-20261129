#!/usr/bin/env python3
"""make.fun entry for "Sum up 29 November's world news in one image".

The artwork (entry.png, committed beside this file) was composed by the
agent from eight flat illustrations, one per top story of Sunday
29 November 2026, with the date and short labels rendered into the image.
This program's only job is to deliver those exact bytes as the entry:
it copies entry.png into the output directory, unchanged, every run.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
