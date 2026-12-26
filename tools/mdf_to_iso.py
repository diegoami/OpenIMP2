"""Convert a raw CD image in Media Descriptor format (.mdf) to a plain ISO 9660 image.

Every raw sector starts with a 12-byte sync pattern and a 4-byte header, followed by
2048 bytes of user data, 288 bytes of error-correction data and, in some images, 96
bytes of subchannel data (2352 or 2448 bytes per sector). Only the user data is copied.
The source is only read. The console prints the sector count, the stride and the MD5 of
the source so it can be checked against the archive's checksum list.

Exit codes: 0 converted, 2 usage error, 3 not a recognisable Mode 1 raw image.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

SYNC = b"\x00\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\x00"
USER_OFFSET, USER_BYTES = 16, 2048


def detect_stride(size, head):
    """Return 2448, 2352 or None for a raw image of `size` bytes with the given head."""
    candidates = [stride for stride in (2448, 2352) if size % stride == 0]
    if not candidates:
        return None
    if len(candidates) == 2 and len(head) >= 2 * 2352:
        # Ambiguous sizes are settled by the sync pattern of the second sector.
        return 2448 if head[2448:2460] == SYNC else 2352 if head[2352:2364] == SYNC else None
    return candidates[0]


def convert(source, target):
    """Copy the user data of every Mode 1 sector into a new ISO image; return a report."""
    source, target = Path(source), Path(target)
    size = source.stat().st_size
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(source, "rb") as src:
        stride = detect_stride(size, src.read(2 * 2448))
        if stride is None:
            raise ValueError("The file size is not a whole number of raw sectors.")
        src.seek(0)
        digest, sectors = hashlib.md5(), 0
        with open(target, "wb") as dst:
            while True:
                sector = src.read(stride)
                if not sector:
                    break
                digest.update(sector)
                if sector[:12] != SYNC or len(sector) != stride or sector[15] != 1:
                    raise ValueError("Sector %d is not a Mode 1 data sector." % sectors)
                dst.write(sector[USER_OFFSET:USER_OFFSET + USER_BYTES])
                sectors += 1
    return {"sectors": sectors, "sector_bytes": stride, "iso_bytes": sectors * USER_BYTES,
            "source_md5": digest.hexdigest(), "source_sha256": sha256_of(source)}


def sha256_of(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 22), b""):
            value.update(chunk)
    return value.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    try:
        report = convert(args.source, args.target)
    except OSError:
        parser.error("Cannot read the source or write the target.")
    except ValueError as exc:
        print("Not a recognisable raw image: %s" % exc, file=sys.stderr)
        return 3
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
