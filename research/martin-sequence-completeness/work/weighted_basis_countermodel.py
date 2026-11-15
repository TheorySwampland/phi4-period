"""Exact weighted multiaffine period countermodel bookkeeping.

The period equality is proved analytically in weighted-basis-countermodel.md.
Run: uv run research/martin-sequence-completeness/work/weighted_basis_countermodel.py
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path


def polynomial(a: int, b: int, c: int) -> dict[tuple[int, ...], int]:
    weights = {(0, 1): a, (0, 2): b, (0, 3): c,
               (1, 2): 1, (1, 3): 1, (2, 3): 1}
    return {tuple(int(index in pair) for index in range(4)): value
            for pair, value in weights.items()}


def diagonal_direct(poly: dict[tuple[int, ...], int], r: int) -> int:
    dimension = len(next(iter(poly)))
    power = {(0,) * dimension: 1}
    for _ in range(2 * r):
        result: Counter[tuple[int, ...]] = Counter()
        for left, lc in power.items():
            for right, rc in poly.items():
                exponent = tuple(a + b for a, b in zip(left, right))
                if all(value <= r for value in exponent):
                    result[exponent] += lc * rc
        power = result
    return power.get((r,) * dimension, 0)


def two_sum(left: dict[tuple[int, ...], int], right: dict[tuple[int, ...], int]) -> dict[tuple[int, ...], int]:
    result: Counter[tuple[int, ...]] = Counter()
    for le, lc in left.items():
        for re, rc in right.items():
            if le[-1] + re[-1] == 1:
                result[le[:-1] + re[:-1]] += lc * rc
    return dict(result)


def normalized_value(a: int, b: int, c: int, r: int) -> int:
    total = 0
    for u in range(r + 1):
        for v in range(r - u + 1):
            w = r - u - v
            multinomial = factorial(r) // (factorial(u) * factorial(v) * factorial(w))
            total += multinomial ** 2 * a ** u * b ** v * c ** w
    return factorial(r) ** 2 * total


def make_record() -> dict:
    records = []
    for name, triple in (("A", (3, 3, 3)), ("B", (2, 2, 6))):
        poly = polynomial(*triple)
        assert len(poly) == 6
        assert all(sum(exponent) == 2 and set(exponent) <= {0, 1} for exponent in poly)
        assert all(isinstance(value, int) and value > 0 for value in poly.values())
        assert {tuple(index for index, value in enumerate(exponent) if value)
                for exponent in poly} == set(combinations(range(4), 2))
        checks = []
        for r in (1, 2):
            coefficient = diagonal_direct(poly, r)
            normalized = Fraction(factorial(r) ** 4 * coefficient, factorial(2 * r))
            closed = normalized_value(*triple, r)
            assert normalized.denominator == 1 and normalized == closed
            checks.append({"r": r, "diagonal_coefficient": coefficient,
                           "normalized_M": int(normalized), "closed_formula": closed})
        a, b, c = triple
        determinant = a * a + b * b + c * c - 2 * (a * b + a * c + b * c)
        assert determinant < 0
        joined = two_sum(poly, polynomial(1, 1, 1))
        assert len(joined) == 18
        assert all(sum(exponent) == 3 and set(exponent) <= {0, 1} for exponent in joined)
        joined_diagonal = diagonal_direct(joined, 1)
        assert joined_diagonal % 2 == 0
        assert joined_diagonal // 2 == 3 * checks[0]["normalized_M"]
        records.append({"name": name, "opposite_pair_product": list(triple),
                        "polynomial": [{"exponent": list(exponent), "coefficient": value}
                                       for exponent, value in poly.items()],
                        "support": "all rank-two bases on four elements (U_2,4)",
                        "standard_unweighted_matroid_basis_polynomial": False,
                        "quadratic_Hessian_determinant": determinant,
                        "real_stability_method": "Hessian signature (1,3), by principal 3x3 signatures and interlacing; see note",
                        "period": "4*Cl_2(pi/3)/(3*sqrt(3))",
                        "check": checks,
                        "two_sum_with_U24": {"variables": 6, "degree": 3,
                                             "support_size": len(joined),
                                             "period": "16*Cl_2(pi/3)^2/9",
                                             "diagonal_coefficient_at_r1": joined_diagonal,
                                             "normalized_M_at_r1": joined_diagonal // 2}})
    assert records[0]["check"][0]["normalized_M"] == 9
    assert records[1]["check"][0]["normalized_M"] == 10
    return {"purpose": "Exact nongraph countermodel in the positive integer homogeneous multiaffine half-degree class, with square-form Laurent polynomial and all-index Martin normalization integrality",
            "status": "Not an admissible phi4 graph counterexample and not a pair of unweighted matroid basis polynomials",
            "period_equality_method": "Exact one-dimensional integral, Euclidean triangle angles, and Clausen duplication; see weighted-basis-countermodel.md",
            "common_period": "4*Cl_2(pi/3)/(3*sqrt(3))",
            "integrality_method": "For every r, M_r=(r!)^2 sum_{u+v+w=r} multinomial(r;u,v,w)^2 A^u B^v C^w",
            "record": records}


def main() -> None:
    result = make_record()
    output = Path(__file__).with_name("weighted-basis-countermodel.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "common_period": result["common_period"],
                      "normalized_values": {row["name"]: [entry["normalized_M"] for entry in row["check"]]
                                            for row in result["record"]}}, indent=2))


if __name__ == "__main__":
    main()
