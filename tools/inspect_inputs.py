"""Classify research inputs by content and write a private inventory listing.

Prints aggregate counts only. File names, relative paths and digests go to
<out>/inventory/<listing id>.json, which is identical for an unchanged installation.
Nothing is written inside the installation and no file is executed.

Exit codes: 0 at least one PE image found, 1 none, 2 path or access error.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

try:
    from tools.preflight import DEFAULT_ROOT, EXTENSIONS, linked
except ImportError:  # run as a script from any working directory
    from preflight import DEFAULT_ROOT, EXTENSIONS, linked

CHUNK = 1 << 22
SNIFF = 1 << 16
# Generic container signatures, checked before anything is decoded as text.
MAGICS = ((b"%PDF", "pdf"), (b"ITSF", "chm"), (b"LZ", "winhelp"), (b"PK\x03\x04", "zip"), (b"RIFF", "riff"),
          (b"OggS", "ogg"), (b"BM", "bmp"), (b"\x89PNG", "png"), (b"GIF8", "gif"), (b"\x00\x01\x00\x00", "ico"),
          (b"rsrc", "resource-archive"))
MAP_MARKERS = (b"Timestamp is", b"Preferred load address is", b"Publics by Value")


def classify(path):
    """Return a content kind for one file, reading at most the first 64 KiB."""
    with open(path, "rb") as handle:
        head = handle.read(SNIFF)
    for magic, kind in MAGICS:
        if head.startswith(magic):
            return kind
    if head.startswith(b"MZ"):
        offset = int.from_bytes(head[0x3C:0x40], "little") if len(head) >= 0x40 else -1
        return "pe-image" if 0 <= offset <= len(head) - 4 and head[offset:offset + 4] == b"PE\0\0" else "mz-unknown"
    if b"\0" in head:
        return "binary"
    if sum(marker in head for marker in MAP_MARKERS) >= 2:
        return "linker-map"
    printable = sum(0x20 <= byte < 0x7F or byte in (0x09, 0x0A, 0x0D) for byte in head)
    return "text" if head and printable >= 0.95 * len(head) else "binary"


def digest(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            value.update(chunk)
    return value.hexdigest()


def inspect(root):
    """Walk the installation and return the private listing and its aggregate summary."""
    if not root.is_dir() or linked(root):
        raise ValueError("Choose an existing installation directory without a link or junction.")
    files = []
    pending = [root]
    while pending:
        for path in sorted(pending.pop().iterdir()):
            if linked(path):
                continue
            if path.is_dir():
                pending.append(path)
            elif path.is_file():
                files.append(path)
    records = []
    for path in files:
        relative = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()
        category = next((group for group, suffixes in EXTENSIONS.items() if suffix in suffixes), "other")
        records.append({"path": relative, "category": category, "kind": classify(path),
                        "size": path.stat().st_size, "sha256": digest(path)})
    # Path order differs between operating systems; sort by the relative string instead.
    records.sort(key=lambda record: record["path"])
    # The schema version is part of the listing id: ids are comparable only for the same version.
    listing = {"schema": 2, "tool": "inspect_inputs.py", "files": records}
    return listing


def summary(listing):
    counts, total = {}, 0
    for record in listing["files"]:
        category = counts.setdefault(record["category"], {})
        category[record["kind"]] = category.get(record["kind"], 0) + 1
        total += record["size"]
    return {"files": len(listing["files"]), "bytes": total,
            "by_category": {name: dict(sorted(kinds.items())) for name, kinds in sorted(counts.items())}}


def listing_id(listing):
    canonical = json.dumps(listing, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(os.getenv("OPENIMP2_GAME_DIR") or DEFAULT_ROOT))
    parser.add_argument("--out", type=Path, default=Path(".local"), help="private output folder")
    args = parser.parse_args()
    if os.name != "nt" and str(args.root) == DEFAULT_ROOT:
        parser.error("The default path requires Windows. Use --root for a mounted directory.")
    try:
        if args.out.resolve().is_relative_to(args.root.resolve()):
            parser.error("Keep the output folder outside the installation.")
        listing = inspect(args.root)
    except ValueError as exc:
        parser.error(str(exc))
    except OSError:
        parser.error("Cannot inventory the directory. Check read permissions and retry.")
    report = summary(listing)
    report["listing_id"] = listing_id(listing)
    try:
        folder = args.out / "inventory"
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / (report["listing_id"] + ".json")
        if not target.exists():
            target.write_text(json.dumps(listing, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    except OSError:
        parser.error("Cannot write the private listing. Check the output folder.")
    report["listing"] = str(target)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if any(record["kind"] == "pe-image" for record in listing["files"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
