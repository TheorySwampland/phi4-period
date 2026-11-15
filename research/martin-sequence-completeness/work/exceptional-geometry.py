"""Exact small-graph geometry for the two exceptional eight-loop pairs.

Run with:
    uv run --with networkx==3.7 research/martin-sequence-completeness/work/exceptional-geometry.py

No higher Martin-sequence prefix is computed. The final local-move obstruction
uses only an exact count of complementary spanning-tree pairs.
"""

from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import re

import networkx as nx


WORK = Path(__file__).resolve().parent


def edges(graph):
    return tuple(sorted(tuple(sorted(edge)) for edge in graph.edges))


def key(graph):
    # Cheap isomorphism invariant used only as a filter. Every matching hash
    # is followed by exact GraphMatcher isomorphism enumeration.
    degree = tuple(sorted(dict(graph.degree).values()))
    triangle = tuple(sorted(nx.triangles(graph).values()))
    return graph.number_of_nodes(), graph.number_of_edges(), degree, triangle


def load_graph(label, text):
    match = re.search(rf"Period\[8,{label}\]:=\[\[(.*?)\]", text)
    return nx.Graph(
        tuple(map(int, edge))
        for edge in re.findall(r"\{(\d+), (\d+)\}", match.group(1))
    )


def switch_witness(first, second, removed_count):
    bucket = defaultdict(list)
    for removed in combinations(edges(second), removed_count):
        core = second.copy()
        core.remove_edges_from(removed)
        bucket[key(core)].append((removed, core))
    witness = {}
    map_count = 0
    for removed in combinations(edges(first), removed_count):
        core = first.copy()
        core.remove_edges_from(removed)
        for removed_other, core_other in bucket.get(key(core), []):
            matcher = nx.isomorphism.GraphMatcher(core, core_other)
            for mapping in matcher.isomorphisms_iter():
                inverse = {value: vertex for vertex, value in mapping.items()}
                added = tuple(sorted(
                    tuple(sorted((inverse[a], inverse[b])))
                    for a, b in removed_other
                ))
                if set(removed) & set(added):
                    continue
                map_count += 1
                switch = removed, added
                if switch in witness:
                    continue
                boundary = sorted({v for e in removed for v in e})
                interior = sorted(set(first) - set(boundary))
                planar_deletion = []
                cofacial_deletion = []
                for vertex in interior:
                    decompletion = core.copy()
                    decompletion.remove_node(vertex)
                    if nx.check_planarity(decompletion)[0]:
                        planar_deletion.append(vertex)
                    # A cofacial boundary embedding exists exactly when
                    # an apex adjacent to the whole boundary preserves planarity.
                    apex = max(first) + 1
                    decompletion.add_edges_from((apex, v) for v in boundary)
                    if nx.check_planarity(decompletion)[0]:
                        cofacial_deletion.append(vertex)
                witness[switch] = {
                    "remove": removed,
                    "add": added,
                    "isomorphism_to_target": dict(sorted(mapping.items())),
                    "boundary": boundary,
                    "interior": interior,
                    "interior_edge": edges(core.subgraph(interior)),
                    "core_planar": nx.check_planarity(core)[0],
                    "planar_core_deletion_at_interior": planar_deletion,
                    "cofacial_core_deletion_at_interior": cofacial_deletion,
                }
    return {"mapping_count": map_count, "witness": list(witness.values())}


def induced_deletion(first, second, count):
    bucket = defaultdict(list)
    for deleted in combinations(sorted(second), count):
        core = second.copy()
        core.remove_nodes_from(deleted)
        bucket[key(core)].append((deleted, core))
    count_pair = 0
    example = None
    for deleted in combinations(sorted(first), count):
        core = first.copy()
        core.remove_nodes_from(deleted)
        for deleted_other, core_other in bucket.get(key(core), []):
            matcher = nx.isomorphism.GraphMatcher(core, core_other)
            if matcher.is_isomorphic():
                count_pair += 1
                if example is None:
                    example = {
                        "delete_source": deleted,
                        "delete_target": deleted_other,
                        "isomorphism": dict(sorted(matcher.mapping.items())),
                    }
    return {"subset_pair_count": count_pair, "example": example}


def nontrivial_cut(graph, count):
    result = []
    for deleted in combinations(sorted(graph), count):
        core = graph.copy()
        core.remove_nodes_from(deleted)
        component = sorted(sorted(c) for c in nx.connected_components(core))
        if len(component) > 1 and min(map(len, component)) >= 2:
            result.append({"cut": deleted, "component": component})
    return result


def primitive(graph):
    if set(dict(graph.degree).values()) != {4}:
        return False
    for size in range(1, len(graph) // 2 + 1):
        for subset in combinations(sorted(graph), size):
            subset = set(subset)
            boundary = sum((a in subset) != (b in subset) for a, b in graph.edges)
            if boundary < 4 or (boundary == 4 and size > 1):
                return False
    return True


def martin_first(graph):
    decompletion = graph.copy()
    decompletion.remove_node(max(graph))
    edge_list = edges(decompletion)
    rank = len(decompletion) - 1
    ordered_count = 0
    for subset in combinations(range(len(edge_list)), rank):
        subset = set(subset)
        trees = []
        for chosen in (subset, set(range(len(edge_list))) - subset):
            tree = nx.Graph()
            tree.add_nodes_from(decompletion)
            tree.add_edges_from(edge_list[index] for index in chosen)
            trees.append(tree)
        ordered_count += all(nx.is_tree(tree) for tree in trees)
    assert ordered_count % 2 == 0
    return ordered_count // 2


def main():
    text = (WORK / "source/periods-1603.04289v2.txt").read_text()
    graphs = {label: load_graph(label, text) for label in (30, 31, 35, 36)}
    result = {
        "networkx_version": nx.__version__,
        "source": "source/periods-1603.04289v2.txt",
        "graph": {},
        "pair": {},
    }
    for label, graph in graphs.items():
        result["graph"][str(label)] = {
            "edge": edges(graph),
            "automorphism_count": sum(
                1 for _ in nx.isomorphism.GraphMatcher(graph, graph).isomorphisms_iter()
            ),
            "triangle_count": sum(nx.triangles(graph).values()) // 3,
            "nontrivial_four_cut": nontrivial_cut(graph, 4),
        }
    for first_label, second_label in ((30, 36), (31, 35)):
        first, second = graphs[first_label], graphs[second_label]
        result["pair"][f"{first_label},{second_label}"] = {
            "two_edge_replacement": switch_witness(first, second, 2),
            "three_edge_replacement": switch_witness(first, second, 3),
            "induced_deletion": {
                str(count): induced_deletion(first, second, count)
                for count in (1, 2, 3)
            },
        }
    graph = nx.Graph()
    graph.add_nodes_from(range(8))
    graph.add_edges_from((i, (i + step) % 8) for i in range(8) for step in (1, 2))
    changed = graph.copy()
    removed, added = ((0, 1), (0, 6), (3, 4)), ((1, 6), (0, 3), (0, 4))
    changed.remove_edges_from(removed)
    changed.add_edges_from(added)
    result["five_vertex_move_obstruction"] = {
        "source": "C8(1,2)",
        "remove": removed,
        "add": added,
        "source_primitive": primitive(graph),
        "target_primitive": primitive(changed),
        "source_M1": martin_first(graph),
        "target_M1": martin_first(changed),
        "target_edge": edges(changed),
    }
    (WORK / "exceptional-geometry.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "pair_summary": {
            pair: {
                "two_edge_witness": len(data["two_edge_replacement"]["witness"]),
                "three_edge_witness": len(data["three_edge_replacement"]["witness"]),
                "three_edge_min_boundary": min(
                    len(item["boundary"])
                    for item in data["three_edge_replacement"]["witness"]
                ),
                "common_induced_vertex_max": 10 - min(
                    int(k) for k, v in data["induced_deletion"].items()
                    if v["subset_pair_count"]
                ),
            }
            for pair, data in result["pair"].items()
        },
        "move_obstruction": result["five_vertex_move_obstruction"],
    }, indent=2))


if __name__ == "__main__":
    main()
