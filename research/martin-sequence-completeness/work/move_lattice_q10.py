"""Exact shorter q=10 scalar counters, without a uniform-endpoint graph path."""

from fractions import Fraction
import json
from pathlib import Path

from move_lattice import add, counter


def recurrence_factor(values, q):
    product = Fraction(1)
    for j, exponent in enumerate(values, 1):
        product *= Fraction(q - j, q) ** (-exponent)
    return product


def run():
    q = 10
    original_a = (2, -3, 0, -4, 0, 6, 0, 7, -8)
    original_b = (1, -4, 0, 8, 0, -2, -10, 6, 1)
    primitive_c = (1, -2, 0, 0, 0, 2, -2, 4, -3)
    primitive_d = (0, 1, 0, -4, 0, 2, 4, -1, -2)
    assert tuple(2 * c + d for c, d in zip(primitive_c, primitive_d)) == original_a
    assert tuple(c - 2 * d for c, d in zip(primitive_c, primitive_d)) == original_b
    data = {
        "C": {
            "counter": primitive_c,
            "reflection": [(1, 10, 11, 18), (6, 6, 10, 18),
                           (8, 8, 11, 13), (8, 8, 11, 13)],
            "insertion": [(1, 1, 18), (1, 8, 11), (6, 6, 8)],
            "contraction": [(1, 7, 12), (1, 7, 12), (2, 9, 9)],
            "duplication_relation_power": [4, -2],
        },
        "D": {
            "counter": primitive_d,
            "reflection": [(2, 11, 11, 16), (6, 6, 12, 16),
                           (7, 7, 10, 16), (7, 7, 10, 16)],
            "insertion": [(2, 2, 16), (6, 7, 7), (6, 7, 7)],
            "contraction": [(2, 9, 9), (4, 4, 12), (4, 8, 8)],
            "duplication_relation_power": [2, 4],
        },
    }
    for value in data.values():
        target = value["counter"]
        assert sum((q - j) * e for j, e in enumerate(target, 1)) == 0
        assert all(sum(w) == 4 * q for w in value["reflection"])
        assert add(counter(w, q) for w in value["reflection"]) == target
        plus = add(counter(w, q) for w in value["insertion"])
        minus = add(counter(w, q) for w in value["contraction"])
        assert tuple(p - m for p, m in zip(plus, minus)) == target
        rational = recurrence_factor(target, q)
        assert rational == Fraction(1, 4)
        powers = value["duplication_relation_power"]
        power_of_two = Fraction(3, 5) * powers[0] + Fraction(1, 5) * powers[1]
        assert power_of_two == 2
        value.update({"lower_l1": sum(map(abs, target)),
                      "physical_recurrence_factor": str(rational),
                      "physical_gamma_factor": 4,
                      "physical_multiplier": "1",
                      "minimum_formal_reflection_count": 4,
                      "minimum_formal_star_count": 6})

    # Any integer-span counter with lower l1 < 14 has |a| < 14 and |b| < 3.5,
    # because coordinate 1 is a and coordinate 4 is -4*b.
    shortest = []
    for a in range(-13, 14):
        for b in range(-3, 4):
            if not (a or b):
                continue
            value = tuple(a * c + b * d for c, d in zip(primitive_c, primitive_d))
            norm = sum(map(abs, value))
            assert norm >= 14
            if norm == 14:
                shortest.append([a, b])
    result = {
        "purpose": "Formal scalar Gamma identity and move decomposition; no common graph path",
        "q": q,
        "original_A": original_a,
        "original_B": original_b,
        "saturated_basis": data,
        "smallest_nonzero_lower_l1_in_integer_span": 14,
        "shortest_basis_coefficient": shortest,
        "minimum_count_reason": "Full l1 is 28; reflection adds at most 8, star at most 6, and stars have equal insertion/contraction counts",
    }
    destination = Path(__file__).with_name("move-lattice-q10.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
