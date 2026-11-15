"""Check the rational rectangle insertion reducing Z5 to decorated W4.

Run: uv run --no-project --with sympy --with networkx python <this-file>
"""

from itertools import combinations
import json
from pathlib import Path

import networkx as nx
import sympy as sp


def kirchhoff(vertices, labeled_edges):
    result = 0
    tree_count = 0
    for selected in combinations(range(len(labeled_edges)), len(vertices) - 1):
        graph = nx.Graph()
        graph.add_nodes_from(vertices)
        graph.add_edges_from(labeled_edges[index][:2] for index in selected)
        if nx.is_tree(graph):
            tree_count += 1
            result += sp.prod(
                edge[2]
                for index, edge in enumerate(labeled_edges)
                if index not in selected
            )
    return sp.expand(result), tree_count


u, w, x, y, z, v, t, ell, k, s = sp.symbols("u w x y z v t ell k s")
alpha, beta, gamma, A, B, C = sp.symbols("alpha beta gamma A B C")
zigzag_edges = [
    ("a", "c", u),
    ("b", "c", w),
    ("a", "n", x),
    ("b", "n", y),
    ("c", "n", z),
    ("a", "e", v),
    ("c", "d", t),
    ("e", "d", ell),
    ("b", "e", k),
    ("b", "d", s),
]
wheel_edges = [
    ("a", "c", u),
    ("b", "c", w),
    ("a", "n", x),
    ("b", "n", y),
    ("c", "n", z),
    ("a", "o", alpha),
    ("b", "o", beta),
    ("c", "o", gamma),
]
psi_z, tree_count_z = kirchhoff(["a", "b", "c", "d", "e", "n"], zigzag_edges)
psi_w, tree_count_w = kirchhoff(["a", "b", "c", "o", "n"], wheel_edges)

D = A * B + A * C + B * C
triangle_map = sp.Matrix([D / B, D / C, D / A])
L = sp.factor(sum(triangle_map))
substitution = {
    ell: triangle_map[0],
    k: triangle_map[1],
    s: triangle_map[2],
    v: alpha - A,
    t: gamma - C,
}
psi_substitution = psi_z.subs(substitution, simultaneous=True)
psi_w_substitution = psi_w.subs(beta, B)
jacobian = sp.factor(triangle_map.jacobian([A, B, C]).det())
identities = {
    "triangle_total": L - D**2 / (A * B * C),
    "triangle_jacobian": jacobian - D**3 / (A**2 * B**2 * C**2),
    "four_dimensional_measure": jacobian / L**2 - 1 / D,
    "graph_polynomial": psi_substitution / L - psi_w_substitution,
}
checks = {name: sp.cancel(value) == 0 for name, value in identities.items()}

graph_z = nx.Graph([(edge[0], edge[1]) for edge in zigzag_edges])
circulant = nx.Graph()
circulant.add_nodes_from(range(7))
for vertex in range(7):
    for step in (1, 2):
        circulant.add_edge(vertex, (vertex + step) % 7)
circulant.remove_node(0)
checks["zigzag_five_graph"] = nx.is_isomorphic(graph_z, circulant)
graph_w = nx.Graph([(edge[0], edge[1]) for edge in wheel_edges])
checks["wheel_four_graph"] = nx.is_isomorphic(graph_w, nx.wheel_graph(5))

result = {
    "status": "passed" if all(checks.values()) else "failed",
    "checks": checks,
    "spanning_tree_count": {"zigzag_five": tree_count_z, "wheel_four": tree_count_w},
    "zigzag_edge_list": [[edge[0], edge[1], str(edge[2])] for edge in zigzag_edges],
    "wheel_edge_list": [[edge[0], edge[1], str(edge[2])] for edge in wheel_edges],
    "scope": (
        "Exact rational insertion and graph identification. "
        "No final motivic zeta(7) evaluation is asserted by this script."
    ),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
if not all(checks.values()):
    raise SystemExit(1)
