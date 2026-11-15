"""Exact denominator-five direction-flow classification; no Gamma numerics.

Run with ``uv run python work/rational_gamma_five.py`` from the unit root.
The output is the bounded certificate used by rational-gamma-five.md.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
import json
from math import gcd
from pathlib import Path


def primitive(n):
    g = gcd(*n)
    return tuple(x // g for x in n)


def complement(n):
    return tuple(10 - x for x in n)


def edge_key(n):
    return min(n, complement(n))


def coordinate_counter(i):
    v = tuple(4 if j == i else 1 for j in range(3))
    w = tuple(5 - x for x in v)
    x = tuple((5 + t) // 3 for t in v)
    y = tuple((10 - t) // 3 for t in v)
    out = Counter()
    for sign, vectors in (
        (1, (tuple(2 * t for t in v), tuple(3 * t for t in y),
             w, tuple(2 * t for t in x))),
        (-1, (tuple(2 * t for t in w), v,
              tuple(3 * t for t in x), tuple(2 * t for t in y))),
    ):
        for vector in vectors:
            out[vector] += sign
    return {n: e for n, e in out.items() if e}


def charge(counter):
    return [str(sum(Fraction(e * n[i], 5) for n, e in counter.items()))
            for i in range(3)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    pairs = [n for n in product(range(11), repeat=3)
             if (0, 0, 0) < n < complement(n)]
    integer_pairs = [n for n in pairs if all(x % 5 == 0 for x in n)]
    noninteger_pairs = [n for n in pairs if n not in integer_pairs]
    edges = [(n, complement(n), primitive(n), primitive(complement(n)))
             for n in noninteger_pairs]
    adjacency = defaultdict(set)
    for i, (_, _, u, v) in enumerate(edges):
        adjacency[u].add(i)
        adjacency[v].add(i)

    # The signed incidence matrix is precisely denominator-wise direction
    # balance. Peeling degree-one vertices forces their edge coefficient zero.
    degree = {v: sum(2 if edges[i][2] == edges[i][3] else 1 for i in indices)
              for v, indices in adjacency.items()}
    queue = deque(v for v, d in degree.items() if d == 1)
    removed = set()
    while queue:
        v = queue.popleft()
        for i in adjacency[v] - removed:
            removed.add(i)
            for w in edges[i][2:]:
                degree[w] -= 1
                if degree[w] == 1:
                    queue.append(w)
    core = {i for i in range(len(edges)) if i not in removed}

    unseen = set(adjacency)
    components = 0
    while unseen:
        components += 1
        todo = [unseen.pop()]
        while todo:
            v = todo.pop()
            for i in adjacency[v]:
                for w in edges[i][2:]:
                    if w in unseen:
                        unseen.remove(w)
                        todo.append(w)

    cycles = [coordinate_counter(i) for i in range(3)]
    cycle_edges = [{edge_key(n) for n in counter} for counter in cycles]
    scalar_edges = {(j, j, j) for j in range(1, 5)}
    expected_core = scalar_edges | set.union(*cycle_edges)
    assert {edges[i][0] for i in core} == expected_core
    assert len(expected_core) == 16
    assert all(len(support) == 4 for support in cycle_edges)
    assert all(not cycle_edges[i] & cycle_edges[j]
               for i in range(3) for j in range(i))
    assert len(edges) - len(adjacency) + components == 7

    pole_certificates = []
    for i, counter in enumerate(cycles):
        balance = Counter()
        for n, e in counter.items():
            balance[primitive(n)] += e
            assert counter[complement(n)] == -e
        assert not any(balance.values())
        other = [j for j in range(3) if j != i]
        terms = []
        pole_order = 0
        for n, e in sorted(counter.items()):
            assert n[other[0]] == n[other[1]]
            value = (Fraction(-7, 6) * n[i]
                     + Fraction(13, 6) * n[other[0]]) / 5
            is_pole = value.denominator == 1 and value <= 0
            pole_order += e * is_pole
            terms.append({"numerator": n, "exponent": e,
                          "argument_at_pole": str(value)})
        assert pole_order == 1
        # Integer forms parallel to this hyperplane cannot meet its pole.
        for n in integer_pairs:
            for n in (n, complement(n)):
                if n[other[0]] != n[other[1]]:
                    continue
                value = (Fraction(-7, 6) * n[i]
                         + Fraction(13, 6) * n[other[0]]) / 5
                assert not (value.denominator == 1 and value <= 0)
        pole_certificates.append({"coordinate": "abc"[i],
                                  "hyperplane": f"{'abc'[i]}=-7/6, r=1",
                                  "net_pole_order": pole_order,
                                  "terms": terms,
                                  "charge_coefficients": charge(counter)})

    # For the r-only pairs, residue constancy is product(j/(10-j))^e_j=1.
    scalar_rows = {"2": [0, -2, 0, 1],
                   "3": [-2, 0, 1, -1],
                   "7": [0, 0, -1, 0]}
    scalar_kernel = [-1, 1, 0, 2]
    assert all(sum(a * b for a, b in zip(row, scalar_kernel)) == 0
               for row in scalar_rows.values())
    scalar_charge = sum(Fraction(2 * j - 10, 5) * scalar_kernel[j - 1]
                        for j in range(1, 5))
    assert scalar_charge == Fraction(-2, 5)

    result = {
        "scope": "Common coefficient denominator 5; a,b,c positive; r=a+b+c",
        "full_form_count": 2 * len(pairs),
        "complement_pair_count": len(pairs),
        "integer_pair_count": len(integer_pairs),
        "noninteger_pair_count": len(edges),
        "direction_vertex_count": len(adjacency),
        "direction_component_count": components,
        "direction_incidence_rank": len(adjacency) - components,
        "direction_kernel_dimension": len(edges) - len(adjacency) + components,
        "peeled_edge_count": len(removed),
        "core_edge_count": len(core),
        "core_edges": [{"numerator": edges[i][0],
                        "complement_numerator": edges[i][1],
                        "direction": edges[i][2],
                        "complement_direction": edges[i][3]}
                       for i in sorted(core)],
        "integer_pair_numerators": integer_pairs,
        "coordinate_cycle_pole_certificates": pole_certificates,
        "remaining_scalar_residue_prime_rows": scalar_rows,
        "remaining_scalar_residue_kernel": scalar_kernel,
        "remaining_scalar_kernel_charge": str(scalar_charge) + " r",
        "conclusion": "Physical-constant divisor cancellation and residue balance leave only scalar factors; zero charge then forces the empty counter.",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in (
        "complement_pair_count", "noninteger_pair_count",
        "direction_vertex_count", "direction_component_count",
        "direction_kernel_dimension", "peeled_edge_count",
        "core_edge_count", "remaining_scalar_kernel_charge")}, indent=2))


if __name__ == "__main__":
    main()
