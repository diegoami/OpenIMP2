"""Record a read-only identity manifest for one explicitly selected executable.

Streams SHA-256, reads the byte size and PE/version metadata without running the file, and
writes <out>/fingerprints/<sha256>.json. The manifest depends only on the file bytes and the
label, so an unchanged file produces an identical manifest. Absolute paths are never recorded.
An existing manifest is never modified: a run records what is missing and leaves every stored
manifest byte for byte, whatever label it is given. With --compare the stored manifest is
loaded and validated before anything is written; a missing or malformed one is an error, never
created and never reported as identical.

Exit codes: 0 PE image, 1 not a PE image, 2 usage or access error (including a missing or
malformed comparison manifest), 3 differs from --compare.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

try:
    from tools import peinfo
except ImportError:  # run as a script from any working directory
    import peinfo

CHUNK = 1 << 20
DIGEST = re.compile(r"^[0-9a-f]{64}$")


class PinError(ValueError):
    """The comparison manifest is missing, unreadable or not a manifest of this tool."""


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


def text_of(record):
    return json.dumps(record, indent=2, sort_keys=True) + "\n"


def target_path(record, out):
    return Path(out) / "fingerprints" / (record["sha256"] + ".json")


def store(record, out):
    """Write the record under <out>/fingerprints/<sha256>.json unless a manifest is already stored there.

    A stored manifest is kept byte for byte: it is the record of what was seen first, and a
    later run with another label does not replace it.
    """
    target = target_path(record, out)
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text_of(record), encoding="utf-8")
    return target


def load_pin(path):
    """Return the stored manifest at path. Raise PinError when it is missing, unreadable or not a manifest."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError:
        raise PinError("The comparison manifest is missing or unreadable.") from None
    except ValueError:
        raise PinError("The comparison manifest is not valid JSON.") from None
    if (not isinstance(data, dict) or data.get("schema") != 1
            or not isinstance(data.get("sha256"), str) or not DIGEST.match(data["sha256"])
            or not isinstance(data.get("size"), int) or isinstance(data["size"], bool) or data["size"] < 0
            or not isinstance(data.get("file_name"), str) or not data["file_name"]
            or "pe" not in data or not (data["pe"] is None or isinstance(data["pe"], dict))):
        raise PinError("The comparison manifest is not a manifest written by this tool.")
    return data


def kept(target, record):
    """True when a manifest is already stored at target and differs from the one this run would write."""
    try:
        return target.read_text(encoding="utf-8") != text_of(record)
    except OSError:
        return False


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
    pin = None
    if args.compare:
        # The comparison manifest is evidence: read and check it before anything is written.
        try:
            pin = load_pin(args.compare)
        except PinError as exc:
            print(str(exc), file=sys.stderr)
            return 2
    try:
        record = manifest(args.exe, args.label)
        target = store(record, args.out)
    except OSError:
        print("Cannot read or store the fingerprint. Check read permissions and the output folder.",
              file=sys.stderr)
        return 2
    code = 0 if record["pe"] else 1
    if pin is not None:
        changed = differences(record, pin)
        if changed:
            print("DIFFERS from the comparison manifest in: " + ", ".join(changed))
            code = 3
        elif not args.quiet:
            print("IDENTICAL to the comparison manifest.")
    if not args.quiet:
        if kept(target, record):
            print("A manifest of this file was already stored and was kept unchanged.")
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
