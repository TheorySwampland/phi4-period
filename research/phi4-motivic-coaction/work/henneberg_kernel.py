"""Exact polynomial and logarithmic checks for the K4-to-W4 Henneberg move.

Run: uv run --no-project --with networkx==3.7 --with sympy==1.14.0 <script>
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import networkx as nx
import sympy as sp


def forest_polynomial(vertices, edges, partition):
    """Complement-monomial polynomial for forests with the terminal partition."""
    component_count = len(partition)
    terminal_set = set().union(*partition)
    wanted = {frozenset(block) for block in partition}
    polynomial = sp.S.Zero
    for selected in itertools.combinations(range(len(edges)), len(vertices) - component_count):
        graph = nx.Graph()
        graph.add_nodes_from(vertices)
        graph.add_edges_from(edges[index][:2] for index in selected)
        if not nx.is_forest(graph):
            continue
        actual = {frozenset(component & terminal_set) for component in nx.connected_components(graph)}
        if actual != wanted:
            continue
        polynomial += sp.prod(edge[2] for index, edge in enumerate(edges) if index not in selected)
    return sp.expand(polynomial)


def main():
    u, v, w, s, k, t, x, y, z = sp.symbols("u v w s k t x y z", positive=True)
    # Core K=K4\ab: a=0, b=1, c=2, d=3. New trivalent vertex is 4.
    core = [(0, 2, u), (0, 3, v), (1, 2, w), (1, 3, s), (2, 3, k)]
    A = forest_polynomial(range(4), core, [{0, 1, 2}])
    p = forest_polynomial(range(4), core, [{0}, {1, 2}])
    q = forest_polynomial(range(4), core, [{1}, {0, 2}])
    r = forest_polynomial(range(4), core, [{2}, {0, 1}])
    C = forest_polynomial(range(4), core, [{0}, {1}, {2}])
    H = core + [(0, 1, t)]
    G = core + [(0, 4, x), (1, 4, y), (2, 4, z)]
    psi_H = forest_polynomial(range(4), H, [{0, 1, 2}])
    psi_G = forest_polynomial(range(5), G, [{0, 1, 2}])
    assert sp.expand(A * C - p * q - p * r - q * r) == 0
    assert sp.expand(psi_H - (t * A + p + q)) == 0
    assert sp.expand(psi_G - (A * (x * y + x * z + y * z) + (q + r) * x + (p + r) * y + (p + q) * z + C)) == 0
    aa, pp, qq, rr, zz = sp.symbols("A p q r z", positive=True)
    dd = pp * qq + pp * rr + qq * rr
    bb = aa * zz + qq + rr
    ff = aa * zz + pp + rr
    ee = (pp + qq) * zz + dd / aa
    assert sp.expand(aa * ee - bb * ff + (aa * zz + rr) ** 2) == 0
    symmetric = sum(sp.log(1 + term ** 2 / dd) / term for term in (pp, qq, rr))
    derivative_check = sp.diff(symmetric, rr) + sp.log((rr + pp) * (rr + qq) / dd) / rr ** 2
    assert sp.simplify(sp.logcombine(derivative_check, force=True)) == 0
    xi, eta, ell = sp.symbols("xi eta ell", positive=True)
    P = pp / aa
    lower_s = pp ** -1 * qq
    lower_t = pp ** -1 * rr
    ratio_t = (1 / (ell - 1) - lower_s) / (1 + lower_s)
    ratio_s = (1 / ((ell - 1) * eta) - ratio_t) / (1 + ratio_t)
    radial = P / xi
    triangular_jacobian = sp.diff(radial, xi) * sp.diff(ratio_s, eta) * sp.diff(ratio_t, ell)
    original_form_coefficient = triangular_jacobian / (aa ** 2 * radial ** 2 * (ratio_s + ratio_t + ratio_s * ratio_t) ** 2)
    assert sp.factor(original_form_coefficient + 1 / (aa * pp * ell)) == 0
    upper_ell = (1 + lower_s) * (1 + lower_t) / (lower_s + (1 + lower_s) * lower_t)
    assert sp.factor(upper_ell - (1 + pp ** 2 / dd)) == 0
    record = {
        "scope": "Exact symbolic identity; no canonical motivic lift assertion",
        "edge_assignment": {"u": "ac", "v": "ad", "w": "bc", "s": "bd", "k": "cd", "t": "ab", "x": "a-new", "y": "b-new", "z": "c-new"},
        "core_polynomial": {name: str(poly) for name, poly in [("A", A), ("p", p), ("q", q), ("r", r), ("C", C)]},
        "check": {
            "forest_Dodgson_identity": True,
            "Henneberg_graph_polynomial": True,
            "smaller_graph_polynomial": True,
            "elimination_square": True,
            "log_kernel_derivative": True,
            "positive_sector_rational_jacobian": True,
            "positive_sector_log_endpoint": True,
        },
        "symmetric_kernel_at_A_p_q_r_equal_one": str(sp.simplify(symmetric.subs({pp: 1, qq: 1, rr: 1}))),
    }
    output = Path(__file__).with_name("henneberg-kernel.json")
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
