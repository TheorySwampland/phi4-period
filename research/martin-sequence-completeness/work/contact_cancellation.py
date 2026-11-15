"""Exact witness showing that a common six-valent contact core is insufficient.

Run with uv run research/martin-sequence-completeness/work/contact_cancellation.py.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"


def is_tree(vertices, edges):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in edges:
        u, v = find(u), find(v)
        if u == v:
            return False
        parent[u] = v
    return len({find(v) for v in vertices}) == 1


def ordered_tree_pair_count(edges):
    vertices = set(range(7))
    decompletion = sorted(e for e in edges if 7 not in e)
    count = 0
    for selected in combinations(range(len(decompletion)), 6):
        selected = set(selected)
        first = [e for i, e in enumerate(decompletion) if i in selected]
        second = [e for i, e in enumerate(decompletion) if i not in selected]
        if is_tree(vertices, first) and is_tree(vertices, second):
            count += 1
    return count


def smallest_nontrivial_cut(edges):
    return min(
        sum((u in side) != (v in side) for u, v in edges)
        for size in (2, 3, 4)
        for subset in combinations(range(8), size)
        for side in (set(subset),)
    )


def contract_04(edges):
    return sorted(
        tuple(sorted((0 if u == 4 else u, 0 if v == 4 else v)))
        for u, v in edges
        if (u, v) != (0, 4)
    )


def census_edges(text, index):
    line = next(
        line for line in text.splitlines()
        if line.startswith(f"Period[6,{index}]:=")
    )
    return sorted(
        tuple(map(int, match))
        for match in re.findall(r"\{(\d+), (\d+)\}", line)
    )


def period_difference_bound():
    f = Fraction
    n = 20
    z3 = sum((f(1, j**3) for j in range(1, n + 1)), f())
    z5 = sum((f(1, j**5) for j in range(1, n + 1)), f())
    u3 = z3 + f(1, 2 * n**2)
    u5 = z5 + f(1, 4 * n**4)
    z53 = sum(
        (
            f(1, j**5)
            * sum((f(1, k**3) for k in range(1, j)), f())
            for j in range(2, n + 1)
        ),
        f(),
    )
    u53 = z53 + u3 * f(1, 4 * n**4)
    pi_lower, pi_upper = f(314159, 100000), f(314160, 100000)
    lower = f(7344, 5) * z53 - f(986, 2625) * pi_upper**8 + 2844 * z3 * z5
    upper = f(7344, 5) * u53 - f(986, 2625) * pi_lower**8 + 2844 * u3 * u5
    return {
        "outer_sum_limit": n,
        "pi_interval": ["3.14159", "3.14160"],
        "lower_greater_than_32_exact": lower > 32,
        "upper_less_than_37_exact": upper < 37,
        "lower_approximation": float(lower),
        "upper_approximation": float(upper),
    }


def hexagon_contact_witness():
    outside = {e for e in combinations(range(4), 2) if e != (0, 1)}
    spoke = (0, 1, 0, 1, 2, 3)
    matching = [
        [(0, 1), (2, 3), (4, 5)],
        [(1, 2), (3, 4), (5, 0)],
    ]
    endpoints = []
    for pairs in matching:
        edges = outside | {(4, 5), (4, 6), (5, 6)}
        for new_vertex, pair in enumerate(pairs, 4):
            for old_vertex in pair:
                edges.add(tuple(sorted((new_vertex, spoke[old_vertex]))))
        complement = {
            vertex: {
                other for other in range(7)
                if other != vertex and tuple(sorted((vertex, other))) not in edges
            }
            for vertex in range(7)
        }
        unused = set(range(7))
        components = []
        while unused:
            stack = [unused.pop()]
            component = []
            while stack:
                vertex = stack.pop()
                component.append(vertex)
                for other in complement[vertex] & unused:
                    unused.remove(other)
                    stack.append(other)
            components.append(sorted(component))
        endpoints.append({
            "contracted_rim_matching": pairs,
            "endpoint_edges": sorted(edges),
            "degree": [sum(vertex in edge for edge in edges) for vertex in range(7)],
            "complement_component": sorted(components),
            "complement_component_size": sorted(map(len, components)),
        })
    return {
        "outside_edges": sorted(outside),
        "cyclic_spoke_labels": spoke,
        "endpoint": endpoints,
    }


def main():
    raw = SOURCE.read_bytes()
    first = {(u, v) for u in range(4) for v in range(4, 8)}
    second = first - {(0, 5), (1, 4)} | {(0, 1), (4, 5)}
    specifications = [
        ("bipartite", first, 4, [1, 4, 5, 6, 2, 3, 7, 8]),
        ("mixed", second, 3, [1, 2, 5, 6, 7, 8, 3, 4]),
    ]
    record = []
    for name, edges, index, vertex_map in specifications:
        transformed = sorted(
            tuple(sorted((vertex_map[u], vertex_map[v]))) for u, v in edges
        )
        count = ordered_tree_pair_count(edges)
        record.append({
            "name": name,
            "edges": sorted(edges),
            "degree": [sum(v in e for e in edges) for v in range(8)],
            "smallest_nontrivial_cut": smallest_nontrivial_cut(edges),
            "ordered_tree_pair_count": count,
            "martin": count // 2,
            "census_label": [6, index],
            "vertex_map": vertex_map,
            "map_matches_census_exactly": transformed == census_edges(raw.decode(), index),
        })
    result = {
        "purpose": "Exact common-contact-core obstruction, not a period equality",
        "source_sha256": sha256(raw).hexdigest(),
        "graph": record,
        "contracted_edge": [0, 4],
        "contracted_cores_equal": contract_04(first) == contract_04(second),
        "contracted_core_edges": contract_04(first),
        "period_P63_minus_P64_bound": period_difference_bound(),
        "hexagon_contact_witness": hexagon_contact_witness(),
    }
    output = WORK / "contact-cancellation.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
