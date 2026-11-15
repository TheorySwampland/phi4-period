"""Exact prime-isolation certificate for the paired Gamma Lucas obstruction.

This does not construct a Gamma counter or search any graph.
Run with uv run research/martin-sequence-completeness/work/lucas_gamma_obstruction.py.
"""

from __future__ import annotations

import hashlib
import json
from math import isqrt
from pathlib import Path


def is_prime(number: int) -> bool:
    return number >= 2 and all(number % divisor for divisor in range(2, isqrt(number) + 1))


def prime_isolation(q: int, ell: int) -> dict:
    assert is_prime(q) and is_prime(ell)
    assert q < ell and 2 * ell < 3 * q
    difference = ell - q
    witness = []
    for target in range(1, (q + 1) // 2):
        residue = (-1 - difference * pow(target, -1, q)) % q
        assert residue not in (0, q - 1)
        nonzero = []
        for index in range(1, (q + 1) // 2):
            permuted = residue * index % q
            first = index + permuted
            second = 2 * q - first
            valuation = int(first % ell == 0) + int(second % ell == 0)
            if valuation:
                nonzero.append((index, valuation))
        assert nonzero == [(target, 1)]
        witness.append([target, residue, pow(residue, -1, q)])
    serialized = json.dumps(witness, separators=(",", ":")).encode()
    return {
        "q": q,
        "isolating_prime": ell,
        "q_and_isolating_prime_verified_prime_by_trial_division": True,
        "target_count": len(witness),
        "residue_count": len({row[1] for row in witness}),
        "formula": "c_j=-1-(ell-q)/j mod q; primes p are taken in residue class c_j^(-1) mod q",
        "row_factor": "(i+[c_j*i]_q)*(2*q-i-[c_j*i]_q)/q^2",
        "verified_ell_valuation_in_each_row": "Exactly one nonzero coefficient, +1 at its target j",
        "witness_column": ["target_j", "c_j", "prime_residue_p_mod_q"],
        "first_witness": witness[:5],
        "last_witness": witness[-5:],
        "sha256_of_all_witness_rows_compact_json": hashlib.sha256(serialized).hexdigest(),
    }


def main() -> None:
    result = {
        "purpose": "Exact residue-isolation certificate for a theorem; no graph search or q701 Gamma vector construction",
        "scope": "Same-size primitive uniform phi4 endpoints, paired odd-prime-denominator scalar Gamma potential, physical multiplier one; graph exclusion uses proposed Gamma transfer and saddle theorem plus elementary graph Lucas congruences and Dirichlet's theorem",
        "record": prime_isolation(701, 709),
    }
    output = Path(__file__).with_name("lucas-gamma-obstruction.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), **result["record"]}, indent=2))


if __name__ == "__main__":
    main()
