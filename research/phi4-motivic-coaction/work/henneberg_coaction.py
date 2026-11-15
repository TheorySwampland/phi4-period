"""New algebraic structure of the Henneberg logarithmic family.

Run: uv run --no-project --with sympy==1.14.0 <script>
This does not rerun the original kernel certificate.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


def quotient_kirchhoff(vertices, edges, identified):
    representative = min(identified)
    identify = lambda vertex: representative if vertex in identified else vertex
    nodes = sorted({identify(vertex) for vertex in vertices})
    quotient_edges = [(identify(a), identify(b), parameter) for a, b, parameter in edges]
    result = sp.S.Zero
    for chosen in itertools.combinations(range(len(edges)), len(nodes) - 1):
        parent = {node: node for node in nodes}

        def find(node):
            while parent[node] != node:
                node = parent[node]
            return node

        for index in chosen:
            a, b, _ = quotient_edges[index]
            aa, bb = find(a), find(b)
            if aa == bb:
                break
            parent[aa] = bb
        else:
            if len({find(node) for node in nodes}) == 1:
                result += sp.prod(parameter for index, (_, _, parameter) in enumerate(edges) if index not in chosen)
    return sp.expand(result)


def main():
    p, q, r = sp.symbols("p q r", positive=True)
    D = p * q + p * r + q * r
    ratios = [1 + variable ** 2 / D for variable in (p, q, r)]
    connection = sp.Matrix([[sp.factor(sp.diff(ratio, variable) / ratio) for variable in (p, q, r)] for ratio in ratios])
    cancellation = (sp.Matrix([[1 / p, 1 / q, 1 / r]]) * connection).applyfunc(sp.factor)
    assert cancellation == sp.zeros(1, 3)
    x, y, z, t = sp.symbols("x y z t", positive=True)
    S = x + y + z
    logarithms = [sp.log((x + y) * (x + z) / (x * S)), sp.log((x + y) * (y + z) / (y * S)), sp.log((x + z) * (y + z) / (z * S))]
    entropy = sum(pair * sp.log(pair) for pair in (x + y, x + z, y + z)) - sum(variable * sp.log(variable) for variable in (x, y, z)) - S * sp.log(S)
    for variable, logarithm in zip((x, y, z), logarithms, strict=True):
        assert sp.simplify(sp.logcombine(sp.diff(entropy, variable) - logarithm, force=True)) == 0
    assert sp.factor(sp.diff(entropy, x, y, z) - 1 / S ** 2) == 0
    for variable in (x, y, z):
        assert sp.simplify(sp.limit(entropy, variable, 0, dir="+")) == 0
    exponent_matrix = sp.Matrix([
        [-1, 0, 0, 1, 1, 0, -1],
        [0, -1, 0, 1, 0, 1, -1],
        [0, 0, -1, 0, 1, 1, -1],
    ])
    assert exponent_matrix.rank() == 3
    assert sp.factor(D + p ** 2 - (p + q) * (p + r)) == 0
    assert sp.factor((1 / p) * (p ** 2 / D) / (1 + t * p ** 2 / D) - p / (D + t * p ** 2)) == 0
    source = json.loads(Path(__file__).with_name("henneberg-kernel.json").read_text())
    u, v, w, s, k = sp.symbols("u v w s k", positive=True)
    namespace = {str(variable): variable for variable in (u, v, w, s, k)}
    core_polynomial = {name: sp.sympify(poly, locals=namespace) for name, poly in source["core_polynomial"].items()}
    edges = [(0, 2, u), (0, 3, v), (1, 2, w), (1, 3, s), (2, 3, k)]
    quotient_expected = [({0, 1}, core_polynomial["p"] + core_polynomial["q"]), ({0, 2}, core_polynomial["p"] + core_polynomial["r"]), ({1, 2}, core_polynomial["q"] + core_polynomial["r"]), ({0, 1, 2}, core_polynomial["C"])]
    for identified, expected in quotient_expected:
        assert sp.expand(quotient_kirchhoff(range(4), edges, identified) - expected) == 0
    A0 = sp.factor(core_polynomial["A"].subs(u, 0))
    P0 = sp.factor(sp.cancel(core_polynomial["p"] / u).subs(u, 0))
    C0 = sp.factor(sp.cancel(core_polynomial["C"] / u).subs(u, 0))
    assert P0 != sp.nan and C0 != sp.nan
    fixed_interval_kernel = core_polynomial["p"] / (core_polynomial["A"] * (core_polynomial["A"] * core_polynomial["C"] + t * core_polynomial["p"] ** 2))
    assert sp.factor(sp.limit(fixed_interval_kernel, u, 0, dir="+") - P0 / (A0 ** 2 * C0)) == 0
    record = {
        "scope": "Universal logarithmic-family algebra and new quotient/boundary calculation; no global coaction closure claim",
        "connection_matrix_coordinate": ["p", "q", "r"],
        "connection_matrix": [[str(entry) for entry in row] for row in connection.tolist()],
        "reciprocal_alphabet": ["x", "y", "z", "x+y", "x+z", "y+z", "x+y+z"],
        "logarithm_exponent_matrix": [[int(entry) for entry in row] for row in exponent_matrix.tolist()],
        "exponent_rank": 3,
        "tetrahedron_boundary_at_u_zero": {"A0": str(A0), "p_over_u": str(P0), "C_over_u": str(C0), "bare_form_du_over_u_coefficient": str(1 / (A0 * P0)), "fixed_interval_regular_limit": str(P0 / (A0 ** 2 * C0))},
        "check": {"weighted_connection_cancellation": True, "entropy_gradient": True, "cube_mixed_derivative": True, "cube_zero_face": True, "logarithm_independence": True, "fixed_interval_pencil": True, "quotient_graph_polynomial": True, "pinch_resolution_limit": True},
    }
    output = Path(__file__).with_name("henneberg-coaction.json")
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
