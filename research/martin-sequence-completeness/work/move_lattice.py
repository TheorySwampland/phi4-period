"""Exact scalar move-counter calculation; this does not construct a graph path."""

from itertools import combinations_with_replacement
import json
from pathlib import Path


def counter(arguments, q):
    values = [0] * (q - 1)
    for argument in arguments:
        if argument < q:
            values[argument - 1] += 1
        elif argument > q:
            values[2 * q - argument - 1] -= 1
    return tuple(values)


def add(values):
    values = list(values)
    return tuple(map(sum, zip(*values)))


def run():
    q = 16
    lower = (-1, 1, 0, 2, 0, 1, -1, -4, -1, 1, 0, 2, 0, 1, -1)
    charge = sum((q - j) * value for j, value in enumerate(lower, 1))
    assert charge == 0

    reflection = [(2, 6, 25, 31), (4, 12, 24, 24),
                  (4, 12, 24, 24), (10, 14, 17, 23)]
    assert all(sum(row) == 4 * q and all(0 < j < 2 * q for j in row)
               for row in reflection)
    assert add(counter(row, q) for row in reflection) == lower

    insertion = [(2, 14, 16), (4, 4, 24), (6, 12, 14), (10, 10, 12)]
    contraction = [(1, 10, 21), (7, 11, 14), (8, 8, 16), (8, 9, 15)]
    plus = add(counter(row, q) for row in insertion)
    minus = add(counter(row, q) for row in contraction)
    assert tuple(x - y for x, y in zip(plus, minus)) == lower

    star = {}
    for a in range(1, 2 * q):
        for b in range(a, 2 * q):
            c = 2 * q - a - b
            if c >= b:
                star.setdefault(counter((a, b, c), q), (a, b, c))
    values = list(star)
    exclusion = []
    for size in range(1, 4):
        sums = {add(values[index] for index in indices)
                for indices in combinations_with_replacement(range(len(values)), size)}
        hit = any(tuple(value - target for value, target in zip(row, lower)) in sums
                  for row in sums)
        assert not hit
        exclusion.append({"insertions": size, "contractions": size,
                          "distinct_sums": len(sums), "candidate_realized": hit})

    basis = [sum(lower[:j]) for j in range(1, q - 1)]
    result = {
        "purpose": "Formal local counter lattice only; no common graph or uniform endpoint is constructed",
        "q": q,
        "lower_counter": lower,
        "charge": charge,
        "basis_coefficient": basis,
        "reflection_spoke": reflection,
        "minimum_formal_reflection_count": 4,
        "reflection_lower_bound_method": "Full counter has l1 norm 32; a reflection contributes at most 8",
        "star_insertion_selected_triangle": insertion,
        "star_contraction_selected_triangle": contraction,
        "distinct_star_counter_count": len(values),
        "star_exclusion": exclusion,
        "minimum_formal_star_count": 8,
    }
    destination = Path(__file__).with_name("move-lattice.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
