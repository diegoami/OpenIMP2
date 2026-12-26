"""Exercise the evidence report on the original toy program.

Builds the toy twice (two clean builds) and once more with deliberately different
flags, then writes two evidence reports:

- names-only: a single verified name record for the known function `toy_clamp`.
  Every other measure, including compilation and binary identity, stays untested.
- full: the name record, a compilation record for the toy's own source, a verified
  binary identity between the two clean builds and a failed one against the
  different build.

The exercise validates reporting machinery only. It says nothing about any
commercial build. Exit codes: 0 written, 2 build or usage error.
"""

import argparse
import json
from pathlib import Path

try:
    from tools import build_fixture, compare_bytes, evidence
except ImportError:  # run as a script from any working directory
    import build_fixture
    import compare_bytes
    import evidence

AUTHORED_FUNCTIONS = 8
NAMED_FUNCTION = "toy_clamp"


def identity_record(evidence_path, build, comparison, configuration):
    """Turn a raw comparison into a binary identity record about `build`."""
    Path(evidence_path).write_text(json.dumps(comparison, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    identical = comparison["identical"]
    return evidence.record(
        build, "binary_identity", "verified" if identical else "failed",
        subject={"sha256": comparison["candidate"]["sha256"], "size": comparison["candidate"]["size"]},
        method={"tool": "compare_bytes.py", "tool_version": "1", "reference": str(evidence_path),
                "configuration": configuration},
        scope="whole file, raw byte comparison",
        denominator={"count": comparison["compared_bytes"], "unit": "bytes"},
        numerator=comparison["compared_bytes"] - comparison["differing_bytes"],
        detail=None if identical else "%d bytes differ; first at offset %d" % (
            comparison["differing_bytes"], comparison["first_difference"]),
        confidence="high",
        limitations=["Raw identity only; normalized comparisons are not credited."])


def run(out, compiler="i686-w64-mingw32-gcc"):
    """Build the toy variants and write the reports; return the full report object."""
    out = Path(out).resolve()
    builds = {}
    for name, flags in (("a", None), ("a2", None), ("b", ["-std=c99", "-O0", "-fno-ident"])):
        folder = out / ("toy-" + name)
        if not (folder / "build.json").is_file():
            build_fixture.build(folder, compiler, flags)
        builds[name] = json.loads((folder / "build.json").read_text(encoding="utf-8"))
    target = builds["a"]["output"]
    build = {"sha256": target["sha256"], "size": target["size"]}

    names = evidence.Report(build, revision="toy")
    names.add(evidence.record(
        build, "name_attribution", "verified",
        method={"tool": "source", "tool_version": "1", "reference": "fixtures/toy/util.c"},
        scope="the known function %s in the toy source" % NAMED_FUNCTION,
        denominator={"count": 1, "unit": "functions"}, numerator=1, confidence="high",
        limitations=["The name is known from the original source, not recovered from a binary."]))
    names.write(out / "report_names_only.json")

    full = evidence.Report(build, revision="toy")
    full.add(names.records["name_attribution"])
    full.add(evidence.record(
        build, "name_attribution", "verified",
        method={"tool": "build_fixture.py", "tool_version": "1", "reference": "fixtures/toy/"},
        scope="authored functions of the toy", denominator={"count": AUTHORED_FUNCTIONS, "unit": "functions"},
        numerator=AUTHORED_FUNCTIONS, confidence="high",
        limitations=["Names are taken from the source the fixture was built from."]))
    full.add(evidence.record(
        build, "compilation", "verified",
        method={"tool": "build_fixture.py", "tool_version": "1", "reference": str(out / "toy-a" / "build.json"),
                "configuration": builds["a"]["compiler"]},
        scope="toy translation units", denominator={"count": len(builds["a"]["sources"]), "unit": "units"},
        numerator=len(builds["a"]["sources"]), confidence="high",
        limitations=["The toy's own source compiles; this is not recovered code."]))
    same, _ = compare_bytes.compare(out / "toy-a" / "toy.exe", out / "toy-a2" / "toy.exe")
    full.add(identity_record(out / "compare_same.json", build, same, "raw"))
    other, _ = compare_bytes.compare(out / "toy-a" / "toy.exe", out / "toy-b" / "toy.exe")
    different = evidence.validate(identity_record(out / "compare_other.json", build, other, "raw"))
    full.write(out / "report_full.json")
    return full, names, different


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, required=True, help="private output folder")
    parser.add_argument("--cc", default="i686-w64-mingw32-gcc")
    args = parser.parse_args()
    try:
        full, names, different = run(args.out, args.cc)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"names_only": names.summary(), "full": full.summary(),
                      "different_build": evidence.fraction(different)}, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
