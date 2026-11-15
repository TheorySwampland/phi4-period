"""Exact parameter graph reductions for exceptional eight-loop pairs.

Run with uv run --with networkx <this-file>.
"""

import ast
from itertools import combinations, permutations, product
import json
from pathlib import Path
import re

import networkx as nx

WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"
LABELS = (30, 31, 35, 36)


def load_graphs():
    text = SOURCE.read_text()
    graphs = {}
    for label in LABELS:
        match = re.search(rf"Period\[8,{label}\]:=\[(\[.*?\]),", text)
        edges = ast.literal_eval(match.group(1).replace("{", "(").replace("}", ")"))
        graphs[label] = nx.Graph(edges)
    return graphs


def first_reduction(graph, removed):
    """a+b+c=r; opposite K4 transition multiplicities are a,b,c."""
    neighbors = sorted(graph.neighbors(removed))
    reduced = nx.Graph()
    reduced.add_nodes_from(v for v in graph if v != removed)
    for u, v in graph.edges:
        if removed not in (u, v):
            reduced.add_edge(u, v, weight=(1, 1, 1))
    a, b, c, d = neighbors
    for color, matching in enumerate((((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c)))):
        for u, v in matching:
            old = reduced.get_edge_data(u, v, {}).get("weight", (0, 0, 0))
            weight = tuple(x + (i == color) for i, x in enumerate(old))
            reduced.add_edge(u, v, weight=weight)
    return reduced


def permuted(graph, permutation):
    new = graph.copy()
    for u, v in graph.edges:
        new[u][v]["weight"] = tuple(graph[u][v]["weight"][i] for i in permutation)
    return new


def weighted_isomorphism(first, second):
    match = nx.isomorphism.GraphMatcher(
        first, second, edge_match=lambda a, b: a["weight"] == b["weight"]
    )
    if match.is_isomorphic():
        return dict(match.mapping)
    return None


def independent_sets(graph, size):
    return [
        nodes for nodes in combinations(sorted(graph), size)
        if all(not graph.has_edge(u, v) for u, v in combinations(nodes, 2))
    ]


def independent_reduction(graph, removed, assignments):
    """Numeric specialization of the exact simultaneous symbolic family."""
    reduced = nx.Graph()
    reduced.add_nodes_from(v for v in graph if v not in removed)
    r = sum(assignments[0])
    for u, v in graph.edges:
        if u not in removed and v not in removed:
            reduced.add_edge(u, v, weight=r)
    for node, triple in zip(removed, assignments):
        a, b, c, d = sorted(graph.neighbors(node))
        for weight, matching in zip(triple, (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c)))):
            for u, v in matching:
                old = reduced.get_edge_data(u, v, {}).get("weight", 0)
                reduced.add_edge(u, v, weight=old + weight)
    return reduced


def graph_signature(graph):
    return (
        tuple(sorted(d for v, d in graph.degree())),
        tuple(sorted(data["weight"] for u, v, data in graph.edges(data=True))),
    )


def simultaneous_search(graphs, size):
    base = ((5, 13, 83), (17, 29, 55), (7, 31, 63), (11, 37, 53))[:size]
    assignment_list = list(product(*(tuple(permutations(t)) for t in base)))
    result = {}
    for first_label, second_label in ((30, 36), (31, 35)):
        first_sets = independent_sets(graphs[first_label], size)
        second_sets = independent_sets(graphs[second_label], size)
        target = {}
        for nodes in first_sets:
            graph = independent_reduction(graphs[first_label], nodes, base)
            target.setdefault(graph_signature(graph), []).append((nodes, graph))
        hits = []
        candidates = 0
        for nodes in second_sets:
            for group_order in permutations(range(size)):
                for assignments in assignment_list:
                    reordered = tuple(assignments[i] for i in group_order)
                    second = independent_reduction(graphs[second_label], nodes, reordered)
                    for first_nodes, first in target.get(graph_signature(second), []):
                        candidates += 1
                        mapping = weighted_isomorphism(first, second)
                        if mapping:
                            hits.append({
                                "removed": [first_nodes, nodes],
                                "assignments": reordered,
                                "mapping": mapping,
                                "status": "candidate specialization; symbolic certification required",
                            })
        result[f"{first_label}-{second_label}"] = {
            "removed_count": size,
            "independent_set_count": [len(first_sets), len(second_sets)],
            "specialization_isomorphism": hits,
            "edge_signature_candidate_count": candidates,
        }
    return result


def main():
    graphs = load_graphs()
    reductions = {
        label: {v: first_reduction(graph, v) for v in graph}
        for label, graph in graphs.items()
    }
    hits = []
    for first_label, second_label in ((30, 36), (31, 35)):
        for first_vertex, first in reductions[first_label].items():
            for second_vertex, second in reductions[second_label].items():
                for permutation in permutations(range(3)):
                    mapping = weighted_isomorphism(first, permuted(second, permutation))
                    if mapping:
                        hits.append({
                            "pair": [first_label, second_label],
                            "removed": [first_vertex, second_vertex],
                            "parameter_permutation": permutation,
                            "vertex_mapping": mapping,
                        })
    report = {
        "meaning": "Symbolic first-step Martin reductions, not finite sequence checks",
        "pairs": [[30, 36], [31, 35]],
        "all_vertex_parameter_isomorphism": hits,
        "degree_vector": [4, 4, 4],
        "source": str(SOURCE.relative_to(WORK)),
        "independent_set_count": {
            str(label): {str(size): len(independent_sets(graph, size)) for size in range(1, 6)}
            for label, graph in graphs.items()
        },
    }
    report["simultaneous_independent_reduction"] = {
        str(size): simultaneous_search(graphs, size) for size in (2, 3)
    }
    for label in reductions:
        for removed, graph in reductions[label].items():
            for vertex in graph:
                degree = tuple(sum(graph[vertex][u]["weight"][i] for u in graph[vertex]) for i in range(3))
                assert degree == (4, 4, 4), (label, removed, vertex, degree)
    (WORK / "exceptional-pair.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
