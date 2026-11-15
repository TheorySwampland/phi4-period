"""Exact necessary test for the trilinear diagonal certificate.

Run with uv run --with networkx --with numpy <this-file>.
The test specializes every remaining edge variable to one. A mismatch excludes
a coefficient-invariant match under edge relabeling; a match is only a candidate.
"""

from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import time

import networkx as nx
import numpy as np

from exceptional_pair import load_graphs


WORK = Path(__file__).resolve().parent


def tree_masks(graph, edges):
    nodes = sorted(graph)
    indices = {node: i for i, node in enumerate(nodes)}
    encoded = [(indices[a], indices[b]) for a, b in edges]
    masks = []
    for choice in combinations(range(len(edges)), len(nodes) - 1):
        parent = list(range(len(nodes)))
        valid = True
        for edge in choice:
            a, b = encoded[edge]
            while a != parent[a]:
                a = parent[a]
            while b != parent[b]:
                b = parent[b]
            if a == b:
                valid = False
                break
            parent[a] = b
        if valid:
            masks.append(sum(1 << edge for edge in choice))
    return np.asarray(masks, dtype=np.uint32)


def distinct_decompletions(graph):
    result = []
    for vertex in sorted(graph):
        h = graph.copy()
        h.remove_node(vertex)
        if not any(nx.is_isomorphic(h, previous) for _, previous in result):
            result.append((vertex, h))
    return result


def candidates(graph):
    result = defaultdict(list)
    summaries = []
    for removed, h in distinct_decompletions(graph):
        edges = sorted(tuple(sorted(edge)) for edge in h.edges())
        trees = tree_masks(h, edges)
        indicators = [(trees >> edge) & 1 for edge in range(len(edges))]
        count = 0
        for chosen in combinations(range(len(edges)), 3):
            i, j, k = chosen
            patterns = indicators[i] + 2 * indicators[j] + 4 * indicators[k]
            # Psi uses the complement of a spanning tree.
            coeff = [int(x) for x in np.bincount(patterns, minlength=8)[::-1]]
            antipodal = [coeff[v] * coeff[7 - v] for v in range(4)]
            parity_sum = (
                coeff[0] * coeff[3] * coeff[5] * coeff[6]
                + coeff[1] * coeff[2] * coeff[4] * coeff[7]
            )
            e1 = sum(antipodal)
            e2 = sum(antipodal[a] * antipodal[b]
                     for a in range(4) for b in range(a + 1, 4))
            if e1 * e1 - 4 * e2 + 4 * parity_sum:
                raise ValueError("Graph principal-minor identity failed")
            fingerprint = tuple(sorted(antipodal))
            result[fingerprint].append({
                "decompletion_vertex": removed,
                "selected_edges": [edges[index] for index in chosen],
                "coefficient_count": coeff,
            })
            count += 1
        summaries.append({
            "decompletion_vertex": removed,
            "edge_count": len(edges),
            "spanning_tree_count": len(trees),
            "triple_count": count,
        })
    return result, summaries


def main():
    started = time.monotonic()
    graphs = load_graphs()
    data = {}
    summary = {}
    for label, graph in graphs.items():
        data[label], summary[label] = candidates(graph)
        print(label, "distinct decompletions", len(summary[label]), flush=True)
    pair_result = []
    for left, right in ((30, 36), (31, 35)):
        overlap = sorted(set(data[left]) & set(data[right]))
        pair_result.append({
            "pair": [left, right],
            "common_fingerprint_count": len(overlap),
            "candidate_pair_count": sum(
                len(data[left][key]) * len(data[right][key]) for key in overlap
            ),
            "candidate": [
                {"fingerprint": key, "left": data[left][key], "right": data[right][key]}
                for key in overlap
            ],
        })
    output = {
        "purpose": "Necessary all-parameter trilinear certificate test at unit background",
        "source": "source/periods-1603.04289v2.txt",
        "graph_hyperdeterminant_checks": sum(
            item["triple_count"] for items in summary.values() for item in items
        ),
        "decompletion": summary,
        "pair_result": pair_result,
        "elapsed_seconds": time.monotonic() - started,
    }
    (WORK / "three-edge-probe.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps([
        {key: value for key, value in row.items() if key != "candidate"}
        for row in pair_result
    ], indent=2))


if __name__ == "__main__":
    main()
