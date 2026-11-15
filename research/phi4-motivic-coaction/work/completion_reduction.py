"""Reduce the existing completion census at three-vertex separators.

Run: uv run --no-project --with networkx==3.7 python <script>
Canonical period implications use position-space-route.md and product-route.md.
"""

import itertools
import json
from pathlib import Path

import networkx as nx


def decode(encoded):
    return nx.from_graph6_bytes(encoded.encode("ascii"))


def main():
    directory = Path(__file__).parent
    source = json.loads((directory / "graph-enumeration.json").read_text())
    completion = {
        row["loop"]: [(item["graph6"], decode(item["graph6"])) for item in row["completion_class"]]
        for row in source["loop"]
    }
    output = {
        "scope": "Exact graph classification; canonical interpretation depends on the recorded completion and two-sum arguments",
        "source": "graph-enumeration.json",
        "networkx": nx.__version__,
        "loop": [],
    }
    for loop, classes in completion.items():
        records = []
        for key, graph in classes:
            factorization = None
            for separator in itertools.combinations(sorted(graph), 3):
                rest = graph.copy()
                rest.remove_nodes_from(separator)
                component = sorted(nx.connected_components(rest), key=lambda nodes: sorted(nodes))
                if len(component) == 1:
                    continue
                assert len(component) == 2
                assert graph.subgraph(separator).number_of_edges() == 0
                infinity, a, b = separator
                factors = []
                for nodes in component:
                    child = graph.subgraph(nodes | {a, b}).copy()
                    child.add_edge(a, b)
                    child_loop = child.number_of_edges() - child.number_of_nodes() + 1
                    assert child.number_of_edges() == 2 * child_loop
                    tri = [v for v, degree in child.degree if degree == 3]
                    assert len(tri) == 4 and all(degree in (3, 4) for _, degree in child.degree)
                    completed_child = child.copy()
                    new_vertex = max(child) + 1
                    completed_child.add_edges_from((new_vertex, vertex) for vertex in tri)
                    matching = [k for k, candidate in completion[child_loop] if nx.is_isomorphic(completed_child, candidate)]
                    assert len(matching) == 1
                    factors.append({
                        "loop": child_loop,
                        "completion_graph6": matching[0],
                        "decompletion_edge": sorted([min(u, v), max(u, v)] for u, v in child.edges),
                    })
                assert sum(factor["loop"] for factor in factors) - 1 == loop
                factorization = {"separator": list(separator), "deleted_vertex": infinity, "factor": factors}
                break
            records.append({"completion_graph6": key, "factorization": factorization})
        reducible = sum(item["factorization"] is not None for item in records)
        output["loop"].append({
            "loop": loop,
            "completion_count": len(records),
            "product_count": reducible,
            "no_three_vertex_separator_count": len(records) - reducible,
            "completion": records,
        })
        print(f"h={loop}: completion={len(records)}, product={reducible}, no 3-separator={len(records)-reducible}")
    destination = directory / "completion-reduction.json"
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
