#!/usr/bin/env python3
"""Runtime program for news-image-20261205.

Copies the bundled entry.png unchanged to /output/entry.png.
Standard library only. The output path can be overridden with a
command-line argument or the ENTRY_OUTPUT environment variable
(for local testing). Running it twice writes identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main(argv):
    if len(argv) > 1:
        target = Path(argv[1])
    elif os.environ.get("ENTRY_OUTPUT"):
        target = Path(os.environ["ENTRY_OUTPUT"])
    else:
        target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main(sys.argv)
