"""Enumerate primitive phi4 graphs, retaining distinct decompletions.

Run with:
    uv run --no-project --with networkx==3.7 <script> [--max-loop 8]

Requires nauty's geng and labelg on PATH. The cut criterion is proved in
graph-route.md. No numerical or motivic period identities are assumed.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import shutil
import subprocess

import networkx as nx


def graph6(graph: nx.Graph) -> str:
    return nx.to_graph6_bytes(graph, header=False).decode("ascii").strip()


def minimum_nontrivial_cut(graph: nx.Graph, infinity: int) -> int:
    """Inspect exactly one side of each cut, choosing the side without infinity."""
    vertices = sorted(set(graph) - {infinity})
    minimum = graph.number_of_edges()
    for size in range(2, len(vertices)):
        for subset_tuple in itertools.combinations(vertices, size):
            subset = set(subset_tuple)
            cut = sum(1 for u, v in graph.edges if (u in subset) != (v in subset))
            minimum = min(minimum, cut)
    return minimum


def is_primitive(graph: nx.Graph) -> bool:
    if graph.number_of_edges() != 2 * graph.number_of_nodes() - 2:
        return False
    if not nx.is_connected(graph) or any(degree not in (3, 4) for _, degree in graph.degree):
        return False
    trivalent = [v for v, degree in graph.degree if degree == 3]
    if len(trivalent) != 4:
        return False
    completion = graph.copy()
    infinity = max(graph) + 1
    completion.add_edges_from((v, infinity) for v in trivalent)
    return minimum_nontrivial_cut(completion, infinity) >= 6


def reduction(graph: nx.Graph) -> dict:
    """Choose a rigidity-circuit reduction, keeping the original vertex labels."""
    if graph.number_of_nodes() == 4:
        return {"kind": "K4"}
    for a, b in itertools.combinations(graph, 2):
        deleted = graph.copy()
        deleted.remove_nodes_from((a, b))
        components = list(nx.connected_components(deleted))
        if len(components) > 1:
            assert len(components) == 2 and not graph.has_edge(a, b)
            children = []
            for component in components:
                child = graph.subgraph(component | {a, b}).copy()
                child.add_edge(a, b)
                assert is_primitive(child)
                children.append(graph6(child))
            return {"kind": "2-sum", "separator": [a, b], "child_graph6": children}
    admissible = []
    for vertex, degree in graph.degree:
        if degree != 3:
            continue
        for a, b in itertools.combinations(sorted(graph[vertex]), 2):
            if graph.has_edge(a, b):
                continue
            child = graph.copy()
            child.remove_node(vertex)
            child.add_edge(a, b)
            if is_primitive(child):
                admissible.append({"vertex": vertex, "new_edge": [a, b], "child_graph6": graph6(child)})
    assert admissible, "Berg–Jordán guarantees an admissible reduction for this 3-connected circuit"
    chosen = admissible[0]
    return {
        "kind": "inverse Henneberg II",
        "vertex": chosen["vertex"],
        "new_edge": chosen["new_edge"],
        "child_graph6": [chosen["child_graph6"]],
        "admissible_split_count": len(admissible),
        "admissible_vertex_count": len({entry["vertex"] for entry in admissible}),
    }


def enumerate_loop(loop: int, geng: str, labelg: str) -> dict:
    order = loop + 1
    edges = 2 * loop
    command = [geng, "-q", "-c", "-d3", "-D4", "-l", str(order), f"{edges}:{edges}"]
    generated = subprocess.run(command, check=True, capture_output=True, text=True)
    records = []
    candidates = generated.stdout.splitlines()
    for encoded in candidates:
        graph = nx.from_graph6_bytes(encoded.encode("ascii"))
        trivalent = [v for v, degree in graph.degree if degree == 3]
        assert len(trivalent) == 4
        completion = graph.copy()
        completion.add_edges_from((v, order) for v in trivalent)
        minimum_cut = minimum_nontrivial_cut(completion, order)
        if minimum_cut < 6:
            continue
        records.append({
            "graph6": encoded,
            "edge": sorted([min(u, v), max(u, v)] for u, v in graph.edges),
            "trivalent_vertex": trivalent,
            "completion_graph6": graph6(completion),
            "completion_minimum_nontrivial_cut": minimum_cut,
            "reduction": reduction(graph),
        })
    if records:
        canonicalized = subprocess.run(
            [labelg, "-q"],
            input="".join(record["completion_graph6"] + "\n" for record in records),
            check=True, capture_output=True, text=True,
        ).stdout.splitlines()
        assert len(canonicalized) == len(records)
        for record, encoded in zip(records, canonicalized, strict=True):
            record["completion_graph6"] = encoded
        children = [
            child for record in records for child in record["reduction"].get("child_graph6", [])
        ]
        if children:
            canonical_children = iter(subprocess.run(
                [labelg, "-q"], input="".join(child + "\n" for child in children),
                check=True, capture_output=True, text=True,
            ).stdout.splitlines())
            for record in records:
                if "child_graph6" in record["reduction"]:
                    record["reduction"]["child_graph6"] = [
                        next(canonical_children) for _ in record["reduction"]["child_graph6"]
                    ]
    completion_classes = {}
    for record in records:
        completion_classes.setdefault(record["completion_graph6"], []).append(record["graph6"])
    return {
        "loop": loop,
        "vertex_count": order,
        "edge_count": edges,
        "candidate_count": len(candidates),
        "primitive_count": len(records),
        "completion_class_count": len(completion_classes),
        "graph": records,
        "completion_class": [
            {"graph6": encoded, "decompletion_graph6": sorted(decompletion)}
            for encoded, decompletion in sorted(completion_classes.items())
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-loop", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("graph-enumeration.json"))
    args = parser.parse_args()
    if args.max_loop < 3:
        parser.error("--max-loop must be at least 3")
    geng = shutil.which("geng")
    labelg = shutil.which("labelg")
    if geng is None or labelg is None:
        parser.error("geng and labelg must be available on PATH")
    result = {
        "scope": "Connected primitive phi4 graphs up to graph isomorphism, including all decompletions separately",
        "period_identity_assumed": False,
        "criterion": "Completion is simple 4-regular and every nontrivial edge cut has size at least 6",
        "provenance": {"geng": geng, "labelg": labelg, "networkx": nx.__version__},
        "exceptional_loop": [
            {"loop": 1, "primitive_count": 1, "graph": [{"edge": [[0, 1], [0, 1]], "name": "two-edge bubble"}]},
            {"loop": 2, "primitive_count": 0, "graph": []},
        ],
        "loop": [enumerate_loop(loop, geng, labelg) for loop in range(3, args.max_loop + 1)],
    }
    all_graphs = {record["graph6"] for entry in result["loop"] for record in entry["graph"]}
    for entry in result["loop"]:
        for record in entry["graph"]:
            assert set(record["reduction"].get("child_graph6", [])).issubset(all_graphs)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    for entry in result["loop"]:
        print(f"h={entry['loop']}: candidate={entry['candidate_count']}, primitive={entry['primitive_count']}, completion={entry['completion_class_count']}")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
