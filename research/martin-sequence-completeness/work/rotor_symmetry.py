"""Full circuit polynomials of the exceptional pairs, not sequence prefixes."""

from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp
import networkx as nx

from exceptional_pair import load_graphs


WORK = Path(__file__).resolve().parent


def circuit_polynomial(graph):
    edges = sorted(tuple(sorted(edge)) for edge in graph.edges())
    incidence = {vertex: [] for vertex in graph}
    for index, (u, v) in enumerate(edges):
        incidence[u].append(index)
        incidence[v].append(index)
    # After contracting each original edge to a point, a transition joins its
    # edge labels. Components of the resulting 2-regular graph are circuits.
    transitions = []
    for vertex in sorted(graph):
        a, b, c, d = incidence[vertex]
        transitions.append((((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))))
    counts = Counter()
    for choices in product(range(3), repeat=len(transitions)):
        parent = list(range(len(edges)))
        components = len(edges)

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for transition, choice in zip(transitions, choices):
            for a, b in transition[choice]:
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
                    components -= 1
        counts[components] += 1
    return dict(sorted(counts.items()))


def tree_count(graph):
    vertices = sorted(graph)
    laplacian = sp.Matrix([
        [graph.degree(u) if u == v else -int(graph.has_edge(u, v)) for v in vertices]
        for u in vertices
    ])
    return int(laplacian[:-1, :-1].det())


def patch_response(graph, vertices, boundary):
    vertices = set(vertices)
    edges = sorted(tuple(sorted(edge)) for edge in graph.subgraph(vertices).edges())
    incidence = {vertex: [] for vertex in vertices}
    for index, (u, v) in enumerate(edges):
        incidence[u].append(index)
        incidence[v].append(index)
    for index, edge in enumerate(boundary):
        vertex = next(vertex for vertex in edge if vertex in vertices)
        incidence[vertex].append(len(edges)+index)
    transitions = []
    for vertex in sorted(vertices):
        a, b, c, d = incidence[vertex]
        transitions.append((((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))))
    counts = Counter()
    for choices in product(range(3), repeat=len(transitions)):
        parent = list(range(len(edges)+len(boundary)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for transition, choice in zip(transitions, choices):
            for a, b in transition[choice]:
                parent[find(a)] = find(b)
        components = {find(i) for i in range(len(parent))}
        port_groups = {}
        for port in range(len(boundary)):
            port_groups.setdefault(find(len(edges)+port), []).append(port)
        assert all(len(group) == 2 for group in port_groups.values())
        pairing = tuple(sorted(tuple(group) for group in port_groups.values()))
        closed = len(components-set(port_groups))
        counts[pairing, closed] += 1
    result = {}
    for (pairing, closed), value in counts.items():
        result.setdefault(pairing, Counter())[closed] += value
    return result


def loops(first, second):
    parent = list(range(2*len(first)))

    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for u, v in first+second:
        parent[find(u)] = find(v)
    return len({find(i) for i in range(len(parent))})


def critical_patch_data(graph):
    left = {1, 3, 8, 9, 10}
    right = set(graph)-left
    boundary = sorted(tuple(sorted(edge)) for edge in graph.edges()
                      if len(set(edge) & left) == 1)
    modified = graph.copy()
    modified.remove_edges_from(((1, 3), (3, 8), (9, 10)))
    modified.add_edges_from(((1, 8), (3, 9), (3, 10)))
    a = patch_response(graph, left, boundary)
    b = patch_response(modified, left, boundary)
    exterior = patch_response(graph, right, boundary)

    def symbolic_patch(patch):
        vertices = sorted(patch)
        edges = sorted(tuple(sorted(edge)) for edge in patch.edges())
        variables = sp.symbols(f"x0:{len(edges)}")
        matrix = sp.eye(len(vertices))
        for edge, variable in zip(edges, variables):
            i, j = (vertices.index(vertex) for vertex in edge)
            matrix[i, j] = matrix[j, i] = -variable
        determinant = sp.expand(matrix.det())
        adjugate = matrix.adjugate()
        return {
            "vertex": vertices,
            "edge_variable": [{"edge": edge, "variable": str(variable)}
                              for edge, variable in zip(edges, variables)],
            "determinant": str(determinant),
            "adjugate": [[str(sp.expand(adjugate[i, j])) for j in range(len(vertices))]
                         for i in range(len(vertices))],
        }

    def jet(response):
        zero, first = {}, {}
        for pairing, polynomial in response.items():
            zero[pairing] = sum(c*(-2)**power for power, c in polynomial.items())
            first[pairing] = sum(power*c*(-2)**(power-1) for power, c in polynomial.items()
                                 if power)
        return zero, first

    a0, a1 = jet(a)
    b0, b1 = jet(b)
    w0, w1 = jet(exterior)
    difference0 = {p: a0.get(p, 0)-b0.get(p, 0) for p in set(a0)|set(b0)}
    difference1 = {p: a1.get(p, 0)-b1.get(p, 0) for p in set(a1)|set(b1)}

    def pair(v, w, derivative=False):
        total = 0
        for p, vp in v.items():
            if vp:
                for q, wq in w.items():
                    if wq:
                        k = loops(p, q)
                        total += vp*wq*(k*(-2)**(k-1) if derivative else (-2)**k)
        return total

    return {
        "left_vertex": sorted(left),
        "right_vertex": sorted(right),
        "boundary_edge": boundary,
        "left_edge_before": sorted(tuple(sorted(edge)) for edge in graph.subgraph(left).edges()),
        "left_edge_after": sorted(tuple(sorted(edge)) for edge in modified.subgraph(left).edges()),
        "right_edge": sorted(tuple(sorted(edge)) for edge in graph.subgraph(right).edges()),
        "response_pairing_count": [len(a), len(b), len(exterior)],
        "triangle_tail_symbolic_matrix": symbolic_patch(graph.subgraph(left)),
        "square_leaf_symbolic_matrix": symbolic_patch(modified.subgraph(left)),
        "nonzero_specialized_difference_entries": sum(value != 0 for value in difference0.values()),
        "specialized_difference_squared_euclidean_norm": sum(value*value for value in difference0.values()),
        "closed_difference_zeroth_order": pair(difference0, w0),
        "closed_difference_derivative_left_response": pair(difference1, w0),
        "closed_difference_derivative_Gram": pair(difference0, w0, derivative=True),
        "closed_difference_derivative_right_response": pair(difference0, w1),
        "common_Martin_derivative": pair(a0, w0, derivative=True),
        "response_difference": [
            {"pairing": p, "value_at_minus_two": value, "derivative_at_minus_two": difference1.get(p, 0)}
            for p, value in sorted(difference0.items()) if value or difference1.get(p, 0)
        ],
    }


def main():
    x = sp.Symbol("N")
    graphs = load_graphs()
    polynomials = {}
    records = {}
    for label, graph in graphs.items():
        count = circuit_polynomial(graph)
        polynomial = sum(value*x**power for power, value in count.items())
        polynomials[label] = polynomial
        records[str(label)] = {
            "circuit_count": count,
            "transition_system_count": sum(count.values()),
            "circuit_polynomial": str(polynomial),
            "factorization": str(sp.factor(polynomial)),
            "Martin_invariant": int(-sp.diff(polynomial, x).subs(x, -2)/12),
            "spanning_tree_count": tree_count(graph),
            "decompletion_tree_count": {
                str(vertex): tree_count(graph.subgraph(set(graph)-{vertex}))
                for vertex in sorted(graph)
            },
        }
    comparison = {}
    for first, second in ((30, 36), (31, 35)):
        difference = sp.expand(polynomials[first]-polynomials[second])
        comparison[f"{first},{second}"] = {
            "difference": str(difference),
            "factorization": str(sp.factor(difference)),
        }
    result = {
        "purpose": "Full circuit-partition polynomial obstruction; not an additional Martin prefix",
        "source": "source/periods-1603.04289v2.txt",
        "graph": records,
        "comparison": comparison,
        "critical_patch": critical_patch_data(graphs[30]),
    }
    destination = WORK/"rotor-symmetry.json"
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
