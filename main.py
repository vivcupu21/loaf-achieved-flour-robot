#!/usr/bin/env python3
"""Loaf Achieved: copy the stored picture to the output directory.

Stdlib only. The grader runs this with a read-only filesystem and no
network, so the entry simply ships its finished PNG as an asset and
copies it to entry.png in the output directory.
"""

import os
import shutil
from pathlib import Path


def check_png(path: Path) -> None:
    """Fail loudly if the shipped asset is not a whole, gate-sized PNG."""
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"{path} is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB gate")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "assets" / "loaf-achieved.png"
    check_png(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    staging = out_dir / "entry.png.part"
    shutil.copyfile(source, staging)
    check_png(staging)
    staging.replace(target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
