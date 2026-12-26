"""Build the original toy fixture with a chosen compiler and record a build manifest.

The build is deterministic for a fixed compiler and flags: each source is compiled
to an object file and linked into <out>/toy.exe. <out>/build.json records the compiler
version, flags, source digests and output digest so two clean builds can be compared.

Exit codes: 0 built, 2 usage or build error.
"""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "toy"
SOURCES = ("util.c", "tables.c", "main.c")
DEFAULTS = {
    "i686-w64-mingw32-gcc": ["-std=c99", "-O2", "-fno-ident"],
    "gcc": ["-std=c99", "-O2", "-fno-ident"],
}


def sha256(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            value.update(chunk)
    return value.hexdigest()


def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)
    if result.returncode:
        sys.stderr.write(result.stderr)
        raise ValueError("Command failed: %s" % " ".join(command[:3]))
    return result.stdout


def link_flags(compiler):
    return ["-Wl,--no-insert-timestamp"] if "mingw" in compiler else []


def build(out, compiler, cflags=None, ldflags=None, sources=None):
    """Compile and link the fixture; return the manifest describing the build."""
    cflags = DEFAULTS.get(compiler, DEFAULTS["gcc"]) if cflags is None else cflags
    ldflags = link_flags(compiler) if ldflags is None else ldflags
    sources = SOURCES if sources is None else sources
    out = Path(out).resolve()  # commands run inside the fixture folder
    obj = out / "obj"
    obj.mkdir(parents=True, exist_ok=True)
    version = run([compiler, "--version"], FIXTURE).splitlines()[0]
    objects, inputs = [], []
    for name in sources:
        source = FIXTURE / name
        target = obj / (Path(name).stem + ".o")
        run([compiler, *cflags, "-c", name, "-o", str(target)], FIXTURE)
        objects.append(str(target))
        inputs.append({"source": "fixtures/toy/" + name, "sha256": sha256(source),
                       "object_sha256": sha256(target)})
    exe = out / "toy.exe"
    run([compiler, *objects, "-o", str(exe), *ldflags], FIXTURE)
    record = {
        "schema": 1, "tool": "build_fixture.py", "fixture": "toy", "compiler": version,
        "command": compiler, "cflags": cflags, "ldflags": ldflags, "sources": inputs,
        "output": {"name": "toy.exe", "size": exe.stat().st_size, "sha256": sha256(exe)},
    }
    (out / "build.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, required=True, help="build and output folder")
    parser.add_argument("--cc", default="i686-w64-mingw32-gcc", help="compiler command")
    parser.add_argument("--cflags", nargs="*", help="override compiler flags")
    parser.add_argument("--ldflags", nargs="*", help="override linker flags")
    args = parser.parse_args()
    try:
        record = build(args.out, args.cc, args.cflags, args.ldflags)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"output": record["output"], "compiler": record["compiler"]}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
