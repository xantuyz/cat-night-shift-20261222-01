#!/usr/bin/env python3
"""Cat Night Shift entry: copy the pre-rendered entry.png to the output dir.

The grader sandbox has no Pillow, so this entrypoint is stdlib-only: it
copies the bundled PNG byte-for-byte and verifies size and SHA-256.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

EXPECTED_SHA256 = "a1e4ae3a94abd7c31c09837697c380cd501568ad3649bf3db03c4d4baebbe065"
MAX_BYTES = 1024 * 1024  # 1 MiB gate


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    data = src.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} > {MAX_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"entry.png sha256 mismatch: {digest}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png dimensions {width}x{height}, expected 1024x1024")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    dst = out / "entry.png"
    shutil.copyfile(src, dst)
    # read-back verification
    written = dst.read_bytes()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("written entry.png failed read-back verification")
    print(f"entry.png {len(written)} bytes sha256={EXPECTED_SHA256} -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
