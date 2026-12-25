# SPDX-License-Identifier: MIT
"""Shh, He Is Winning — make.fun one-image entry.

Copies the bundled entry.jpg to entry.png in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output), after verifying the
JPEG magic bytes and that the file is at most 1 MiB.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def validate(path: Path) -> int:
    size = path.stat().st_size
    if size == 0:
        raise ValueError(f"{path} is empty")
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB limit")
    with path.open("rb") as fh:
        magic = fh.read(len(JPEG_MAGIC))
    if magic != JPEG_MAGIC:
        raise ValueError(f"{path} does not start with JPEG magic bytes")
    return size


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    try:
        size = validate(source)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    try:
        copied = validate(destination)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if copied != size:
        print("copied file size does not match source", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({copied} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revised: Shh, He Is Winning - grandpa napping through birthday celebration.
