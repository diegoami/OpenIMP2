"""Versioned evidence records for one identified build.

A record measures exactly one thing (schema/evidence-1.json). Measures are tracked
separately: a known function name never credits compilation, an exact function match
never credits whole-file identity, and a fraction is only reported when its denominator
is known and non-zero. Unknown and untested are distinct from zero and from failed.

Standard library only. The validator implements the cross-field rules that the JSON
schema cannot express.
"""

import json
from pathlib import Path
import re

SCHEMA = "openimp2-evidence-1"
SCHEMA_FILE = Path(__file__).resolve().parents[1] / "schema" / "evidence-1.json"
MEASURES = ("function_discovery", "name_attribution", "type_evidence", "decompiler_success", "compilation",
            "exact_function_match", "matching_code_bytes", "data_coverage", "file_classification", "library_code",
            "binary_identity", "regressions")
STATUSES = ("verified", "failed", "untested", "unknown")
CONFIDENCE = ("high", "medium", "low", "none")
DIGEST = re.compile(r"^[0-9a-f]{64}$")
REQUIRED = ("schema", "build", "measure", "status", "method", "scope", "denominator", "numerator",
            "confidence", "limitations")


class EvidenceError(ValueError):
    """A record or report violates the evidence rules."""


def _integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_artifact(artifact, name="build"):
    if not isinstance(artifact, dict) or set(artifact) != {"sha256", "size"}:
        raise EvidenceError("%s must have exactly sha256 and size." % name)
    if not isinstance(artifact["sha256"], str) or not DIGEST.match(artifact["sha256"]):
        raise EvidenceError("%s.sha256 must be 64 lowercase hex digits." % name)
    if not _integer(artifact["size"]) or artifact["size"] < 0:
        raise EvidenceError("%s.size must be a non-negative integer." % name)
    return artifact


def record(build, measure, status, **fields):
    """Build a record dict; unlisted optional fields default to unknown-safe values."""
    value = {"schema": SCHEMA, "build": build, "measure": measure, "status": status,
             "method": fields.get("method", {"tool": "", "tool_version": "", "reference": ""}),
             "scope": fields.get("scope", ""), "denominator": fields.get("denominator"),
             "numerator": fields.get("numerator"), "confidence": fields.get("confidence", "none"),
             "limitations": fields.get("limitations", [])}
    for key in ("subject", "detail"):
        if key in fields:
            value[key] = fields[key]
    return value


def validate(value):
    """Return the record if it is well formed and its claims are supported; else raise."""
    if not isinstance(value, dict):
        raise EvidenceError("A record must be an object.")
    missing = [key for key in REQUIRED if key not in value]
    if missing:
        raise EvidenceError("Missing fields: %s." % ", ".join(missing))
    extra = set(value) - set(REQUIRED) - {"subject", "detail"}
    if extra:
        raise EvidenceError("Unknown fields: %s." % ", ".join(sorted(extra)))
    if value["schema"] != SCHEMA:
        raise EvidenceError("Unknown schema %r." % value["schema"])
    if value["measure"] not in MEASURES:
        raise EvidenceError("Unknown measure %r." % value["measure"])
    if value["status"] not in STATUSES:
        raise EvidenceError("Unknown status %r." % value["status"])
    if value["confidence"] not in CONFIDENCE:
        raise EvidenceError("Unknown confidence %r." % value["confidence"])
    validate_artifact(value["build"])
    if "subject" in value:
        validate_artifact(value["subject"], "subject")
    if not isinstance(value["scope"], str) or not value["scope"]:
        raise EvidenceError("scope must describe the population measured.")
    if not isinstance(value["limitations"], list) or not all(
            isinstance(item, str) and item for item in value["limitations"]):
        raise EvidenceError("limitations must be a list of non-empty strings.")
    denominator, numerator = value["denominator"], value["numerator"]
    if denominator is not None:
        if (not isinstance(denominator, dict) or set(denominator) != {"count", "unit"}
                or not _integer(denominator["count"]) or denominator["count"] < 0
                or not isinstance(denominator["unit"], str) or not denominator["unit"]):
            raise EvidenceError("denominator must be null or {count, unit}.")
    if numerator is not None and (not _integer(numerator) or numerator < 0):
        raise EvidenceError("numerator must be null or a non-negative integer.")
    if denominator is not None and numerator is not None and numerator > denominator["count"]:
        raise EvidenceError("numerator %d exceeds denominator %d." % (numerator, denominator["count"]))

    method, status = value["method"], value["status"]
    if not isinstance(method, dict) or not {"tool", "tool_version", "reference"} <= set(method):
        raise EvidenceError("method must name tool, tool_version and reference.")
    checked = status in ("verified", "failed")
    if checked:
        for key in ("tool", "tool_version", "reference"):
            if not isinstance(method.get(key), str) or not method[key]:
                raise EvidenceError("A %s claim needs method.%s." % (status, key))
        if value["confidence"] == "none":
            raise EvidenceError("A %s claim needs a confidence level." % status)
        if not value["limitations"]:
            raise EvidenceError("A %s claim must state at least one limitation." % status)
        if denominator is None or numerator is None:
            raise EvidenceError("A %s count measure needs a denominator and a numerator." % status)
        if denominator["count"] == 0:
            raise EvidenceError("A zero denominator cannot be %s; use unknown." % status)
    else:
        if numerator is not None:
            raise EvidenceError("An %s record has no numerator." % status)
        if status == "untested" and (method["tool"] or method["tool_version"] or method["reference"]):
            raise EvidenceError("An untested record has not run a method.")
        if status == "unknown" and not value.get("detail"):
            raise EvidenceError("An unknown record must explain what is missing in detail.")
    if status == "failed" and not value.get("detail"):
        raise EvidenceError("A failed record must explain the failure in detail.")
    return value


def fraction(value):
    """Return numerator/denominator, or None when no fraction can be stated."""
    validate(value)
    if value["denominator"] is None or value["numerator"] is None or value["denominator"]["count"] == 0:
        return None
    return value["numerator"] / value["denominator"]["count"]


def measures(value):
    """Return the measure of a record after validation."""
    return validate(value)["measure"]


class Report:
    """All measures for one build. Records for another build are rejected."""

    def __init__(self, build, revision=None):
        self.build = validate_artifact(dict(build))
        self.revision = revision
        self.records = {}

    def add(self, value):
        value = validate(value)
        if value["build"] != self.build:
            raise EvidenceError("Record build identity conflicts with the report build.")
        self.records[value["measure"]] = value
        return value

    def summary(self):
        """One entry per measure; measures without a record are untested, never zero."""
        result = {}
        for measure in MEASURES:
            value = self.records.get(measure)
            if value is None:
                result[measure] = {"status": "untested", "numerator": None, "denominator": None, "fraction": None}
                continue
            denominator = value["denominator"]["count"] if value["denominator"] else None
            result[measure] = {"status": value["status"], "numerator": value["numerator"],
                               "denominator": denominator, "fraction": fraction(value)}
        return result

    def public_summary(self):
        """Aggregate view for publication: no method references, no raw paths."""
        return {"schema": SCHEMA, "build": dict(self.build), "revision": self.revision,
                "measures": self.summary()}

    def to_dict(self):
        return {"schema": SCHEMA, "build": dict(self.build), "revision": self.revision,
                "records": list(self.records.values())}

    @classmethod
    def from_dict(cls, data):
        """Build a report from its dictionary form.

        Every record is validated. Two records of one measure must be identical: one is kept
        and its repeats dropped. Records of one measure that differ make the report invalid,
        whatever their order: keeping either would decide the measure by the file's order.
        """
        if not isinstance(data, dict):
            raise EvidenceError("A report must be an object.")
        if data.get("schema") != SCHEMA:
            raise EvidenceError("Unknown schema %r." % data.get("schema"))
        if "build" not in data or not isinstance(data.get("records"), list):
            raise EvidenceError("A report needs a build and a list of records.")
        if data.get("revision") is not None and not isinstance(data["revision"], str):
            raise EvidenceError("revision must be a string or null.")
        report = cls(data["build"], data.get("revision"))
        for value in data["records"]:
            value = validate(value)
            kept = report.records.get(value["measure"])
            if kept is None:
                report.add(value)
            elif kept != value:
                raise EvidenceError("Conflicting records for measure %s: a report states one result per measure."
                                    % value["measure"])
        return report

    def write(self, path):
        Path(path).write_text(json.dumps(self.to_dict(), indent=2, sort_keys=True) + "\n", encoding="utf-8")

    @classmethod
    def load(cls, path):
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
