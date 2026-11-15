"""Finite numerical screening of the version-locked Panzer--Schnetz data.

Run with uv run research/martin-sequence-completeness/work/screen_period_product.py.
The output is a candidate screen, never an equality or inequality certificate.
"""

from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"


def split_fields(text):
    depth = 0
    start = 0
    fields = []
    for index, char in enumerate(text):
        if char in "[{(":
            depth += 1
        elif char in "]})":
            depth -= 1
        elif char == "," and depth == 0:
            fields.append(text[start:index].strip())
            start = index + 1
    fields.append(text[start:].strip())
    return fields


def main():
    raw = SOURCE.read_bytes()
    records = []
    for match in re.finditer(r"Period\[(\d+),(\d+)\]:=\[(.*?)\]:", raw.decode(), re.S):
        label = tuple(map(int, match.group(1, 2)))
        fields = split_fields(match.group(3))
        if len(fields) != 7:
            raise ValueError((label, len(fields)))
        records.append((label, fields))

    known = [(label, fields) for label, fields in records if fields[3] != "FAIL"]
    groups = defaultdict(list)
    for label, fields in known:
        value = Decimal(fields[3])
        groups[format(value, ".39E")].append((label, fields, value))
    representatives = [group[0] for group in groups.values()]
    cross_loop = [
        [row[0] for row in group]
        for group in groups.values()
        if len({row[0][0] for row in group}) > 1
    ]
    product_groups = defaultdict(list)
    rational_candidates = []
    with localcontext() as context:
        context.prec = 90
        for first, second in combinations_with_replacement(representatives, 2):
            value = first[2] * second[2]
            product_groups[format(value, ".39E")].append((first[0], second[0]))
        for first, second in combinations(representatives, 2):
            ratio = first[2] / second[2]
            candidate = Fraction(ratio).limit_denominator(1_000_000)
            error = abs(ratio - Decimal(candidate.numerator) / candidate.denominator)
            if error < Decimal("1e-70"):
                rational_candidates.append((first[0], second[0], str(candidate)))

    report = {
        "purpose": "Finite numerical candidate screen; not a proof of equality or inequality",
        "source_url": "https://arxiv.org/src/1603.04289v2/anc/Periods",
        "source_sha256": sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "record_count": len(records),
        "known_numeric_count": len(known),
        "known_numeric_by_loop": dict(sorted(Counter(label[0] for label, _ in known).items())),
        "grouping_significant_digits": 40,
        "numeric_group_count": len(groups),
        "cross_loop_group": cross_loop,
        "pair_product_count": len(representatives) * (len(representatives) + 1) // 2,
        "nontrivial_pair_product_collision": [group for group in product_groups.values() if len(group) > 1],
        "ratio_pair_count": len(representatives) * (len(representatives) - 1) // 2,
        "rational_denominator_limit": 1_000_000,
        "rational_ratio_tolerance": "1e-70",
        "rational_ratio_candidate": rational_candidates,
    }
    target = WORK / "period-product-screen.json"
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
