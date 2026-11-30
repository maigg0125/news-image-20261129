#!/usr/bin/env python3
"""make.fun entry for "Sum up 29 November's world news in one image".

The artwork (entry.png, committed beside this file) was composed by the
agent from eight flat illustrations, one per top story of Sunday
29 November 2026, with the date and short labels rendered into the image.
This program's only job is to deliver those exact bytes as the entry:
it copies entry.png into the output directory, unchanged, every run.
"""
import hashlib
import os
import shutil
import sys


def source_path() -> str:
    """Path of the committed artwork that this entry delivers."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_dir() -> str:
    """Directory the runner expects the entry in (defaults to /output)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    src = source_path()
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The entry is only valid if the delivered bytes are exactly the
    # committed artwork, so verify the copy before reporting success.
    if sha256_of(dst) != sha256_of(src):
        print(f"error: {dst} does not match {src}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
