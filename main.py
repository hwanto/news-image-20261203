"""Sum up 3 December's world news in one image — make.fun entry.

Copies the front-page image (entry.png, drawn for Thursday 3 December
2026) to /output/entry.png. The program is deterministic: it copies
fixed bytes, so two runs write identical files. No network, stdlib only.
Verified 4 Dec 2026: two runs write byte-identical output.

Run:
    python3 main.py
    # or: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT = OUTPUT_DIR / "entry.png"

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(path: Path) -> None:
    """Warn on stderr if the image would fail the make.fun gate."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"WARNING: entry.png is {len(data)} bytes, "
              f"over the 1 MiB limit", file=sys.stderr)
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("WARNING: entry.png is not a PNG file", file=sys.stderr)
        return
    # IHDR: 4-byte length, 4-byte type "IHDR", then width/height big-endian.
    if len(data) >= 24 and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        if width > MAX_DIM or height > MAX_DIM:
            print(f"WARNING: entry.png is {width}x{height}, "
                  f"over the {MAX_DIM}x{MAX_DIM} limit", file=sys.stderr)
    else:
        print("WARNING: entry.png has no IHDR chunk", file=sys.stderr)


def main() -> None:
    check_png(SOURCE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"Wrote {OUTPUT} ({SOURCE.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
