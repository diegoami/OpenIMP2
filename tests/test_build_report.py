import argparse
import itertools
import json
import os
from itertools import chain
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import build_report
from tools import ledger as L

ROOT = Path(__file__).resolve().parents[1]
TARGET = {"sha256": "ab" * 32, "size": 4000}


def classification():
    return {"target": TARGET, "functions": {"listed": 20}, "code_section": {
        "jump_table_bytes": 50, "function_bytes": 1500, "padding_bytes": 400, "undiscovered_bytes": 50, "unclassified_bytes": 0}}


def reconciliation():
    classes = {
        "code.function": {"bytes": 1500, "exact": 10, "exact_by_origin": {"authored": 10, "linker": 0}, "unresolved": 1400,
                          "approximate": 90, "gap": 0},
        "code.pad-nop": {"bytes": 100, "exact": 4, "exact_by_origin": {"authored": 0, "linker": 4}, "unresolved": 0, "gap": 96},
        "code.pad-int3": {"bytes": 300, "exact": 6, "exact_by_origin": {"authored": 0, "linker": 6}, "unresolved": 0, "gap": 294},
        "code.undiscovered": {"bytes": 50, "exact": 0, "exact_by_origin": {}, "unresolved": 0, "approximate": 20, "gap": 30},
        "data.rdata": {"bytes": 1000, "exact": 5, "exact_by_origin": {"authored": 5, "linker": 0}, "unresolved": 995, "gap": 0},
        "reloc": {"bytes": 1000, "exact": 0, "exact_by_origin": {}, "unresolved": 1000, "gap": 0}}
    return {"target": TARGET, "classes": classes,
            "ledger": {"unique_bytes_by_status": {"exact": 25, "approximate": 110, "unresolved": 3395}},
            "gaps": {"bytes": 420, "intervals": 9},
            "gap_bytes_by_class": {"code.pad-nop": 96, "code.pad-int3": 294, "code.undiscovered": 30}}


MODULE = {"target": TARGET, "summary": {"linked": {"exact": 10, "compared": 29}, "object": {"exact_outside_relocations": 29, "compared": 29}},
          "tool": "module_evidence.py"}   # several keys, so that a count of builds can never pass by counting keys
COVERAGE = {"function_discovery": {"eligible_entries": 100, "decompiler_entries": 20}}
LIBRARY = {"target": TARGET, "total": {"image_bytes_located": 200}, "versions": {"different": 3, "decisive": {"RTM": 3}}}
IMPORTS = {"target": TARGET, "imports_by_name": 2, "imports_by_ordinal": 1,
           "import_thunks": {"count": 5, "resolved_to_import_slot": 4, "distinct_import_slots": 3},
           "iat": {"slots_total": 8, "slots_by_kind": {"import": 3, "terminator": 2, "padding": 3, "unmapped": 0},
                   "padding_rule": "rule", "dlls_following_padding_rule": 1, "dlls_checked_for_padding": 2}}


M1, M2 = "11" * 32, "22" * 32          # module identifiers (digests of a module's scope)
B1, B2, B3 = "aa" * 32, "bb" * 32, "cc" * 32     # build identifiers (digests of linked builds)


def identified(module, build):
    """A summary that carries its module and build identifiers, as tools/module_evidence.py writes them."""
    return dict(MODULE, identity={"module": module, "build": build})


def arguments(module=None, **overrides):
    values = dict(classification=classification(), reconciliation=reconciliation(),
                  module=[("m4", None, MODULE), ("m4", None, MODULE)], library_match=LIBRARY,
                  coverage=COVERAGE, ledger_before=None, ledger_after=None, revision="r1", imports=None)
    values.update(overrides)
    if module is not None:
        values["module"] = module
    return argparse.Namespace(**values)


class BuildReportTests(unittest.TestCase):
    def args(self, **overrides):
        return arguments(**overrides)

    def test_measures_and_their_denominators(self):
        measures = build_report.report(self.args())["measures"]
        self.assertEqual(measures["exact_functions"], {
            "status": "measured", "numerator": 10, "denominator": 100, "module_scope": {"exact": 10, "compared": 29},
            "identical_outside_relocations": 29, "how": measures["exact_functions"]["how"]})
        self.assertEqual(measures["exact_code_bytes"]["numerator"], {"authored_function_bytes": 10, "linker_origin_padding_and_filler": 10})
        self.assertEqual(measures["exact_code_bytes"]["denominator"], {"mapped_code_bytes": 2000, "code_bytes_that_are_not_padding": 1600})
        self.assertEqual(measures["library_code_bytes"], {
            "status": "measured", "numerator": 200, "denominator": 2000,
            "ledger_status": "approximate (equal to the library bytes outside the relocation sites; never exact)",
            "how": measures["library_code_bytes"]["how"]})
        self.assertEqual(measures["exact_data_bytes"]["numerator"], {"authored": 5})
        self.assertEqual((measures["modules_complete"]["numerator"], measures["modules_complete"]["denominator"],
                          measures["modules_complete"]["clean_builds_per_module"]), (1, None, {"m4": 2}))
        self.assertEqual(measures["unresolved_bytes"]["by_class"], {"code.function": 1400, "data.rdata": 995, "reloc": 1000})
        self.assertEqual((measures["unresolved_bytes"]["numerator"], measures["uncovered_bytes"]["numerator"]), (3395, 420))
        self.assertEqual(measures["differing_file_bytes"]["status"], "unknown")
        self.assertEqual(measures["import_thunks_attributed"]["status"], "unknown")
        self.assertEqual(measures["iat_slots_accounted"]["reason"], "no imports summary supplied")
        imports = build_report.report(self.args(imports=IMPORTS))["measures"]
        self.assertEqual((imports["import_thunks_attributed"]["numerator"], imports["import_thunks_attributed"]["denominator"],
                          imports["import_thunks_attributed"]["distinct_import_slots"]), (4, 5, 3))
        accounted = imports["iat_slots_accounted"]
        self.assertEqual((accounted["numerator"], accounted["denominator"], accounted["imports_by_name"],
                          accounted["imports_by_ordinal"], accounted["padding_slots"], accounted["padding_rule"]["dlls_following_it"]),
                         (8, 8, 2, 1, 3, 1))
        with self.assertRaises(ValueError):
            build_report.report(self.args(imports=dict(IMPORTS, target={"sha256": "cd" * 32, "size": 1})))
        self.assertEqual(measures["regressions"], {"status": "unknown", "numerator": None, "denominator": None,
                                                   "reason": "no pair of ledger revisions supplied"})
        self.assertEqual(measures["library_versions"], LIBRARY["versions"])
        self.assertIn("no digest", measures["exact_functions"]["how"])

    def test_missing_inputs_are_unknown_and_other_targets_are_rejected(self):
        measures = build_report.report(self.args(module=[], library_match=None, coverage=None))["measures"]
        regressed = dict(MODULE, summary=dict(MODULE["summary"], linked={"exact": 9, "compared": 29}))
        with self.assertRaises(ValueError):
            build_report.report(self.args(module=[("m4", None, MODULE), ("m4", None, regressed)]))
        self.assertEqual((measures["exact_functions"]["status"], measures["exact_functions"]["numerator"]), ("unknown", None))
        self.assertEqual(measures["library_code_bytes"]["status"], "unknown")
        self.assertNotIn("library_versions", measures)
        with self.assertRaises(ValueError):
            build_report.report(self.args(module=[("m4", None, dict(MODULE, target={"sha256": "cd" * 32, "size": 1}))]))
        with self.assertRaises(ValueError):
            build_report.report(self.args(coverage={"function_discovery": {"eligible_entries": 100, "decompiler_entries": 21}}))

    def ledger(self, revision, ranges, target=TARGET):
        """A ledger of one revision whose exact ranges are the 'exact' entries of ranges."""
        item = L.Ledger(dict(target), revision, [(0, target["size"], "file")])
        for entry in ranges:
            item.add(*entry)
        return item

    EXACT = [(0, 100, "stub", "linker", "exact", "table"), (200, 260, "code", "authored", "exact", "f1")]
    LOOSE = [(0, 100, "stub", "linker", "approximate", "table"), (200, 240, "code", "authored", "exact", "f1"),
             (300, 320, "data", "authored", "exact", "new")]

    def test_regressions_come_from_the_ledger_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            before, after = self.ledger("r0", self.EXACT), self.ledger("r1", self.LOOSE)
            after.declare("table", "exact", "approximate", "never compared", [(0, 100)])
            result = build_report.report(self.args(ledger_before=before.save(Path(tmp)), ledger_after=after.save(Path(tmp))))
            self.assertEqual(result["measures"]["regressions"], {
                "status": "measured", "numerator": 20, "denominator": 160, "reclassified_bytes": 100, "gained_bytes": 20,
                "revision": ["r0", "r1"], "how": result["measures"]["regressions"]["how"]})

    def test_regressions_are_bound_to_the_reported_target_and_revision(self):
        foreign = {"sha256": "cd" * 32, "size": TARGET["size"]}       # another executable of the same size
        with tempfile.TemporaryDirectory() as tmp:
            def saved(revision, ranges, target=TARGET):
                return self.ledger(revision, ranges, target).save(Path(tmp))

            pair = lambda before, after, **more: self.args(ledger_before=before, ledger_after=after, **more)  # noqa: E731
            for before, after in ((saved("f0", self.EXACT, foreign), saved("f1", self.LOOSE, foreign)),
                                  (saved("x0", self.EXACT, foreign), saved("r1", self.LOOSE)),
                                  (saved("r0", self.EXACT), saved("x1", self.LOOSE, foreign))):
                with self.assertRaises(ValueError, msg="ledgers of another executable passed") as caught:
                    build_report.report(pair(before, after))
                self.assertIn("another executable", str(caught.exception))
            stale = [(pair(saved("r0", self.EXACT), saved("r1", self.LOOSE), revision="r2"), "describes revision"),
                     (pair(saved("r1", self.EXACT), saved("r1", self.LOOSE)), "the same as the current one"),
                     (pair(saved("r0", self.EXACT), saved("r1", self.LOOSE), revision=None), "Name the revision")]
            for args, message in stale:
                with self.assertRaises(ValueError, msg=message) as caught:
                    build_report.report(args)
                self.assertIn(message, str(caught.exception))
            before, after = saved("r0", self.EXACT), saved("r1", self.LOOSE)
            measured = build_report.report(pair(before, after))["measures"]["regressions"]
            # without a declaration the lowered table is a regression like any other lost byte
            self.assertEqual((measured["status"], measured["revision"], measured["numerator"]), ("measured", ["r0", "r1"], 120))
            declared = self.ledger("r1d", self.LOOSE)
            declared.declare("table", "exact", "approximate", "never compared", [(0, 100)])
            measured = build_report.report(pair(before, declared.save(Path(tmp)), revision="r1d"))["measures"]["regressions"]
            self.assertEqual((measured["numerator"], measured["reclassified_bytes"], measured["revision"]), (20, 100, ["r0", "r1d"]))

    def test_cli_rejects_invalid_ledgers_without_publishing_a_report(self):
        foreign = {"sha256": "cd" * 32, "size": TARGET["size"]}
        with tempfile.TemporaryDirectory() as tmp:
            for name, data in (("c.json", classification()), ("r.json", reconciliation()), ("m.json", MODULE),
                              ("m2.json", MODULE)):                     # two files of equal content: two claimed builds
                (Path(tmp) / name).write_text(json.dumps(data))
            saved = lambda revision, ranges, target=TARGET: self.ledger(revision, ranges, target).save(Path(tmp))  # noqa: E731
            out = Path(tmp) / "out" / "report.json"
            run = lambda *more: subprocess.run(  # noqa: E731
                [sys.executable, str(ROOT / "tools" / "build_report.py"), "--classification", str(Path(tmp) / "c.json"), *map(str, more)],
                capture_output=True, text=True)
            common = ("--reconciliation", Path(tmp) / "r.json", "--module", "m4=" + str(Path(tmp) / "m.json"), "--module",
                      "m4=" + str(Path(tmp) / "m2.json"))
            done = run(*common, "--out", out, "--revision", "r9")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual((json.loads(out.read_text())["revision"], json.loads(done.stdout)["revision"]), ("r9", "r9"))
            self.assertEqual(json.loads(done.stdout)["measures"]["modules_complete"]["clean_builds_per_module"], {"m4": 2})
            self.assertEqual(json.loads(done.stdout)["measures"]["regressions"],
                             {"status": "unknown", "numerator": None, "denominator": None,
                              "reason": "no pair of ledger revisions supplied"})
            self.assertEqual(run("--module", Path(tmp) / "m.json").returncode, 2)
            invalid = [
                ("foreign", ("--ledger-before", saved("f0", self.EXACT, foreign), "--ledger-after", saved("f1", self.LOOSE, foreign),
                             "--revision", "f1")),
                ("stale", ("--ledger-before", saved("r0", self.EXACT), "--ledger-after", saved("r1", self.LOOSE),
                           "--revision", "r2")),
                ("unnamed", ("--ledger-before", saved("u0", self.EXACT), "--ledger-after", saved("u1", self.LOOSE))),
            ]
            for name, more in invalid:
                refused = Path(tmp) / "out" / (name + ".json")
                result = run(*common, "--out", refused, *more)
                self.assertEqual(result.returncode, 2, (name, result.stderr))
                self.assertFalse(refused.exists(), name)
            result = run(*common, "--out", out, "--ledger-before", saved("r0", self.EXACT), "--ledger-after",
                         saved("r1", self.LOOSE), "--revision", "r1")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(out.read_text())["measures"]["regressions"]["revision"], ["r0", "r1"])


class ModuleIdentityTests(unittest.TestCase):
    """R2: a module is identified by its label and, when present, its identifier; a build by its file and identifier."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def supply(self, label, *summaries):
        """Write each summary to a file of its own and return the (label, path, summary) items the CLI produces."""
        items = []
        for summary in summaries:
            path = self.dir / ("%s-%d.json" % (label, len(list(self.dir.glob(label + "-*.json")))))
            path.write_text(json.dumps(summary), encoding="utf-8")
            items.append((label, path, summary))
        return items

    def complete(self, module):
        return build_report.report(arguments(module=module))["measures"]

    def link(self, kind, name, target):
        path = self.dir / name
        try:
            getattr(os, kind)(target, path)
        except (OSError, NotImplementedError, AttributeError):
            return None
        return path

    def test_two_independent_builds_of_one_module_count_once(self):
        measures = self.complete(self.supply("core", identified(M1, B1), identified(M1, B2)))
        done = measures["modules_complete"]
        self.assertEqual((done["numerator"], done["clean_builds_per_module"], done["build_independence"], done["module_identity"]),
                         (1, {"core": 2}, {"core": "distinct build identifiers"}, "module identifier"))
        self.assertEqual((measures["exact_functions"]["numerator"], measures["exact_functions"]["module_scope"]),
                         (10, {"exact": 10, "compared": 29}))
        self.assertEqual(done["notes"], [])

    def test_distinct_modules_with_identical_counts_are_two(self):
        first, second = identified(M1, B1), identified(M2, B2)          # equal counts, different modules
        done = self.complete(self.supply("one", first) + self.supply("two", second))["modules_complete"]
        self.assertEqual((done["numerator"], done["clean_builds_per_module"]), (2, {"one": 1, "two": 1}))
        for repeated in (self.supply("one", first) + self.supply("two", identified(M1, B3)),   # one module, two labels
                         self.supply("one", first, second)):                                  # one label, two modules
            with self.assertRaises(ValueError):
                self.complete(repeated)

    def test_repeated_builds_are_rejected(self):
        with self.assertRaises(ValueError):                       # a copied summary: the same build identifier twice
            self.complete(self.supply("core", identified(M1, B1), identified(M1, B1)))
        # one linked image may hold several modules: the same build under two labels is two modules, not a repeat
        shared = self.complete(self.supply("one", identified(M1, B1)) + self.supply("two", identified(M2, B1)))["modules_complete"]
        self.assertEqual((shared["numerator"], shared["clean_builds_per_module"]), (2, {"one": 1, "two": 1}))
        path = self.dir / "m.json"
        path.write_text(json.dumps(MODULE), encoding="utf-8")
        aliases = [path] + [link for link in (self.link("symlink", "sym.json", path), self.link("link", "hard.json", path))
                            if link is not None]
        for alias in aliases:
            for labels in (("core", "core"), ("one", "two")):
                with self.assertRaises(ValueError, msg=(alias, labels)):
                    self.complete([(labels[0], path, MODULE), (labels[1], alias, MODULE)])

    def test_the_result_does_not_depend_on_the_order_of_the_inputs(self):
        """R2, reopened: the registry of build identifiers kept the first label an identifier was seen
        under, so one linked image under the labels A, B, B passed as two builds of B while B, B, A
        was refused. Every rule must hold in every order, and a valid set must report the same."""
        def orders(items):
            return list(itertools.permutations(items))
        with_labels = lambda labels, *summaries: list(chain.from_iterable(self.supply(label, summary) for label, summary in zip(labels, summaries)))  # noqa: E731
        valid = self.supply("one", identified(M1, B1)) + self.supply("two", identified(M2, B1), identified(M2, B2))
        expected = self.complete(valid)["modules_complete"]
        self.assertEqual((expected["numerator"], expected["clean_builds_per_module"], expected["module_identity"]),
                         (2, {"one": 1, "two": 2}, "module identifier"))
        plain = self.supply("one", MODULE) + self.supply("two", MODULE, MODULE)        # no identifiers: by label only
        expected_plain = self.complete(plain)["modules_complete"]
        self.assertEqual((expected_plain["clean_builds_per_module"], expected_plain["build_independence"]),
                         ({"one": 1, "two": 2}, {"one": "unverified", "two": "unverified"}))
        rejected = [
            with_labels(("one", "two", "two"), identified(M1, B1), identified(M2, B1), identified(M2, B1)),   # A, B, B
            with_labels(("one", "two"), identified(M1, B1), identified(M1, B2)),                                 # one module, two labels
            with_labels(("one", "one"), identified(M1, B1), identified(M2, B2)),                                 # one label, two modules
            with_labels(("one", "one", "one"), MODULE, dict(MODULE, summary=dict(MODULE["summary"], linked={"exact": 9, "compared": 29})), MODULE),
        ]
        shared = self.supply("one", MODULE)[0]
        rejected.append([shared, ("two", shared[1], MODULE), ("two", *self.supply("two", MODULE)[0][1:])])   # one file under two labels
        for number, items in enumerate(rejected):
            for order in orders(items):
                with self.assertRaises(ValueError, msg=(number, [item[0] for item in order])):
                    self.complete(list(order))
        for items, wanted in ((valid, expected), (plain, expected_plain)):
            for order in orders(items):
                self.assertEqual(self.complete(list(order))["modules_complete"], wanted, [item[0] for item in order])

    def test_a_module_with_differences_is_compared_but_not_complete(self):
        """A unit whose builds agree but whose functions are not all identical outside their relocation
        sites, or that has members missing from its object, is compared with open differences; it is
        not complete. Completeness needs every function identical outside relocations and nothing missing."""
        complete = dict(MODULE, summary=dict(MODULE["summary"], linked={"exact": 10, "compared": 3, "missing": 0},
                                             object={"exact_outside_relocations": 3, "compared": 3, "missing": 0},
                                             data={"objects": 4, "missing": 0}))
        differing = dict(complete, summary=dict(complete["summary"], object={"exact_outside_relocations": 2, "compared": 3, "missing": 0}))
        absent = dict(complete, summary=dict(complete["summary"], object={"exact_outside_relocations": 3, "compared": 3, "missing": 1}))
        lost_data = dict(complete, summary=dict(complete["summary"], data={"objects": 4, "missing": 1}))
        for name, module in (("differing", differing), ("absent", absent), ("lost data", lost_data)):
            done = self.complete(self.supply("core", module, module))["modules_complete"]
            self.assertEqual((done["numerator"], done["clean_builds_per_module"], done["compared_with_open_differences"]), (0, {"core": 2}, {
                "core": {"functions_compared": 3, "identical_outside_relocations": module["summary"]["object"]["exact_outside_relocations"],
                         "byte_identical_in_the_link": 10}}), name)
        done = self.complete(self.supply("core", complete, complete))["modules_complete"]
        self.assertEqual((done["numerator"], done["compared_with_open_differences"]), (1, {}))
        # a summary without missing counts reads them as zero: the first fixture's module is complete
        bare = self.complete(self.supply("core", MODULE, MODULE))["modules_complete"]
        self.assertEqual((bare["numerator"], bare["compared_with_open_differences"]), (1, {}))
        # module_evidence writes data as null for a unit with no data objects: no data object is missing
        no_data = dict(complete, summary=dict(complete["summary"], data=None))
        done = self.complete(self.supply("core", no_data, no_data))["modules_complete"]
        self.assertEqual((done["numerator"], done["compared_with_open_differences"]), (1, {}))

    def test_without_identifiers_independence_is_unverified(self):
        done = self.complete(self.supply("core", MODULE, MODULE))["modules_complete"]
        self.assertEqual((done["clean_builds_per_module"], done["build_independence"], done["module_identity"]),
                         ({"core": 2}, {"core": "unverified"}, "label"))
        done = self.complete(self.supply("one", MODULE) + self.supply("two", MODULE))["modules_complete"]
        self.assertEqual((done["numerator"], done["clean_builds_per_module"], done["build_independence"]), (2, {"one": 1, "two": 1}, {"one": "unverified", "two": "unverified"}))
        self.assertEqual(len(done["notes"]), 1)
        self.assertIn("one and two", done["notes"][0])
        with self.assertRaises(ValueError):                       # the builds of one label must agree
            self.complete(self.supply("core", MODULE, dict(MODULE, summary=dict(MODULE["summary"], functions=54))))

    def test_cli_module_identity_comes_from_the_label(self):
        for name, data in (("c.json", classification()), ("r.json", reconciliation()), ("a.json", MODULE), ("b.json", MODULE),
                           ("i.json", identified(M1, B1)), ("j.json", identified(M1, B2))):
            (self.dir / name).write_text(json.dumps(data), encoding="utf-8")
        run = lambda *module: subprocess.run(  # noqa: E731
            [sys.executable, str(ROOT / "tools" / "build_report.py"), "--classification", str(self.dir / "c.json"),
             "--reconciliation", str(self.dir / "r.json"), *chain.from_iterable(("--module", str(item)) for item in module)],
            cwd=self.dir, capture_output=True, text=True)
        out = lambda result: json.loads(result.stdout)["measures"]  # noqa: E731
        plain = run("a.json", "b.json")                               # no labels: one module
        self.assertEqual((plain.returncode, out(plain)["modules_complete"]["numerator"],
                          out(plain)["modules_complete"]["clean_builds_per_module"],
                          out(plain)["modules_complete"]["module_identity"]), (0, 1, {"module": 2}, "label"))
        labelled = run("core=i.json", "core=j.json")
        self.assertEqual((labelled.returncode, out(labelled)["modules_complete"]["numerator"],
                          out(labelled)["modules_complete"]["build_independence"]),
                         (0, 1, {"core": "distinct build identifiers"}))
        two = run("one=i.json", "two=j.json")                         # the same module identifier twice
        self.assertEqual((two.returncode, "module" in two.stderr), (2, True))
        for same in (("core=a.json", "core=./a.json"), ("core=a.json", "core=" + str(self.dir / "a.json")),
                     ("one=a.json", "two=a.json"), ("core=a.json", "core=a.json")):
            result = run(*same)
            self.assertEqual(result.returncode, 2, (same, result.stderr))
        # one linked image may be supplied under several labels, once under each: three files, two of
        # one label, are refused whatever order the arguments come in
        for name in ("p.json", "q.json"):
            (self.dir / name).write_text(json.dumps(identified(M2, B1)), encoding="utf-8")
        self.assertEqual(out(run("one=i.json", "two=p.json"))["modules_complete"]["clean_builds_per_module"], {"one": 1, "two": 1})
        for order in (("one=i.json", "two=p.json", "two=q.json"), ("two=p.json", "one=i.json", "two=q.json"),
                      ("two=q.json", "two=p.json", "one=i.json")):
            refused = self.dir / ("refused-%d.json" % len(order))
            result = run(*order, "--out", refused)
            self.assertEqual(result.returncode, 2, (order, result.stderr))
            self.assertFalse(refused.exists())
