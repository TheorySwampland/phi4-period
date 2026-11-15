"""Exact rank-three, six-element primitive matroid classification.

No numerical period evaluation is performed.
Run: uv run research/martin-sequence-completeness/work/rank3_matroid_classification.py
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial
from pathlib import Path


TRIPLES = tuple(sum(1 << vertex for vertex in triple) for triple in combinations(range(6), 3))
FULL = (1 << 6) - 1
PERMUTATIONS = tuple(permutations(range(6)))
PERMUTED = tuple(tuple(sum(1 << permutation[vertex] for vertex in range(6) if mask >> vertex & 1)
                       for mask in TRIPLES) for permutation in PERMUTATIONS)
INDEX = {mask: index for index, mask in enumerate(TRIPLES)}


def triple(label: str) -> int:
    return sum(1 << (int(character) - 1) for character in label)


def label(mask: int) -> str:
    return "".join(str(vertex + 1) for vertex in range(6) if mask >> vertex & 1)


def canonical(family: tuple[int, ...]) -> tuple[int, ...]:
    indices = [INDEX[mask] for mask in family]
    return min(tuple(sorted(action[index] for index in indices)) for action in PERMUTED)


def linear_families(start: int = 0, chosen: tuple[int, ...] = ()):
    yield chosen
    for index in range(start, len(TRIPLES)):
        candidate = TRIPLES[index]
        if all((candidate & previous).bit_count() <= 1 for previous in chosen):
            yield from linear_families(index + 1, chosen + (candidate,))


def verify_bases(bases: tuple[int, ...]) -> None:
    basis_set = set(bases)
    for first in bases:
        for second in bases:
            for vertex in range(6):
                if not (first & ~second) >> vertex & 1:
                    continue
                assert any(((first ^ (1 << vertex)) | (1 << replacement)) in basis_set
                           for replacement in range(6) if (second & ~first) >> replacement & 1)


def diagonal(bases: tuple[int, ...], r: int) -> int:
    increment = [tuple((basis >> vertex) & 1 for vertex in range(6)) for basis in bases]
    current = Counter({(0,) * 6: 1})
    for _ in range(2 * r):
        following = Counter()
        for exponent, coefficient in current.items():
            for monomial in increment:
                new = tuple(a + b for a, b in zip(exponent, monomial))
                if max(new) <= r:
                    following[new] += coefficient
        current = following
    return current[(r,) * 6]


def main() -> None:
    representatives = {
        "uniform": (),
        "one_line": ("123",),
        "two_disjoint": ("123", "456"),
        "two_intersecting": ("123", "145"),
        "three_line": ("123", "145", "246"),
        "pasch": ("123", "145", "246", "356"),
    }
    canonical_name = {canonical(tuple(triple(item) for item in family)): name
                      for name, family in representatives.items()}
    counts = Counter()
    total = 0
    maximum = 0
    for family in linear_families():
        total += 1
        maximum = max(maximum, len(family))
        counts[canonical_name[canonical(family)]] += 1
    assert total == 271 and maximum == 4
    assert counts == Counter({"uniform": 1, "one_line": 20, "two_disjoint": 10,
                              "two_intersecting": 90, "three_line": 120, "pasch": 30})
    records = []
    for name, forbidden_label in representatives.items():
        forbidden = tuple(triple(item) for item in forbidden_label)
        bases = tuple(basis for basis in TRIPLES if basis not in forbidden)
        verify_bases(bases)
        slacks = []
        for subset in range(1, FULL):
            rank = max((basis & subset).bit_count() for basis in bases)
            slacks.append(2 * rank - subset.bit_count())
        assert min(slacks) > 0
        coefficient = {str(r): diagonal(bases, r) for r in (1, 2)}
        martin = {str(r): Fraction(factorial(r) ** 6 * coefficient[str(r)], factorial(2 * r))
                  for r in (1, 2)}
        assert all(value.denominator == 1 for value in martin.values())
        dual_name = canonical_name[canonical(tuple(FULL ^ item for item in forbidden))]
        assert dual_name == name
        records.append({"class": name, "forbidden_triple": list(forbidden_label),
                        "basis": [label(basis) for basis in bases], "basis_count": len(bases),
                        "labeled_count": counts[name], "basis_exchange_verified": True,
                        "minimum_strict_rank_slack": min(slacks),
                        "dual_class": dual_name,
                        "diagonal_coefficient": coefficient,
                        "normalized_Martin": {r: int(value) for r, value in martin.items()}})
    record = {
        "purpose": "Exact finite classification and invariant data for convergent coefficient-one rank-three matroid basis periods on six elements; no numerical integral comparisons",
        "classification_criterion": "No loops or parallel pairs and no rank-two flat of size at least four; equivalently bases are all triples except a family whose distinct triples intersect in at most one element.",
        "labeled_linear_triple_family_count": total,
        "isomorphism_class_count": len(records),
        "maximum_forbidden_triple_count": maximum,
        "class": records,
        "exact_period_order": ["uniform", "one_line", "two_disjoint", "two_intersecting", "three_line", "pasch"],
        "period_order_method": "Strict monomial inclusion plus the two-variable integrated inequality in rank3-period-order.md",
        "numerical_period_evaluations": 0,
    }
    output = Path(__file__).with_name("rank3-matroid-classification.json")
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"output": str(output), "labeled_count": total,
                      "class": [{"name": item["class"], "labeled_count": item["labeled_count"],
                                 "M": item["normalized_Martin"]} for item in records]}, indent=2))


if __name__ == "__main__":
    main()
