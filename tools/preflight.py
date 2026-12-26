"""List likely research inputs by category without reading file contents."""

import argparse
import json
import os
from pathlib import Path
import stat

DEFAULT_ROOT = r"C:\Program Files\GOG Galaxy\Games\Imperialism II"
EXTENSIONS = {
    "executables": {".exe"},
    "linker_map_candidates": {".map"},
    "resource_candidates": {".rsrc", ".gob"},
    "manual_candidates": {".pdf", ".chm", ".hlp"},
}


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def inventory(root):
    if not root.is_dir() or linked(root):
        raise ValueError("Choose an existing installation directory without a link or junction.")
    counts = dict.fromkeys(EXTENSIONS, 0)
    skipped = 0
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            if linked(path):
                skipped += 1
            elif path.is_dir():
                pending.append(path)
            elif path.is_file():
                for group, suffixes in EXTENSIONS.items():
                    if path.suffix.lower() in suffixes:
                        counts[group] += 1
    return {"counts": counts, "skipped_links": skipped}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(os.getenv("OPENIMP2_GAME_DIR") or DEFAULT_ROOT))
    args = parser.parse_args()
    if os.name != "nt" and str(args.root) == DEFAULT_ROOT:
        parser.error("The default path requires Windows. Use --root for a mounted directory.")
    try:
        report = inventory(args.root)
    except ValueError as exc:
        parser.error(str(exc))
    except OSError:
        parser.error("Cannot inventory the directory. Check read permissions and retry.")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["counts"]["executables"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
