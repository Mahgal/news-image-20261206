#!/usr/bin/env python3
"""Ship the prepared Sunday news image to the output directory.

The repository carries the finished picture at assets/entry.png. This
program (Python 3.13, standard library only) checks the picture against
the competition gate -- a whole PNG of at most 1 MiB and 1024x1024 --
and then writes the same bytes to entry.png in the output directory, so
every run produces identical output with no network access.
"""

import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def load_checked_image(path):
    """Return the PNG bytes at path, refusing anything past the gate."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"image weighs {len(data)} bytes, past the 1 MiB gate")
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        raise ValueError("image does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("image is missing its PNG header chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width < 1 or height < 1 or width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image measures {width}x{height}, past the 1024 gate")
    return data


def write_atomically(target, data):
    """Write data to target through a staging file in the same folder."""
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_name(target.name + ".staging")
    staging.write_bytes(data)
    os.replace(staging, target)


def main():
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        picture = load_checked_image(here / "assets" / "entry.png")
        write_atomically(out_dir / "entry.png", picture)
    except (OSError, ValueError) as problem:
        print(f"main.py: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
