#!/usr/bin/env python3
"""Publish the Christmas bakery cat picture as /output/entry.png.

The artwork ships in this repository as a plain PNG asset
(assets/cat-bakery.png). This program validates that asset strictly
(PNG signature, chunk CRCs, IHDR dimensions, size cap) and then copies
it atomically to the output directory so the grader always sees either
the old file or the complete new one, never a partial write.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB

ROOT = Path(__file__).resolve().parent
ASSET = ROOT / "assets" / "cat-bakery.png"


def validate_png(data: bytes) -> None:
    """Raise ValueError unless data is a well-formed 1024x1024 PNG."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"asset is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset does not start with the PNG signature")

    offset = len(PNG_SIGNATURE)
    saw_ihdr = False
    saw_idat = False
    saw_iend = False
    first_chunk = True
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("truncated chunk header")
        (length,) = struct.unpack(">I", data[offset : offset + 4])
        chunk_type = data[offset + 4 : offset + 8]
        chunk_end = offset + 8 + length
        if chunk_end + 4 > len(data):
            raise ValueError(f"truncated {chunk_type!r} chunk")
        payload = data[offset + 8 : chunk_end]
        (stored_crc,) = struct.unpack(">I", data[chunk_end : chunk_end + 4])
        actual_crc = zlib.crc32(chunk_type + payload) & 0xFFFFFFFF
        if actual_crc != stored_crc:
            raise ValueError(f"CRC mismatch in {chunk_type!r} chunk")

        if first_chunk and chunk_type != b"IHDR":
            raise ValueError("first chunk is not IHDR")
        first_chunk = False
        if chunk_type == b"IHDR":
            if saw_ihdr:
                raise ValueError("duplicate IHDR chunk")
            saw_ihdr = True
            if length != 13:
                raise ValueError("IHDR chunk must be 13 bytes")
            width, height = struct.unpack(">II", payload[:8])
            if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
                raise ValueError(
                    f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, "
                    f"got {width}x{height}"
                )
            bit_depth, color_type = payload[8], payload[9]
            if bit_depth not in (1, 2, 4, 8, 16):
                raise ValueError(f"invalid IHDR bit depth {bit_depth}")
            if color_type not in (0, 2, 3, 4, 6):
                raise ValueError(f"invalid IHDR color type {color_type}")
            if payload[10] != 0 or payload[11] != 0:
                raise ValueError("unsupported IHDR compression/filter method")
            if payload[12] not in (0, 1):
                raise ValueError("invalid IHDR interlace method")
        elif chunk_type == b"IDAT":
            if not saw_ihdr:
                raise ValueError("IDAT before IHDR")
            saw_idat = True
        elif chunk_type == b"IEND":
            saw_iend = True
            if chunk_end + 4 != len(data):
                raise ValueError("trailing bytes after IEND")
        offset = chunk_end + 4

    if not saw_ihdr:
        raise ValueError("missing IHDR chunk")
    if not saw_idat:
        raise ValueError("missing IDAT chunk")
    if not saw_iend:
        raise ValueError("missing IEND chunk")


def publish(data: bytes, output_dir: Path) -> Path:
    """Atomically write data to <output_dir>/entry.png, mode 0644."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    tmp = output_dir / f".entry.png.tmp-{os.getpid()}"
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
        # Make the rename itself durable, then confirm what landed.
        dir_fd = os.open(output_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
        if target.stat().st_size != len(data):
            raise OSError("published entry.png has the wrong size")
    except BaseException:
        try:
            tmp.unlink()
        except FileNotFoundError:
            pass
        raise
    return target


def main() -> int:
    os.umask(0o022)
    data = ASSET.read_bytes()
    validate_png(data)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = publish(data, output_dir)
    print(f"wrote {target} ({len(data)} bytes, "
          f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
