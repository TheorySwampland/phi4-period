"""Exact graph and positive-kernel identities for the six-loop relation route.

Run with uv run --no-project --with networkx==3.7 --with sympy==1.14.0 python <script>.
"""

import json
from pathlib import Path

import networkx as nx
import sympy as sp


def banana_completion(indices):
    graph = nx.Graph()
    graph.add_nodes_from(["0", "1", "z", "inf"])
    for arm, length in enumerate(indices):
        path = ["1"] + [f"{arm}:{i}" for i in range(length)] + ["z"]
        graph.add_edges_from(zip(path, path[1:]))
        for vertex in path[1:-1]:
            graph.add_edge("0", vertex)
            graph.add_edge("inf", vertex)
    return graph


def endpoint_ladder(length):
    graph = nx.Graph()
    path = ["1"] + [f"u{i}" for i in range(length)]
    graph.add_edges_from(zip(path, path[1:] + ["1"]))
    graph.add_edges_from(("0", vertex) for vertex in path)
    return graph


def main():
    source = json.loads(Path(__file__).with_name("marked-product-source.json").read_text())
    C63 = nx.Graph(source["completed_graph"]["P6,3"])
    C64 = nx.Graph(source["completed_graph"]["P6,4"])
    b1111 = banana_completion([1, 1, 1, 1])
    b0112 = banana_completion([0, 1, 1, 2])
    checks = {
        "banana_1111_is_P64": nx.is_isomorphic(b1111, C64),
        "banana_0112_is_P63": nx.is_isomorphic(b0112, C63),
        "F2_at_one_is_K4": nx.is_isomorphic(endpoint_ladder(2), nx.complete_graph(4)),
        "F3_at_one_is_W4": nx.is_isomorphic(endpoint_ladder(3), nx.wheel_graph(5)),
    }
    b, v, beta, t, a, A, s = sp.symbols("b v beta t a A s")
    B = A - 2 * s + 1
    D1 = b**2 + 2 * b * s + A
    Q = b * B + v * D1
    kappa = b * (1 - v) / (b + v)
    mass = b * v * (1 + b)**2 / (b + v)**2
    d = kappa**2 + mass
    E = A - 2 * kappa * s + d
    K = beta * E + mass
    D2 = A * beta**2 + 2 * kappa * s * beta + kappa**2
    checks["triangle_resultant"] = sp.factor((1 + b) * (b + A) - b * B - D1) == 0
    checks["massive_propagator_factorization"] = sp.factor(Q - (b + v) * (A - 2 * kappa * s + kappa**2 + mass)) == 0
    checks["massive_constant"] = sp.factor(d - b * (1 + b * v) / (b + v)) == 0
    checks["massive_triangle_resultant"] = sp.factor((1 + beta) * (A * beta + d) - K - D2) == 0
    alpha = K * t / ((A * beta + d) * (1 - t))
    pullback = sp.diff(alpha, t) / ((1 + beta + alpha) * ((A * beta + d) * alpha + K))
    # This first Mobius convention reverses the standard log interpolation.
    checks["alpha_interval_pullback"] = sp.factor(pullback - 1 / ((1 + beta) * (A * beta + d) - t * D2)) == 0
    result = {
        "scope": "Exact graph and rational algebra; the signed period relation remains unproved",
        "source_graph_file": "marked-product-source.json",
        "networkx": nx.__version__,
        "sympy": sp.__version__,
        "check": checks,
        "kernel": {
            "kappa": str(kappa),
            "mu_squared": str(mass),
            "E": str(E),
            "K": str(K),
            "D2": str(D2),
            "F2_rational_denominator": "(b+v)*(K+t*D2), b,beta>0 and 0<v,t<1",
        },
        "graph": {
            "B1111": {"vertex_count": b1111.number_of_nodes(), "edge_count": b1111.number_of_edges()},
            "B0112": {"vertex_count": b0112.number_of_nodes(), "edge_count": b0112.number_of_edges()},
        },
    }
    assert all(checks.values()), checks
    Path(__file__).with_name("six-loop-relation.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
