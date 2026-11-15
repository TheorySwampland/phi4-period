"""Exact divisibility-stratum filter induced by Gamma saddle nonoscillation.

Run: uv run research/martin-sequence-completeness/work/scalar_periodic_filter.py
No graph search, Gamma numerical evaluation, or transcendence assumption is used.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

from scalar_gamma_charge import gauss_matrix, nullspace, prime_valuation


def stratum_matrix(q: int, divisor: int) -> dict:
    indices = [j for j in range(1, q) if gcd(q, j) == divisor]
    values = [Fraction(2 * q - j, j) for j in indices]
    valuations = [prime_valuation(value) for value in values]
    primes = sorted(set().union(*(value.keys() for value in valuations)))
    matrix = [[value.get(prime, 0) for value in valuations] for prime in primes]
    rank, kernel = nullspace(matrix, len(indices))
    return {
        "gcd_divisor": divisor,
        "column_j": indices,
        "rational_factor": [str(value) for value in values],
        "row_prime": primes,
        "matrix": matrix,
        "rank": rank,
        "nullity": len(kernel),
        "primitive_basis_of_rational_kernel": kernel,
    }


def filter_record(q: int) -> dict:
    strata = [stratum_matrix(q, divisor) for divisor in range(1, q) if q % divisor == 0]
    gauss = gauss_matrix(q)
    rows = [[Fraction(value) for value in row] for row in gauss["matrix"]]
    columns = len(gauss["column"])
    added_rows = []
    for item in strata:
        for local in item["matrix"]:
            row = [0] * columns
            for j, coefficient in zip(item["column_j"], local):
                row[j - 1] = coefficient
            added_rows.append(row)
    rows.extend(added_rows)
    result = {}
    for mode, matrix in (
        ("equal_size", rows),
        ("unrestricted_size", [row for i, row in enumerate(rows) if i != gauss["row"].index("charge")]),
    ):
        rank, kernel = nullspace(matrix, columns)
        projection_rank, _ = nullspace([vector[:q - 1] for vector in kernel], q - 1)
        result[mode] = {
            "joint_matrix_rank": rank,
            "joint_kernel_dimension_including_relation_redundancy": len(kernel),
            "Gamma_counter_projection_rank": projection_rank,
            "joint_primitive_basis_of_rational_kernel": kernel,
        }
    return {
        "q": q,
        "stratum": strata,
        "periodic_condition_only_counter_dimension": sum(item["nullity"] for item in strata),
        "additional_row_in_Gauss_matrix_coordinate": added_rows,
        "physical_unit_and_periodic_filter": result,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-q", type=int, default=2)
    parser.add_argument("--max-q", type=int, default=16)
    parser.add_argument("--stop-on-witness", action="store_true")
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("scalar-periodic-filter.json"))
    arguments = parser.parse_args()
    records = []
    for q in range(arguments.min_q, arguments.max_q + 1):
        record = filter_record(q)
        records.append(record)
        projected = record["physical_unit_and_periodic_filter"]["unrestricted_size"]["Gamma_counter_projection_rank"]
        print(f"q={q} periodic={record['periodic_condition_only_counter_dimension']} physical_unit={projected}", flush=True)
        if arguments.stop_on_witness and projected:
            break
    output = arguments.output
    result = {
        "purpose": "Exact scalar Gamma necessary filter, conditional on Gamma-period transfer and saddle nonoscillation; no graph certificate",
        "condition": "For every proper divisor d of q: product_{1<=j<q, gcd(q,j)=d} ((2q-j)/j)^e_j = 1, and the stratum sum of e_j is even.",
        "parity_handling": "Prime-valuation conditions already kill the combined rational kernel in this range; no parity relaxation can restore a counter. Periodic-only kernel dimensions omit parity, which does not change rational rank.",
        "scope": "Recurrence-plus-Gauss generated physical-unit module only; no completeness assertion about rational Gamma identities. At q16 the periodic filter alone has zero kernel.",
        "record": records,
        "nonzero_periodic_only_example": {
            "q": 5,
            "lower_counter": [5, -5, 0, -10],
            "charge": -5,
            "vertex_change": -1,
            "factor_identity": "9^5 * 4^(-5) * (3/2)^(-10) = 1",
            "sum_lower_counter": -10,
            "physical_unit_claim": False,
        },
    }
    prime = [number for number in range(2, 1403)
             if all(number % divisor for divisor in range(2, isqrt(number) + 1))]
    assert 701 in prime
    count_q = sum(number <= 701 for number in prime)
    assert 350 > count_q + len(prime) - 1
    result["larger_denominator_existence_by_dimension_only"] = {
        "q": 701, "q_is_prime": True, "paired_variable_count": 350,
        "pi_q": count_q, "pi_2q": len(prime),
        "physical_prime_row_bound": count_q,
        "charge_row_bound": 0, "charge_reason": "The physical q-adic row is twice sum(u), so a separate charge row is redundant.",
        "periodic_prime_row_bound": len(prime) - 1,
        "periodic_prime_reason": "Prime q divides no periodic rational factor.",
        "total_row_upper_bound": count_q + len(prime) - 1,
        "guaranteed_kernel_dimension_at_least": 350 - count_q - len(prime) + 1,
        "scope": "Existence of nonzero formal paired physical-unit counters satisfying all periodic constraints; no matrix computation at q701, no explicit witness and no graph realization.",
    }
    if arguments.compact:
        result["record"] = [
            {"q": record["q"],
             "periodic_condition_only_counter_dimension": record["periodic_condition_only_counter_dimension"],
             "equal_size_projection_rank": record["physical_unit_and_periodic_filter"]["equal_size"]["Gamma_counter_projection_rank"],
             "unrestricted_size_projection_rank": record["physical_unit_and_periodic_filter"]["unrestricted_size"]["Gamma_counter_projection_rank"]}
            for record in records]
        result["first_witness"] = next((record for record in records
                                        if record["physical_unit_and_periodic_filter"]["unrestricted_size"]["Gamma_counter_projection_rank"]), None)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "summary": [
        {"q": record["q"], "periodic_only_dimension": record["periodic_condition_only_counter_dimension"],
         "physical_unit_equal_size_dimension": record["physical_unit_and_periodic_filter"]["equal_size"]["Gamma_counter_projection_rank"],
         "physical_unit_unrestricted_size_dimension": record["physical_unit_and_periodic_filter"]["unrestricted_size"]["Gamma_counter_projection_rank"]}
        for record in records]}, indent=2))


if __name__ == "__main__":
    main()
