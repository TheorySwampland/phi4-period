"""Exact scalar Gamma-potential calculation; no graph certificate is asserted.

Run with uv run research/martin-sequence-completeness/work/scalar_gamma_charge.py.
Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import factorial, gcd, lcm
from pathlib import Path


def prime_valuation(value: int | Fraction) -> dict[int, int]:
    value = Fraction(value)
    result: Counter[int] = Counter()
    for number, sign in ((value.numerator, 1), (value.denominator, -1)):
        prime = 2
        while prime * prime <= number:
            while number % prime == 0:
                result[prime] += sign
                number //= prime
            prime += 1
        if number > 1:
            result[number] += sign
    return {prime: exponent for prime, exponent in sorted(result.items()) if exponent}


def nullspace(matrix: list[list[int]], columns: int) -> tuple[int, list[list[int]]]:
    """RREF over Q, followed by primitive integral rescaling of each basis vector."""
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivots: list[int] = []
    active = 0
    for column in range(columns):
        source = next((i for i in range(active, len(rows)) if rows[i][column]), None)
        if source is None:
            continue
        rows[active], rows[source] = rows[source], rows[active]
        scale = rows[active][column]
        rows[active] = [value / scale for value in rows[active]]
        for index, row in enumerate(rows):
            if index != active and row[column]:
                scale = row[column]
                rows[index] = [x - scale * y for x, y in zip(row, rows[active])]
        pivots.append(column)
        active += 1
        if active == len(rows):
            break
    basis = []
    for free in sorted(set(range(columns)) - set(pivots)):
        vector = [Fraction(0)] * columns
        vector[free] = Fraction(1)
        for row, pivot in zip(rows, pivots):
            vector[pivot] = -row[free]
        denominator = lcm(*(value.denominator for value in vector))
        integer = [int(value * denominator) for value in vector]
        divisor = reduce(gcd, integer)
        integer = [value // divisor for value in integer]
        first_nonzero = next((value for value in integer if value), 1)
        if first_nonzero < 0:
            integer = [-value for value in integer]
        basis.append(integer)
    return len(pivots), basis


def paired_matrix(q: int) -> dict:
    count = (q - 1) // 2
    factors = [Fraction(q * q, (4 if q % 2 == 0 else 1) * j * (q - j))
               for j in range(1, count + 1)]
    valuations = [prime_valuation(factor) for factor in factors]
    primes = sorted(set().union(*(valuation.keys() for valuation in valuations)))
    labels = [str(prime) for prime in primes]
    matrix = [[valuation.get(prime, 0) for valuation in valuations] for prime in primes]
    if q % 2:
        labels.insert(0, "charge")
        matrix.insert(0, [1] * count)
    rank, basis = nullspace(matrix, count)
    for vector in basis:
        assert all(sum(a * b for a, b in zip(row, vector)) == 0 for row in matrix)
        assert reduce(lambda a, pair: a * pair[0] ** pair[1], zip(factors, vector), Fraction(1)) == 1
    return {
        "q": q,
        "column_j": list(range(1, count + 1)),
        "rational_factor": [str(factor) for factor in factors],
        "row_prime_or_charge": labels,
        "matrix": matrix,
        "rank": rank,
        "nullity": count - rank,
        "primitive_integer_basis_of_rational_kernel": basis,
        "scope": "paired recurrence family only; no assertion about every rational Gamma relation",
    }


def gauss_relation(q: int) -> list[dict]:
    """Known distribution relations among g_j=log Gamma(j/q)/Gamma(1-j/q)."""
    count = (q - 1) // 2
    result = []
    for m in range(2, q + 1):
        if q % m:
            continue
        for a in range(1, q // m):
            coefficient = [0] * count
            terms = [(a + k * (q // m), 1) for k in range(m)] + [(m * a, -1)]
            for j, sign in terms:
                if 2 * j < q:
                    coefficient[j - 1] += sign
                elif 2 * j > q:
                    coefficient[q - j - 1] -= sign
            if any(coefficient):
                result.append({"m": m, "a": a, "gamma_coefficient": coefficient,
                               "log_m_coefficient": Fraction(q - 2 * m * a, q)})
    return result


def gauss_matrix(q: int) -> dict:
    """Kernel using recurrence plus proved Gauss distribution identities only."""
    count = (q - 1) // 2
    relation = gauss_relation(q)
    prime = sorted(set().union(*(prime_valuation(i) for i in range(2, q + 1))))
    matrix = []
    labels = []
    for j in range(1, count + 1):
        labels.append(f"G{j}")
        matrix.append([int(k == j) - int(k == q - j) for k in range(1, q)]
                      + [-item["gamma_coefficient"][j - 1] for item in relation])
    for p in prime:
        labels.append(f"log_prime_{p}")
        matrix.append([prime_valuation(Fraction(q, q - j)).get(p, 0) for j in range(1, q)]
                      + [item["log_m_coefficient"] * prime_valuation(item["m"]).get(p, 0)
                         for item in relation])
    labels.append("charge")
    matrix.append([q - j for j in range(1, q)] + [0] * len(relation))
    rank, basis = nullspace(matrix, q - 1 + len(relation))
    projection = [vector[:q - 1] for vector in basis if any(vector[:q - 1])]
    projection_rank, _ = nullspace(projection, q - 1)
    return {
        "q": q,
        "scope": "relation module generated by recurrence and Gauss multiplication; not a completeness assertion about rational Gamma identities",
        "relation": [{**item, "log_m_coefficient": str(item["log_m_coefficient"])} for item in relation],
        "column": [f"e{j}" for j in range(1, q)] + [f"relation_{i}" for i in range(len(relation))],
        "row": labels,
        "matrix": [[str(entry) for entry in row] for row in matrix],
        "rank": rank,
        "joint_nullity": len(basis),
        "gamma_counter_projection_rank": projection_rank,
        "joint_primitive_basis_of_rational_kernel": basis,
    }


def complete_counter(q: int, lower: list[int], vertex_change: int = 0) -> dict[int, int]:
    assert len(lower) == q - 1
    counter = {j: exponent for j, exponent in enumerate(lower, 1) if exponent}
    counter.update({2 * q - j: -exponent for j, exponent in enumerate(lower, 1) if exponent})
    assert sum(j * exponent for j, exponent in counter.items()) == -2 * q * vertex_change
    return dict(sorted(counter.items()))


def parity_filter(q: int, counter: dict[int, int]) -> dict:
    """Necessary positive-endpoint condition after Gamma-period transfer."""
    return {str(divisor): sum(exponent for j, exponent in counter.items()
                             if j < q and j % divisor) % 2
            for divisor in range(1, q + 1) if q % divisor == 0}


def q10_index_ratio(counter: dict[int, int], r: int) -> dict:
    """Exact R_r in the basis A=Gamma(1/5)/Gamma(4/5), B=Gamma(2/5)/Gamma(3/5)."""
    rational = Fraction(1)
    gamma: Counter[int] = Counter()
    for j, exponent in counter.items():
        argument = Fraction(r * j, 10)
        if argument.denominator == 1:
            rational *= Fraction(factorial(int(argument) - 1)) ** exponent
        else:
            shift = int(argument)
            fraction = argument - shift
            gamma[int(10 * fraction)] += exponent
            rational *= rising(fraction, shift) ** exponent
    assert all(gamma[j] == -gamma[10 - j] for j in range(1, 10))
    v1, v2, v3, v4 = [gamma[j] for j in range(1, 5)]
    power2 = Fraction(3 * v1 - v3, 5)
    assert power2.denominator == 1
    rational *= Fraction(2) ** int(power2)
    power_a = v1 + v2 + v3
    power_b = v1 - v3 + v4
    pole_factor = Fraction(1)
    for j, exponent in counter.items():
        if r * j % 10 == 0:
            pole_factor *= Fraction(j) ** -exponent
    sign_power = sum(exponent for j, exponent in counter.items() if j < 10 and r * j % 10)
    assert sign_power % 2 == 0
    return {"r": r, "rational_factor": str(pole_factor / rational),
            "A_exponent": -power_a, "B_exponent": -power_b,
            "Gamma_pole_slope_factor": str(pole_factor),
            "finite": True, "positive": True,
            "rationality_certified_by_recurrence_and_duplication": power_a == power_b == 0}


def q10_record() -> dict:
    result = {}
    for name, lower, coefficient in (
        ("C", [1, -2, 0, 0, 0, 2, -2, 4, -3], [4, -2]),
        ("D", [0, 1, 0, -4, 0, 2, 4, -1, -2], [2, 4]),
    ):
        counter = complete_counter(10, lower)
        relation = gauss_relation(10)[:2]
        gamma_coefficient = [lower[j - 1] - lower[9 - j] for j in range(1, 5)]
        assert gamma_coefficient == [sum(c * rel["gamma_coefficient"][j] for c, rel in zip(coefficient, relation)) for j in range(4)]
        constant_power = sum(c * rel["log_m_coefficient"] for c, rel in zip(coefficient, relation))
        assert constant_power == 2
        recurrence = reduce(lambda a, pair: a * Fraction(10, 10 - pair[0]) ** pair[1], enumerate(lower, 1), Fraction(1))
        assert recurrence == Fraction(1, 4)
        at_zero = reduce(lambda a, pair: a * Fraction(pair[0]) ** (-pair[1]), counter.items(), Fraction(1))
        at_40 = reduce(lambda a, pair: a * Fraction(factorial(pair[0] - 1)) ** pair[1], counter.items(), Fraction(1))
        factorial_valuation = factorial_multiplier_valuation(10, counter, 10)
        assert at_40 != 1
        assert not any(parity_filter(10, counter).values())
        result[name] = {
            "lower_counter_e1_to_e9": lower,
            "counter_e_j": counter,
            "q10_duplication_relation_coefficient": coefficient,
            "Gamma_residual_factor": "4",
            "recurrence_rational_factor": str(recurrence),
            "physical_D4_factor": "1",
            "D40_factor": str(at_40),
            "F_at_zero_limit": str(at_zero),
            "formal_Martin_multiplier_at_r10_prime_valuation": factorial_valuation,
            "negative_dimension_r10_ratio": str(at_zero / at_40),
            "endpoint_parity_filter": parity_filter(10, counter),
            "small_index_ratio": [q10_index_ratio(counter, r) for r in range(1, 11)],
            "uniform_endpoint_obstruction": "Every nonzero combination of C and D is excluded by rationality at r=2,4, Gamma reflection, and the Grinspan-Vasilev theorem, conditional on Gamma-period transfer and Mellin-pole interpolation. See scalar-gamma-charge.md.",
            "graph_realization": None,
        }
        assert prime_valuation(at_zero / at_40) == factorial_valuation
    return result


def positive_dimension_rational(q: int, counter: dict[int, int], k: int) -> Fraction:
    rational = Fraction(1)
    gamma: Counter[Fraction] = Counter()
    for j, exponent in counter.items():
        argument = Fraction(k * j, q)
        if argument.denominator == 1:
            rational *= Fraction(factorial(int(argument) - 1)) ** exponent
        else:
            shift = int(argument)
            fraction = argument - shift
            gamma[fraction] += exponent
            rational *= rising(fraction, shift) ** exponent
    assert not {fraction: exponent for fraction, exponent in gamma.items() if exponent}
    return rational


def q10_cross_size_record() -> dict:
    lower = [1, 1, 0, -2, -2, -2, 0, 1, 1]
    counter = complete_counter(10, lower, vertex_change=-1)
    at_zero = reduce(lambda a, pair: a * Fraction(pair[0]) ** (-pair[1]), counter.items(), Fraction(1))
    indices = []
    for r in range(1, 11):
        ratio = negative_dimension_factor(10, counter, r) / at_zero
        indices.append({"r": r, "positive_D4r_multiplier": str(positive_dimension_rational(10, counter, r)),
                        "normalized_negative_dimension_ratio": str(ratio),
                        "ratio_prime_valuation": prime_valuation(ratio)})
    assert indices[0]["positive_D4r_multiplier"] == "1"
    assert indices[0]["normalized_negative_dimension_ratio"] == "1"
    assert not any(parity_filter(10, counter).values())
    assert prime_valuation(Fraction(indices[-1]["normalized_negative_dimension_ratio"])) == factorial_multiplier_valuation(10, counter, 10)
    return {"purpose": "New unequal-size algebraic potential supplied by root; no graph certificate",
            "q": 10, "vertex_change": -1,
            "lower_counter_e1_to_e9": lower, "counter_e_j": counter,
            "charge_C": -10, "sum_j_e_j": 20,
            "F_at_zero_limit": str(at_zero),
            "endpoint_parity_filter": parity_filter(10, counter),
            "index": indices,
            "transfer_scope": "Interpreting negative-dimension ratios as Martin ratios requires the unequal-size Gamma-period transfer theorem and Mellin-pole interpolation.",
            "uniform_endpoint_obstruction": "Excluded at every graph size by gamma-asymptotic-obstruction.md because F(0)=627/1568 is not one, conditional on the proposed Gamma-period transfer and saddle theorem.",
            "graph_realization": None}


def gamma_counter(q: int, paired: list[int]) -> dict[int, int]:
    lower = Counter()
    for j, exponent in enumerate(paired, 1):
        lower[j] += exponent
        lower[q - j] += exponent
    if q % 2 == 0:
        lower[q // 2] = -2 * sum(paired)
    else:
        assert sum(paired) == 0
    counter = dict(lower)
    counter.update({2 * q - j: -exponent for j, exponent in lower.items()})
    counter = {j: exponent for j, exponent in sorted(counter.items()) if exponent}
    assert all(counter.get(j, 0) == -counter.get(2 * q - j, 0) for j in range(1, 2 * q))
    assert sum(j * exponent for j, exponent in counter.items()) == 0
    return counter


def rising(value: Fraction, length: int) -> Fraction:
    if length >= 0:
        return reduce(lambda x, y: x * y, (value + i for i in range(length)), Fraction(1))
    return 1 / reduce(lambda x, y: x * y, (value - i for i in range(1, 1 - length)), Fraction(1))


def integer_dimension_factor(q: int, paired: list[int], k: int) -> Fraction:
    """Gamma counter at t=k/q; the Euclidean dimension is 4k."""
    assert k > 0
    result = Fraction(1)
    for j, exponent in enumerate(paired, 1):
        x = Fraction(k * j, q)
        factor = 1 / (rising(x, k) * rising(k - x, k))
        if q % 2 == 0:
            factor *= rising(Fraction(k, 2), k) ** 2
        result *= factor ** exponent
    return result


def negative_dimension_factor(q: int, counter: dict[int, int], r: int) -> Fraction:
    """Leading Laurent value along t=-r/q+epsilon, with pole slopes retained."""
    result = Fraction(1)
    residual_gamma: Counter[Fraction] = Counter()
    pole_order = 0
    for j, exponent in counter.items():
        argument = Fraction(-r * j, q)
        if argument.denominator == 1:
            order = -int(argument)
            factor = Fraction((-1) ** order, factorial(order) * j)
            pole_order -= exponent
        else:
            shift = -(argument.numerator // argument.denominator)
            fraction = argument + shift
            residual_gamma[fraction] += exponent
            factor = 1 / rising(argument, shift)
        result *= factor ** exponent
    assert pole_order == 0
    assert not {fraction: exponent for fraction, exponent in residual_gamma.items() if exponent}
    return result


def factorial_multiplier_valuation(q: int, counter: dict[int, int], r: int) -> dict[int, int]:
    """Formal Martin counterpart: product (j*r/q)!**(-e_j)."""
    result: Counter[int] = Counter()
    for j, exponent in counter.items():
        assert j * r % q == 0
        for number in range(2, j * r // q + 1):
            for prime, valuation in prime_valuation(number).items():
                result[prime] -= exponent * valuation
    return {prime: exponent for prime, exponent in sorted(result.items()) if exponent}


def make_record(max_q: int) -> dict:
    scan = [paired_matrix(q) for q in range(2, max_q + 1)]
    gauss_scan = [gauss_matrix(q) for q in range(2, max_q + 1)]
    paired = [-1, 1, 0, 2, 0, 1, -1]
    counter = gamma_counter(16, paired)
    dimension_factor = {str(k): str(integer_dimension_factor(16, paired, k)) for k in (1, 2, 3, 4, 16)}
    at_zero = reduce(lambda a, pair: a * Fraction(pair[0]) ** (-pair[1]), counter.items(), Fraction(1))
    factorial = factorial_multiplier_valuation(16, counter, 16)
    negative_ratio = {str(r): negative_dimension_factor(16, counter, r) / at_zero
                      for r in (1, 2, 3, 4, 16)}
    assert prime_valuation(negative_ratio["16"]) == factorial
    assert dimension_factor["1"] == "1"
    assert dimension_factor["2"] != "1"
    assert factorial[31] == -1
    return {
        "purpose": "Scalar Gamma algebra and formal move lattice; no graph certificate or counterexample is claimed",
        "normalization": {"dimension": "D=4*q*t", "endpoint_edge_exponent": "q*t", "gamma_counter": "F(t)=product Gamma(j*t)^e_j", "formal_Martin_multiplier": "product (j*r/q)!^(-e_j) when each argument is integral"},
        "scan": scan,
        "first_nonzero_kernel_in_scan": next((row["q"] for row in scan if row["nullity"]), None),
        "gauss_scan": gauss_scan,
        "first_nonzero_Gamma_projection_in_gauss_scan": next((row["q"] for row in gauss_scan if row["gamma_counter_projection_rank"]), None),
        "candidate_q10": q10_record(),
        "cross_size_candidate_q10": q10_cross_size_record(),
        "candidate_q16": {
            "paired_exponent_u_j_for_j1_to_7": paired,
            "midpoint_e8": -4,
            "counter_e_j": counter,
            "antisymmetric": True,
            "size_charge_sum_j_e_j": sum(j * exponent for j, exponent in counter.items()),
            "dimension_factor_at_D4k": dimension_factor,
            "F_at_zero_limit": str(at_zero),
            "formal_Martin_multiplier_at_r16_prime_valuation": factorial,
            "formal_Martin_multiplier_at_r16_31_adic_valuation": factorial[31],
            "normalized_negative_dimension_value_F_minus_r_over_q_over_F_zero": {
                r: {"rational": str(value), "prime_valuation": prime_valuation(value)}
                for r, value in negative_ratio.items()
            },
            "negative_dimension_scope": "These are Gamma-algebra values only. Interpreting them as endpoint Martin ratios requires an actual graph identity and the proposed Mellin-pole interpolation theorem.",
            "graph_realization": None,
            "endpoint_parity_filter": parity_filter(16, counter),
            "uniform_endpoint_obstruction": "Excluded at every graph size by gamma-asymptotic-obstruction.md because F(0)=35035/36363 is not one, conditional on the proposed Gamma-period transfer and saddle theorem.",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-q", type=int, default=16)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("scalar-gamma-charge.json"))
    arguments = parser.parse_args()
    record = make_record(arguments.max_q)
    arguments.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"output": str(arguments.output),
                      "paired_rank_nullity": [[row["q"], row["rank"], row["nullity"]] for row in record["scan"]],
                      "gauss_projection_rank": [[row["q"], row["gamma_counter_projection_rank"]] for row in record["gauss_scan"]],
                      "candidate_q10": record["candidate_q10"],
                      "candidate_q16": record["candidate_q16"]}, indent=2))


if __name__ == "__main__":
    main()
