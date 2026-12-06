#!/usr/bin/env python3
"""Entry point for the news-image-20261206-ka make.fun entry.

Copies the pre-rendered entry.png from this repository into the output
directory chosen by the MAKEFUN_OUTPUT_DIR environment variable, or into
an "output" folder next to this repository when the variable is unset.

The output directory itself is never removed (it may be a mount point
used by the grader); only its contents are cleared first, so a second
run produces byte-identical output. Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
FALLBACK_DIR = HERE.parent / "output"


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return FALLBACK_DIR


def main():
    if not SOURCE.is_file():
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)

    # Clear the contents of the output directory, never the directory itself.
    for child in target_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    shutil.copyfile(SOURCE, target_dir / "entry.png")
    print(f"wrote {target_dir / 'entry.png'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
