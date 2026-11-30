#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.

Writes the entry image (a single AI-generated picture of a cat wedged
into a cardboard box far too small for it) to /output/entry.png.

The picture is bundled in this repository as entry.jpg (JPEG, 1024x1024,
quality 92). The gate accepts a whole PNG or JPEG at /output/entry.png,
so the program copies the bundled JPEG bytes verbatim to that path after
validating them with the standard library only: no network, no extra
dependencies, fully deterministic.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "entry.jpg")
OUTPUT = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def read_jpeg_dimensions(path):
    """Return (width, height) of a JPEG by parsing its SOF marker.

    Pure-stdlib scan: JPEG files are a sequence of markers; the Start Of
    Frame marker (0xC0-0xCF except 0xC4, 0xC8, 0xCC) carries height then
    width as two big-endian 16-bit values.
    """
    with open(path, "rb") as fh:
        head = fh.read(2)
        if head != b"\xff\xd8":
            raise ValueError("not a JPEG: missing SOI marker")
        while True:
            byte = fh.read(1)
            if not byte:
                raise ValueError("not a JPEG: ran out of data")
            if byte != b"\xff":
                continue
            marker = fh.read(1)
            if not marker or marker == b"\xff":
                continue
            code = marker[0]
            if code == 0xD9:  # EOI before any SOF
                raise ValueError("not a JPEG: no SOF marker found")
            if code in (0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6, 0xD7):
                continue  # standalone markers, no length field
            (length,) = struct.unpack(">H", fh.read(2))
            if 0xC0 <= code <= 0xCF and code not in (0xC4, 0xC8, 0xCC):
                fh.read(1)  # precision byte
                height, width = struct.unpack(">HH", fh.read(4))
                return width, height
            fh.seek(length - 2, os.SEEK_CUR)


def main():
    if not os.path.isfile(ASSET):
        print(f"missing bundled image: {ASSET}", file=sys.stderr)
        return 1

    size = os.path.getsize(ASSET)
    if size > MAX_BYTES:
        print(f"bundled image too large: {size} bytes", file=sys.stderr)
        return 1

    # A truncated JPEG would still parse its SOF header, so refuse one
    # outright: a whole JPEG ends with the EOI marker FF D9.
    with open(ASSET, "rb") as fh:
        fh.seek(-2, os.SEEK_END)
        if fh.read(2) != b"\xff\xd9":
            print("bundled image truncated: missing EOI marker",
                  file=sys.stderr)
            return 1

    width, height = read_jpeg_dimensions(ASSET)
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"bundled image too big: {width}x{height}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)

    written = os.path.getsize(OUTPUT)
    if written != size:
        print("copy mismatch: output differs from bundled image",
              file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT}: {width}x{height} JPEG, {written} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
