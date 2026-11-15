# /// script
# requires-python = ">=3.11"
# dependencies = ["networkx"]
# ///
"""Exact rooted-dual and bounded exterior certificates for the N22 fishnet patch."""

import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re

import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher, categorical_node_match


WORK = Path(__file__).resolve().parent
BOUNDARY = (2, 5, 6, 8)  # a,b,c,d
A_EDGES = [
    (1, 2), (1, 5), (1, 3), (1, 8), (3, 4), (3, 7), (3, 8),
    (4, 2), (4, 6), (4, 8), (7, 6), (7, 5), (7, 2),
]
B_EDGES = [
    (10, 11), (11, 12), (12, 13), (13, 10),
    (2, 10), (2, 11), (5, 11), (5, 12),
    (8, 12), (8, 13), (6, 13), (6, 10),
]


def rooted_dual():
    core = nx.Graph(A_EDGES)
    core.remove_node(2)
    augmented = core.copy()
    augmented.add_edges_from([(5, 6), (6, 8), (8, 5)])
    planar, embedding = nx.check_planarity(augmented)
    assert planar
    visited, faces, dart = set(), [], {}
    for first, second in embedding.edges():
        if (first, second) not in visited:
            face = embedding.traverse_face(first, second, visited)
            index = len(faces)
            faces.append(face)
            for position, vertex in enumerate(face):
                dart[(vertex, face[(position + 1) % len(face)])] = index
    outer = next(i for i, face in enumerate(faces) if len(face) == 3 and set(face) == {5, 6, 8})
    dual = nx.Graph()
    dual.add_nodes_from(i for i in range(len(faces)) if i != outer)
    for first, second in core.edges():
        dual.add_edge(dart[(first, second)], dart[(second, first)])
    boundary_faces = {}
    for label, edge in [(5, (6, 8)), (6, (5, 8)), (8, (5, 6))]:
        adjacent = {dart[edge], dart[edge[::-1]]} - {outer}
        assert len(adjacent) == 1
        boundary_faces[adjacent.pop()] = label
    for vertex in dual:
        dual.nodes[vertex]["boundary"] = boundary_faces.get(vertex, 0)
    target = nx.Graph(B_EDGES)
    target.remove_node(2)
    for vertex in target:
        target.nodes[vertex]["boundary"] = vertex if vertex in (5, 6, 8) else 0
    matcher = GraphMatcher(dual, target, node_match=categorical_node_match("boundary", 0))
    assert matcher.is_isomorphic()
    edge_map = []
    for first, second in core.edges():
        target_edge = sorted([matcher.mapping[dart[(first, second)]], matcher.mapping[dart[(second, first)]]])
        edge_map.append({"source": sorted([first, second]), "dual_target": target_edge})
    return {
        "decompletion_vertex": 2,
        "faces": faces,
        "deleted_outer_face": outer,
        "dual_boundary_face": boundary_faces,
        "rooted_dual_isomorphism": matcher.mapping,
        "edge_bijection": edge_map,
        "source_core_edges": sorted(sorted(e) for e in core.edges()),
        "target_core_edges": sorted(sorted(e) for e in target.edges()),
    }


def catalogue():
    result = {}
    path = WORK / "source" / "periods-1603.04289v2.txt"
    for line in path.read_text().splitlines():
        match = re.match(r"Period\[([678]),(\d+)\]:=", line)
        if match:
            edges = [tuple(map(int, edge)) for edge in re.findall(r"\{(\d+), (\d+)\}", line.split("],", 1)[0])]
            result[tuple(map(int, match.groups()))] = nx.Graph(edges)
    return result


def identify(graph, census):
    answer = []
    for label, target in census.items():
        matcher = GraphMatcher(graph, target)
        if matcher.is_isomorphic():
            answer.append({"label": list(label), "isomorphism": matcher.mapping})
    assert len(answer) == 1
    return answer[0]


def min_nontrivial_cut(graph):
    cuts = []
    for count in range(2, len(graph) // 2 + 1):
        for chosen in combinations(graph, count):
            chosen = set(chosen)
            cuts.append(sum((first in chosen) != (second in chosen) for first, second in graph.edges()))
    return min(cuts)


def main():
    A = nx.Graph(A_EDGES)
    Bprime = nx.Graph(B_EDGES + [(2, 8)])
    assert {v: A.degree(v) for v in BOUNDARY} == {2: 3, 5: 2, 6: 2, 8: 3}
    assert {v: Bprime.degree(v) for v in BOUNDARY} == {2: 3, 5: 2, 6: 2, 8: 3}
    census = catalogue()
    exteriors = [
        ("zero_first", [(5, 6), (2, 5), (6, 8)]),
        ("zero_second", [(5, 6), (2, 6), (5, 8)]),
        ("one", [(20, v) for v in BOUNDARY] + [(5, 6)]),
        ("two", [(20, 21), (20, 2), (20, 5), (20, 6), (21, 8), (21, 5), (21, 6)]),
    ]
    report = {
        "status": "Exact graph certificates; local integral equality follows from the stated planar-duality theorem",
        "source": [
            "https://arxiv.org/abs/2511.21493v1",
            "https://arxiv.org/html/2105.05015v3#S9.SS2",
        ],
        "boundary": {"a": 2, "b": 5, "c": 6, "d": 8},
        "A_edges": A_EDGES,
        "B_fishnet_edges": B_EDGES,
        "Bprime_extra_boundary_edge": [2, 8],
        "rooted_dual": rooted_dual(),
        "closure": [],
    }
    all_labels = set()
    for name, added in exteriors:
        first, second = A.copy(), Bprime.copy()
        first.add_edges_from(added)
        second.add_edges_from(added)
        assert all(degree == 4 for _, degree in first.degree())
        assert all(degree == 4 for _, degree in second.degree())
        first_cut, second_cut = min_nontrivial_cut(first), min_nontrivial_cut(second)
        assert first_cut >= 6 and second_cut >= 6
        first_match, second_match = identify(first, census), identify(second, census)
        all_labels.add(tuple(first_match["label"]))
        all_labels.add(tuple(second_match["label"]))
        report["closure"].append({
            "exterior": name, "added_edges": added,
            "minimum_nontrivial_cut": [first_cut, second_cut],
            "A_census_match": first_match, "Bprime_census_match": second_match,
            "isomorphic": nx.is_isomorphic(first, second),
        })
    martin_file = WORK / "source" / "martin4-2304.05299v2.txt.gz"
    martin = gzip.decompress(martin_file.read_bytes()).decode()
    prefix = {}
    for loops, index in sorted(all_labels):
        prefix[f"P{loops},{index}"] = {}
        for power in (1, 2):
            match = re.search(rf"Martin{power}\[{loops},{index}\]:=([^;]+);", martin)
            assert match
            prefix[f"P{loops},{index}"][f"M{power}"] = match[1]
    report["published_Martin_prefix"] = {
        "source_file": str(martin_file.relative_to(WORK)),
        "source_sha256": sha256(martin_file.read_bytes()).hexdigest(),
        "literal_values": prefix,
    }
    output = WORK / "fourier-fishnet-patch.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "rooted_dual": True,
        "closure": [
            [record["exterior"], record["A_census_match"]["label"], record["Bprime_census_match"]["label"]]
            for record in report["closure"]
        ],
        "published_Martin_prefix": prefix,
    }, indent=2))


if __name__ == "__main__":
    main()
