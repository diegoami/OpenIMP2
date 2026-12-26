"""Run the OpenIMP2 decompiler baseline on one executable with Ghidra headless.

Creates a disposable analysis project in a private folder, imports the executable,
runs the standard auto-analysis and the DecompBaseline post-script, and prints the
aggregate report. Before the analysis, functions can be defined at the targets of the
incremental-link jump table (--seed-ilt) and at the addresses of a file (--seed-file). Logs, the project and the per-function listing stay in the output
folder; nothing is written next to the executable, which is only read.

Exit codes: 0 completed, 2 usage or environment error, 4 analysis did not produce a report,
5 the report disagrees with its own per-function listing.
"""

import argparse
import csv
import json
import os
from collections import Counter
from pathlib import Path
import shutil
import subprocess
import sys
import time

SCRIPTS = Path(__file__).resolve().parent
DEFAULT_HEAP = "4G"


def find_ghidra(explicit):
    candidates = [explicit, os.getenv("GHIDRA_INSTALL_DIR")]
    for candidate in candidates:
        if candidate and (Path(candidate) / "support" / "analyzeHeadless").is_file():
            return Path(candidate)
    found = shutil.which("analyzeHeadless")
    return Path(found).resolve().parent.parent if found else None


def count_seeds(path):
    """Return the number of addresses in a seed file: one hexadecimal address per line, '#' starts a comment."""
    count = 0
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            int(line[2:] if line[:2].lower() == "0x" else line, 16)
            count += 1
    return count


def command(ghidra, project_dir, name, exe, out, timeout, heap, max_cpu, seed_ilt=False, seed_file=None):
    environment = dict(os.environ)
    java_home = environment.get("JAVA_HOME")
    if not java_home and not shutil.which("java"):
        return None, "Set JAVA_HOME to a JDK (Ghidra 12 needs Java 25) or put java on PATH."
    environment["JAVA_TOOL_OPTIONS"] = ("-Xmx%s %s" % (heap, environment.get("JAVA_TOOL_OPTIONS", ""))).strip()
    analyze = ghidra / "support" / ("analyzeHeadless.bat" if os.name == "nt" else "analyzeHeadless")
    args = [str(analyze), str(project_dir), name, "-import", str(exe), "-overwrite"]
    if seed_ilt:
        args += ["-preScript", "SeedIlt.java"]
    if seed_file is not None:
        args += ["-preScript", "SeedAddresses.java", str(seed_file)]
    args += ["-scriptPath", str(SCRIPTS), "-postScript", "DecompBaseline.java", str(out), str(timeout),
             "-log", str(out / "headless.log"), "-scriptlog", str(out / "script.log")]
    if max_cpu:
        args += ["-max-cpu", str(max_cpu)]
    return args, environment


def compare(report, previous):
    """Return the count keys that differ between two reports."""
    changes = {}
    for section in ("functions", "outcomes", "internal_by_block", "outcomes_by_block", "bytes"):
        before, after = previous.get(section, {}), report.get(section, {})
        keys = sorted(set(before) | set(after))
        differing = {key: [before.get(key), after.get(key)] for key in keys if before.get(key) != after.get(key)}
        if differing:
            changes[section] = differing
    if previous.get("program", {}).get("sha256") != report["program"]["sha256"]:
        changes["program"] = "different executable digest"
    return changes


def aggregate(report):
    program = dict(report["program"])
    program.pop("path", None)
    return {key: report[key] for key in ("schema", "tool", "ghidra", "configuration", "timeout_seconds", "functions",
                                         "outcomes", "internal_by_block", "bytes", "decompile_seconds",
                                         "elapsed_seconds", "cancelled")} | {"program": program}


def read_rows(path):
    """Return the per-function listing rows as dicts with numeric fields."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["size"] = int(row["size"])
    return rows


def verify(report, rows):
    """Cross-check the aggregate report against its per-function listing; return problems."""
    problems = []
    outcomes = Counter(row["outcome"] for row in rows)
    if len(rows) != report["functions"]["internal"]:
        problems.append("rows %d != internal %d" % (len(rows), report["functions"]["internal"]))
    if len({row["address"] for row in rows}) != len(rows):
        problems.append("duplicate function addresses in the listing")
    if dict(outcomes) != {key: value for key, value in report["outcomes"].items() if value}:
        problems.append("outcomes disagree with the listing")
    if sum(row["size"] for row in rows) != report["bytes"]["eligible_body_bytes"]:
        problems.append("eligible body bytes disagree with the listing")
    if sum(row["size"] for row in rows if row["outcome"] == "ok") != report["bytes"]["ok_body_bytes"]:
        problems.append("ok body bytes disagree with the listing")
    if dict(Counter(row["block"] for row in rows)) != report["internal_by_block"]:
        problems.append("block counts disagree with the listing")
    if max((row["size"] for row in rows), default=0) != report["bytes"]["largest_eligible_body"]:
        problems.append("largest body disagrees with the listing")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--exe", type=Path, required=True, help="executable to import (read only)")
    parser.add_argument("--project-dir", type=Path, required=True, help="private disposable project folder")
    parser.add_argument("--name", default="OpenIMP2Baseline", help="project name")
    parser.add_argument("--out", type=Path, required=True, help="private output folder")
    parser.add_argument("--ghidra", help="Ghidra installation folder (or GHIDRA_INSTALL_DIR)")
    parser.add_argument("--timeout", type=int, default=30, help="decompiler seconds per function")
    parser.add_argument("--hours", type=float, default=12.0, help="overall limit before the run is abandoned")
    parser.add_argument("--heap", default=DEFAULT_HEAP, help="JVM heap, for example 4G")
    parser.add_argument("--max-cpu", type=int, help="limit analysis threads")
    parser.add_argument("--compare", type=Path, help="a previous baseline_full.json")
    parser.add_argument("--seed-ilt", action="store_true",
                        help="define functions from the incremental-link jump table before analysis")
    parser.add_argument("--seed-file", type=Path,
                        help="file of hexadecimal virtual addresses, one per line, to define as functions before the analysis")
    parser.add_argument("--fresh", action="store_true", help="delete an existing project folder first")
    args = parser.parse_args()
    ghidra = find_ghidra(args.ghidra)
    if ghidra is None:
        parser.error("Ghidra not found. Pass --ghidra or set GHIDRA_INSTALL_DIR.")
    args.exe, args.project_dir = args.exe.resolve(), args.project_dir.resolve()  # Ghidra needs absolute paths
    if any(part.startswith(".") for part in args.project_dir.parts):
        parser.error("Ghidra refuses project folders with a path element starting with '.' such as .local. "
                     "Choose a private folder outside the checkout, for example ~/openimp2-ghidra/run1.")
    if not args.exe.is_file():
        parser.error("Select one existing executable file.")
    seeded = None
    if args.seed_file is not None:
        if not args.seed_file.is_file():
            parser.error("Seed file does not exist.")
        try:
            seeded = count_seeds(args.seed_file)
        except ValueError:
            parser.error("Seed file: one hexadecimal virtual address per line.")
        if not seeded:
            parser.error("Seed file holds no address.")
    if args.out.resolve().is_relative_to(args.exe.resolve().parent):
        parser.error("Keep the output folder outside the executable's folder.")
    if args.fresh and args.project_dir.exists():
        shutil.rmtree(args.project_dir)
    if (args.project_dir / (args.name + ".gpr")).exists():
        parser.error("The project already exists. Choose a fresh --project-dir or pass --fresh.")
    args.project_dir.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    invocation, environment = command(ghidra, args.project_dir, args.name, args.exe, args.out.resolve(),
                                      args.timeout, args.heap, args.max_cpu, args.seed_ilt,
                                      args.seed_file.resolve() if args.seed_file is not None else None)
    if invocation is None:
        parser.error(environment)
    started = time.time()
    with open(args.out / "run.log", "w", encoding="utf-8", errors="replace") as log:
        log.write(" ".join(invocation) + "\n")
        log.flush()
        try:
            code = subprocess.call(invocation, env=environment, stdout=log, stderr=subprocess.STDOUT,
                                   timeout=args.hours * 3600)
        except subprocess.TimeoutExpired:
            code = "timeout"
        except OSError as exc:
            parser.error("Could not start Ghidra: %s" % exc.strerror)
    report_path = args.out / "baseline_full.json"
    if not report_path.is_file():
        print("No baseline report was produced (Ghidra exit %s). See %s" % (code, report_path.with_name("run.log")),
              file=sys.stderr)
        return 4
    report = json.loads(report_path.read_text(encoding="utf-8"))
    report["ghidra"]["heap"] = args.heap
    report["configuration"] = {"analysis": "Ghidra default auto-analysis",
                               "pre_script": "SeedIlt.java" if args.seed_ilt else None,
                               "seeded_addresses": seeded}
    report["wall_seconds"] = round(time.time() - started, 1)
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(aggregate(report), indent=2, sort_keys=True))
    problems = verify(report, read_rows(args.out / "functions.csv"))
    print("ARTIFACTS: " + ("consistent" if not problems else "INCONSISTENT " + "; ".join(problems)))
    if args.compare:
        previous = json.loads(args.compare.read_text(encoding="utf-8"))
        changes = compare(report, previous)
        print("COMPARED WITH PREVIOUS RUN: " + ("identical counts" if not changes else json.dumps(changes, sort_keys=True)))
    return 0 if not problems else 5


if __name__ == "__main__":
    raise SystemExit(main())
