"""Targeted exact check of the denominator-compatible Gamma prime block.

This checks the new local congruence, not the analytic transfer or saddle theorem.
Run: uv run research/martin-sequence-completeness/work/scalar_gamma_lucas.py
"""

from __future__ import annotations

import json
from math import isqrt
from pathlib import Path


def is_prime(number: int) -> bool:
    return number >= 2 and all(number % divisor for divisor in range(2, isqrt(number) + 1))


def residue_primes(q: int, h: int) -> list[int]:
    result = []
    candidate = 2 * q * q * h + 1
    while len(result) < 2:
        if candidate % q == 1 and is_prime(candidate):
            result.append(candidate)
        candidate += 1
    return result


def integer_unit(number: int, prime: int) -> tuple[int, int]:
    valuation = 0
    while number % prime == 0:
        number //= prime
        valuation += 1
    return valuation, number % prime


def pochhammer_unit(j: int, q: int, length: int, prime: int) -> tuple[int, int]:
    valuation = 0
    unit = 1
    inverse_q = pow(q, -1, prime)
    for index in range(length):
        power, residue = integer_unit(j + q * index, prime)
        valuation += power
        unit = unit * residue * inverse_q % prime
    return valuation, unit


def factorial_unit(length: int, prime: int) -> tuple[int, int]:
    valuation = 0
    unit = 1
    for number in range(1, length + 1):
        power, residue = integer_unit(number, prime)
        valuation += power
        unit = unit * residue % prime
    return valuation, unit


def check_counter(name: str, q: int, lower: list[int]) -> list[dict]:
    assert len(lower) == q - 1
    counter = {j: exponent for j, exponent in enumerate(lower, 1) if exponent}
    counter.update({2 * q - j: -exponent for j, exponent in enumerate(lower, 1) if exponent})
    moment = sum(j * exponent for j, exponent in counter.items())
    assert moment % q == 0
    size_charge = -moment // q
    result = []
    for h in (1, 2):
        for prime in residue_primes(q, h):
            total_valuation = 0
            left = 1
            right = 1
            for j, exponent in counter.items():
                power, unit = pochhammer_unit(j, q, j * h * prime, prime)
                b_index = j % q
                short_power, short_unit = pochhammer_unit(b_index, q, j * h, prime)
                assert power == j * h and short_power == 0
                assert unit == pow(-1, j * h, prime) * short_unit % prime
                total_valuation += exponent * power
                left = left * pow(unit, exponent, prime) % prime
                right = right * pow(short_unit, exponent, prime) % prime
            power, unit = factorial_unit(q * h * prime + 1, prime)
            short_power, short_unit = factorial_unit(q * h, prime)
            assert power == q * h and short_power == 0
            assert unit == pow(-1, q * h, prime) * short_unit % prime
            total_valuation += size_charge * power
            left = left * pow(unit, size_charge, prime) % prime
            right = right * pow(short_unit, size_charge, prime) % prime
            assert total_valuation == 0 and left == right
            result.append({"counter": name, "q": q, "h": h, "p": prime,
                           "S": size_charge, "total_p_valuation": total_valuation,
                           "left_unit": left, "right_unit": right, "equal": True})
    return result


def main() -> None:
    cases = [
        ("unpaired_q3", 3, [1, -2]),
        ("paired_q5", 5, [1, -1, -1, 1]),
        ("unpaired_q5_different_size", 5, [5, -5, 0, -10]),
        ("midpoint_q6_different_size", 6, [0, 0, 2, 0, 0]),
        ("unpaired_q7", 7, [1, 0, -1, 0, -1, 0]),
    ]
    checks = [record for case in cases for record in check_counter(*case)]
    result = {"purpose": "Targeted exact checks of equations (8)-(10) in scalar-gamma-rigidity.md; not a graph search or an independent theorem review",
              "counter_count": len(cases), "congruence_count": len(checks),
              "all_equal": all(record["equal"] for record in checks), "check": checks}
    output = Path(__file__).with_name("scalar-gamma-lucas.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "counter_count": len(cases),
                      "congruence_count": len(checks), "all_equal": result["all_equal"]}))


if __name__ == "__main__":
    main()
