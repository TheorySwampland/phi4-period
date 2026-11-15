"""One bounded exact search for proportional rank-two determinantal periods.

Run: uv run research/martin-sequence-completeness/work/determinantal_period_scan.py
The default bound is 1000; no numerical logarithms or period approximations are used.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
from time import perf_counter


def factorizations(limit: int) -> list[tuple[tuple[int, int], ...]]:
    smallest = list(range(limit + 1))
    for prime in range(2, limit + 1):
        if smallest[prime] != prime:
            continue
        for multiple in range(prime * prime, limit + 1, prime):
            if smallest[multiple] == multiple:
                smallest[multiple] = prime
    result: list[tuple[tuple[int, int], ...]] = [(), ()]
    for number in range(2, limit + 1):
        current = number
        factors = []
        while current > 1:
            prime = smallest[current]
            exponent = 0
            while current % prime == 0:
                current //= prime
                exponent += 1
            factors.append((prime, exponent))
        result.append(tuple(factors))
    return result


def entropy_vector(u: int, v: int, factor: list[tuple[tuple[int, int], ...]]) -> tuple[tuple[int, int], ...]:
    counter: dict[int, int] = {}
    for number, multiplier in ((u + v, u + v), (u, -u), (v, -v)):
        for prime, exponent in factor[number]:
            counter[prime] = counter.get(prime, 0) + multiplier * exponent
    return tuple((prime, exponent) for prime, exponent in sorted(counter.items()) if exponent)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=1000)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("determinantal-period-scan.json"))
    arguments = parser.parse_args()
    assert arguments.bound >= 1
    started = perf_counter()
    factor = factorizations(2 * arguments.bound)
    seen: dict[tuple[tuple[int, int], ...], tuple[int, int, int]] = {}
    digest = hashlib.sha256()
    collisions = []
    samples = []
    tested = 0
    for v in range(1, arguments.bound + 1):
        for u in range(1, v + 1):
            if gcd(u, v) != 1:
                continue
            vector = entropy_vector(u, v, factor)
            divisor = reduce(gcd, (abs(exponent) for _, exponent in vector))
            normalized = tuple((prime, exponent // divisor) for prime, exponent in vector)
            assert any(exponent > 0 for _, exponent in normalized)
            digest.update(f"{u},{v}:{normalized}\n".encode())
            tested += 1
            if len(samples) < 6:
                samples.append({"u": u, "v": v, "vector": vector,
                                "gcd": divisor, "normalized_vector": normalized,
                                "M1": u * u + v * v + (u + v) ** 2})
            if normalized in seen:
                old_u, old_v, old_divisor = seen[normalized]
                period_ratio = Fraction(divisor * old_u * old_v * (old_u + old_v),
                                        old_divisor * u * v * (u + v))
                collisions.append({"first": [old_u, old_v], "second": [u, v],
                                   "normalized_vector": normalized,
                                   "second_period_over_first": str(period_ratio),
                                   "first_M1": old_u * old_u + old_v * old_v + (old_u + old_v) ** 2,
                                   "second_M1": u * u + v * v + (u + v) ** 2})
            else:
                seen[normalized] = (u, v, divisor)
    record = {
        "purpose": "Bounded exact proportionality search for rank-two real Gram-determinant periods; no graph-conjecture claim",
        "bound": arguments.bound,
        "domain": "1 <= u <= v <= bound, gcd(u,v)=1",
        "integer_columns": [[1, 0], [0, 1], [1, 1], ["-u", "v"]],
        "opposite_pair_product": ["(u+v)^2", "u^2", "v^2"],
        "period": "2*((u+v)*log(u+v)-u*log(u)-v*log(v))/(u*v*(u+v))",
        "prime_vector": "E_p=(u+v)*v_p(u+v)-u*v_p(u)-v*v_p(v)",
        "normalization": "Divide the integer prime-valuation vector by the positive gcd of its nonzero entries; preserve signs.",
        "coprime_ratio_count": tested,
        "distinct_normalized_vector_count": len(seen),
        "collision_count": len(collisions),
        "collision": collisions,
        "sample": samples,
        "ordered_input_and_normalized_vector_sha256": digest.hexdigest(),
        "elapsed_seconds": round(perf_counter() - started, 6),
        "numerical_log_evaluations": 0,
        "scope": "No collision excludes rationally proportional periods only for distinct reduced ratios inside this bound; it is not an all-size injectivity theorem.",
    }
    arguments.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({key: record[key] for key in ("bound", "coprime_ratio_count", "distinct_normalized_vector_count", "collision_count", "elapsed_seconds", "ordered_input_and_normalized_vector_sha256")}, indent=2))


if __name__ == "__main__":
    main()
