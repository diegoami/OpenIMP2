"""Record a read-only identity manifest for one explicitly selected executable.

Streams SHA-256, reads the byte size and PE/version metadata without running the file, and
writes <out>/fingerprints/<sha256>.json. The manifest depends only on the file bytes and the
label, so an unchanged file produces an identical manifest. Absolute paths are never recorded.

Exit codes: 0 PE image, 1 not a PE image, 2 usage or access error, 3 differs from --compare.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

try:
    from tools import peinfo
except ImportError:  # run as a script from any working directory
    import peinfo

CHUNK = 1 << 20


def manifest(path, label=None):
    """Return the identity record of the file at path. The file is only opened for reading."""
    digest, size = hashlib.sha256(), 0
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK), b""):
            digest.update(chunk)
            size += len(chunk)
        record = {"schema": 1, "tool": "fingerprint.py", "file_name": path.name, "label": label,
                  "size": size, "sha256": digest.hexdigest(), "pe": None}
        handle.seek(0)
        try:
            record["pe"] = peinfo.summarize(handle)
        except peinfo.PEError:
            pass
    return record


def store(record, out):
    """Write the record under <out>/fingerprints/<sha256>.json unless an identical one exists."""
    folder = Path(out) / "fingerprints"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / (record["sha256"] + ".json")
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if not target.exists() or target.read_text(encoding="utf-8") != text:
        target.write_text(text, encoding="utf-8")
    return target


def differences(record, other):
    """Return the keys whose identity values differ. The label is not part of the identity."""
    return sorted(key for key in ("sha256", "size", "pe", "file_name") if record.get(key) != other.get(key))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="the one executable to fingerprint")
    parser.add_argument("--out", type=Path, default=Path(".local"), help="private output folder")
    parser.add_argument("--label", help="free text stored with the record")
    parser.add_argument("--compare", type=Path, help="a stored manifest to compare against")
    parser.add_argument("--quiet", action="store_true", help="print nothing on success")
    args = parser.parse_args()
    if not args.exe.is_file():
        parser.error("Select one existing executable file, not a directory or a missing path.")
    try:
        record = manifest(args.exe, args.label)
        target = store(record, args.out)
    except OSError:
        print("Cannot read or store the fingerprint. Check read permissions and the output folder.",
              file=sys.stderr)
        return 2
    code = 0 if record["pe"] else 1
    if args.compare:
        try:
            other = json.loads(args.compare.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            print("The comparison manifest is missing or unreadable.", file=sys.stderr)
            return 2
        changed = differences(record, other)
        if changed:
            print("DIFFERS from the comparison manifest in: " + ", ".join(changed))
            code = 3
        elif not args.quiet:
            print("IDENTICAL to the comparison manifest.")
    if not args.quiet:
        pe = record["pe"] or {}
        print(json.dumps({
            "sha256": record["sha256"], "size": record["size"],
            "format": pe.get("format"), "machine": pe.get("machine"),
            "linker_version": pe.get("linker_version"), "entry_va": pe.get("entry_va"),
            "product_version": (pe.get("version_info") or {}).get("product_version"),
            "manifest": str(target),
        }, sort_keys=True))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
