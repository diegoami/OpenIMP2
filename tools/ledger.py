"""Private range ledger: who owns every byte of one target build, per source revision.

A ledger is keyed by the target's SHA-256 and the source revision it describes. Ranges
carry a kind (code, data, stub, padding, header, resource, import, reloc, alignment,
overlay, unknown), an origin (authored source, library, runtime, linker, resource,
unknown), a status (exact, approximate, unresolved), a label and an evidence reference.
Overlapping ownership and aliases are reported rather than merged, and bytes are also
counted once per status. Comparing two ledgers of the same target lists regressions
(exact bytes that lost exact coverage) and gains. A status that is lowered deliberately
must be declared with its reason (reclassify); a comparison reports declared bytes as
reclassified, apart from regressions. Uncovered bytes stay visible as gaps.

Ledgers are evidence and stay private. Standard library only.
"""

import json
from pathlib import Path

KINDS = ("code", "data", "stub", "padding", "header", "resource", "import", "reloc", "alignment", "overlay", "unknown")
ORIGINS = ("authored", "library", "runtime", "linker", "resource", "unknown")
STATUSES = ("exact", "approximate", "unresolved")
RANK = {"unresolved": 0, "approximate": 1, "exact": 2}
SCHEMA = "openimp2-ledger-1"


class LedgerError(ValueError):
    """A range or ledger violates the ledger rules."""


def _digest(value):
    return isinstance(value, str) and len(value) == 64 and all(char in "0123456789abcdef" for char in value)


class Ledger:
    def __init__(self, target, revision, regions):
        """target: {sha256, size}; regions: [(start, end, name)] covering the image file."""
        if not isinstance(target, dict) or set(target) != {"sha256", "size"} or not _digest(target["sha256"]):
            raise LedgerError("target must be {sha256, size} with a lowercase SHA-256.")
        if not isinstance(revision, str) or not revision:
            raise LedgerError("revision must name the source revision.")
        self.target, self.revision, self.ranges = dict(target), revision, []
        self.reclassifications, self.regions = [], []
        for start, end, name in regions:
            if not 0 <= start < end <= target["size"]:
                raise LedgerError("Region %s lies outside the target." % name)
            self.regions.append((start, end, name))

    def add(self, start, end, kind, origin, status, label, evidence=None):
        """Add a range; an identical range with another label is kept as an alias."""
        if not 0 <= start < end <= self.target["size"]:
            raise LedgerError("Range %r lies outside the target." % label)
        if kind not in KINDS or origin not in ORIGINS or status not in STATUSES:
            raise LedgerError("Range %r has an unknown kind, origin or status." % label)
        if not label or not isinstance(label, str):
            raise LedgerError("A range needs a label.")
        entry = {"start": start, "end": end, "kind": kind, "origin": origin, "status": status,
                 "label": label, "evidence": evidence}
        if entry not in self.ranges:
            self.ranges.append(entry)
        return entry

    def reclassify(self, label, status, reason):
        """Lower the status of a label's ranges and declare the correction with its reason."""
        current = {entry["status"] for entry in self.ranges if entry["label"] == label}
        if len(current) != 1 or RANK[status] >= RANK[next(iter(current))]:
            raise LedgerError("A reclassification lowers one status of the label %r." % label)
        spans = sorted({(entry["start"], entry["end"]) for entry in self.ranges if entry["label"] == label})
        for entry in self.ranges:
            if entry["label"] == label:
                entry["status"] = status
        self.declare(label, next(iter(current)), status, reason, spans)

    def declare(self, label, was, status, reason, spans):
        """Declare that bytes exact under a label in the previous revision lost that status deliberately.

        Used when a ledger is rebuilt with the corrected ranges instead of loading the
        previous one: the spans are those the label held before.
        """
        if not reason or not spans or any(not 0 <= low < high <= self.target["size"] for low, high in spans):
            raise LedgerError("A declared reclassification needs a reason and byte spans inside the target.")
        self.reclassifications.append({"label": label, "from": was, "to": status,
                                       "bytes": [[low, high] for low, high in spans], "reason": reason})

    def _sorted(self, status=None):
        return sorted((r for r in self.ranges if status is None or r["status"] == status), key=lambda r: (r["start"], r["end"]))

    def gaps(self):
        """Return uncovered [(start, end, region name)] in address order."""
        return _gaps(self.ranges, self.regions)

    def summary(self):
        """Bytes by status and kind, overlaps, aliases and uncovered bytes per region."""
        by_status, by_kind = {}, {}
        for entry in self.ranges:
            size = entry["end"] - entry["start"]
            by_status[entry["status"]] = by_status.get(entry["status"], 0) + size
            by_kind[entry["kind"]] = by_kind.get(entry["kind"], 0) + size
        gaps = self.gaps()
        overlaps = []
        ordered = self._sorted()
        for index, first in enumerate(ordered):
            for second in ordered[index + 1:]:
                if second["start"] >= first["end"]:
                    break
                overlaps.append((max(first["start"], second["start"]), min(first["end"], second["end"]),
                                 first["label"], second["label"]))
        aliases = {}
        for entry in self.ranges:
            aliases.setdefault((entry["start"], entry["end"]), set()).add(entry["label"])
        return {
            "ranges": len(self.ranges), "bytes_by_status": by_status, "bytes_by_kind": by_kind,
            "covered_bytes": self.target_overlap_free_bytes(),
            "gap_bytes": sum(high - low for low, high, _ in gaps), "gaps": len(gaps),
            "overlap_bytes": sum(high - low for low, high, _, _ in overlaps), "overlaps": len(overlaps),
            "alias_groups": sum(1 for labels in aliases.values() if len(labels) > 1),
            "target_bytes": self.target["size"],
            "unique_bytes_by_status": {
                status: self._union_bytes([(r["start"], r["end"]) for r in self.ranges if r["status"] == status])
                for status in STATUSES},
            "exact_origins": sorted({r["origin"] for r in self.ranges if r["status"] == "exact"}),
            "reclassifications": len(self.reclassifications),
        }

    @staticmethod
    def _union_bytes(spans):
        return sum(high - low for low, high in _union(spans))

    def target_overlap_free_bytes(self):
        """Bytes covered by at least one range, counted once."""
        return sum(high - low for low, high in _union([(r["start"], r["end"]) for r in self.ranges]))

    def exact_cover(self, label=None):
        return _union([(r["start"], r["end"]) for r in self.ranges
                       if r["status"] == "exact" and (label is None or r["label"] == label)])

    def compare(self, other):
        """Regressions, declared reclassifications and gains against another ledger of the same target.

        Bytes count, not labels: a range that is still exact under a new label is no
        regression. Each label reports the exact bytes it lost or gained; bytes whose
        lost status this revision declares (reclassify, declare) are reclassified, not
        regressions.
        """
        if self.target != other.target:
            raise LedgerError("Ledgers describe different targets.")
        result = {"revision": [other.revision, self.revision], "regressions": [], "reclassified": [], "gains": []}
        declared = {}
        for item in self.reclassifications:
            declared.setdefault(item["label"], []).extend(tuple(span) for span in item["bytes"])
        before_all = _union([(r["start"], r["end"]) for r in other.ranges if r["status"] == "exact"])
        after_all = self.exact_cover()
        lost_all, gained_all = _subtract(before_all, after_all), _subtract(after_all, before_all)
        labels = {r["label"] for r in other.ranges} | {r["label"] for r in self.ranges}
        for label in sorted(labels):
            lost = _intersect(other.exact_cover(label), lost_all)
            gained = _intersect(self.exact_cover(label), gained_all)
            if label in declared:
                declared_bytes = _intersect(lost, declared[label])
                if declared_bytes:
                    result["reclassified"].append({"label": label, "bytes": declared_bytes})
                lost = _subtract(lost, declared_bytes)
            if lost:
                result["regressions"].append({"label": label, "bytes": lost})
            if gained:
                result["gains"].append({"label": label, "bytes": gained})
        return result

    def to_dict(self):
        return {"schema": SCHEMA, "target": self.target, "revision": self.revision,
                "regions": [list(region) for region in self.regions], "ranges": self.ranges,
                "reclassifications": self.reclassifications}

    @classmethod
    def from_dict(cls, data):
        if data.get("schema") != SCHEMA:
            raise LedgerError("Unknown ledger schema %r." % data.get("schema"))
        ledger = cls(data["target"], data["revision"], [tuple(region) for region in data["regions"]])
        for entry in data["ranges"]:
            ledger.add(**entry)
        for item in data.get("reclassifications", []):
            ledger.declare(item["label"], item["from"], item["to"], item["reason"], [tuple(span) for span in item["bytes"]])
        return ledger

    def save(self, folder):
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / ("%s_%s.json" % (self.target["sha256"][:12], self.revision))
        path.write_text(json.dumps(self.to_dict(), indent=1, sort_keys=True) + "\n", encoding="utf-8")
        return path

    @classmethod
    def load(cls, path):
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def _union(spans):
    """Return the sorted union of (start, end) spans."""
    result = []
    for start, end in sorted(spans):
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], end))
        else:
            result.append((start, end))
    return result


def _subtract(spans, remove):
    """Return the parts of spans that are not covered by remove."""
    remove = _union(remove)
    result = []
    for start, end in _union(spans):
        cursor = start
        for low, high in remove:
            if high <= cursor:
                continue
            if low >= end:
                break
            if low > cursor:
                result.append((cursor, min(low, end)))
            cursor = max(cursor, high)
            if cursor >= end:
                break
        if cursor < end:
            result.append((cursor, end))
    return result


def _intersect(spans, other):
    """Return the parts of spans that are covered by other."""
    return _subtract(spans, _subtract(spans, other))


def _gaps(ranges, regions):
    covered = _union([(r["start"], r["end"]) for r in ranges])
    gaps = []
    for start, end, name in regions:
        cursor = start
        for low, high in covered:
            if high <= start or low >= end:
                continue
            if low > cursor:
                gaps.append((cursor, min(low, end), name))
            cursor = max(cursor, min(high, end))
        if cursor < end:
            gaps.append((cursor, end, name))
    return gaps
