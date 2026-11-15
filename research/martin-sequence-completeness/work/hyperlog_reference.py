"""Extract the author's version-locked period table and record its provenance.

Run with uv run <this-file> <HyperlogProcedures08small.zip>.
Only the Periods member is retained; the archive and other package data stay out
of the research repository.
"""

from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

from screen_period_product import split_fields


WORK = Path(__file__).resolve().parent
ARCHIVE_SHA256 = "fcac6f98a1f585d7f90dd68099beb33cbbfb1a5018542f192aece82778b6d481"
TABLE_SHA256 = "7784f961ce8ada7fcbdd472ffbe29eb28078f71c173fd811081f3aa3869539ed"
RELEASE_URL = "https://github.com/oliverschnetz/HyperlogProcedures/releases/tag/V0.8small"
ASSET_URL = "https://github.com/oliverschnetz/HyperlogProcedures/releases/download/V0.8small/HyperlogProcedures08small.zip"


def records(raw):
    result = {}
    for match in re.finditer(
        r"Period\[(\d+),(\d+)\]:=\[(.*?)\]:", raw.decode(), re.S
    ):
        label = tuple(map(int, match.group(1, 2)))
        result[label] = split_fields(match.group(3))
    return result


def main(archive_path):
    archive_path = Path(archive_path)
    with archive_path.open("rb") as handle:
        digest = sha256()
        while block := handle.read(1024 * 1024):
            digest.update(block)
    if digest.hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Archive differs from the selected author release")
    with ZipFile(archive_path) as archive:
        raw = archive.read("Periods")
    if sha256(raw).hexdigest() != TABLE_SHA256:
        raise ValueError("Periods member differs from the selected source")

    new = records(raw)
    old = records((WORK / "source" / "periods-1603.04289v2.txt").read_bytes())
    if any(len(fields) != 9 for fields in new.values()):
        raise ValueError("Unexpected field layout")
    exact = {label: fields for label, fields in new.items() if fields[1] != "FAIL"}
    old_exact = {label for label, fields in old.items() if fields[1] != "FAIL"}
    added = sorted(set(exact) - old_exact)
    compact = lambda value: re.sub(r"\s+", "", value)
    changed_graph = [
        label for label in sorted(set(old) & set(new))
        if compact(old[label][0]) != compact(new[label][0])
    ]
    destination = WORK / "source" / "periods-hyperlog08.txt.gz"
    destination.write_bytes(gzip.compress(raw, mtime=0))
    report = {
        "purpose": "Version-locked reference update; Monte Carlo values are not exact identities",
        "release_url": RELEASE_URL,
        "asset_url": ASSET_URL,
        "asset_id": 350661658,
        "release_published": "2026-02-04",
        "package_version_date": "2025-04-02",
        "table_header_date": "2022",
        "archive_bytes": archive_path.stat().st_size,
        "archive_sha256": ARCHIVE_SHA256,
        "member": "Periods",
        "table_bytes": len(raw),
        "table_sha256": TABLE_SHA256,
        "stored_source": str(destination.relative_to(WORK)),
        "field": [
            "graph", "f_alphabet", "MZV_expression", "numeric_value",
            "Monte_Carlo_error", "c2", "ancestor", "automorphism_order", "Hepp_bound"
        ],
        "record_count": len(new),
        "highest_loop_order": max(label[0] for label in new),
        "analytic_record_count": len(exact),
        "analytic_by_loop": dict(sorted(Counter(label[0] for label in exact).items())),
        "Monte_Carlo_record_count": sum(fields[1] == "FAIL" for fields in new.values()),
        "prior_analytic_record_count": len(old_exact),
        "added_analytic_record_count": len(added),
        "added_analytic_by_loop": dict(sorted(Counter(label[0] for label in added).items())),
        "added_analytic_label": added,
        "changed_graph_label": changed_graph,
    }
    (WORK / "hyperlog-reference.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in {"added_analytic_label", "field"}}, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run hyperlog_reference.py <archive.zip>")
    main(sys.argv[1])
