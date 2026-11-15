"""Generic support cuts for exceptional symbolic transition cores.

Run with uv run --with networkx <this-file>.
All transition triples are specialized to (1,1,1) solely to obtain the
support valid when all parameters are positive; no Martin term is computed.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import networkx as nx

from exceptional_pair import independent_reduction, independent_sets, load_graphs


WORK = Path(__file__).resolve().parent


def separator(graph, size):
    out = []
    for boundary in combinations(sorted(graph), size):
        remain = graph.subgraph(set(graph) - set(boundary))
        components = sorted(
            (sorted(component) for component in nx.connected_components(remain)),
            key=lambda component: (len(component), component),
        )
        if len(components) > 1:
            out.append({
                "boundary": boundary,
                "component": components,
                "component_size": [len(component) for component in components],
            })
    return out


def edge_forms(graph, removed):
    """Canonical coordinates (r,a_1,b_1,...), with c_i=r-a_i-b_i."""
    width = 1 + 2 * len(removed)
    forms = {}
    for first, second in graph.edges:
        if first not in removed and second not in removed:
            forms[tuple(sorted((first, second)))] = [1] + [0] * (width - 1)
    for index, vertex in enumerate(removed):
        first, second, third, fourth = sorted(graph[vertex])
        matchings = (
            ((first, second), (third, fourth)),
            ((first, third), (second, fourth)),
            ((first, fourth), (second, third)),
        )
        vectors = [[0] * width for _ in range(3)]
        vectors[0][1 + 2 * index] = 1
        vectors[1][2 + 2 * index] = 1
        vectors[2][0] = 1
        vectors[2][1 + 2 * index] = -1
        vectors[2][2 + 2 * index] = -1
        for matching, vector in zip(matchings, vectors):
            for edge in matching:
                edge = tuple(sorted(edge))
                before = forms.setdefault(edge, [0] * width)
                forms[edge] = [left + right for left, right in zip(before, vector)]
    return forms


def constant_edge_cuts(graph, removed):
    vertices = sorted(set(graph) - set(removed))
    forms = edge_forms(graph, removed)
    result = []
    for size in range(2, len(vertices) - 1):
        for side in combinations(vertices, size):
            if vertices[0] not in side:
                continue
            side_set = set(side)
            weight = [0] * (1 + 2 * len(removed))
            for (first, second), form in forms.items():
                if (first in side_set) != (second in side_set):
                    weight = [left + right for left, right in zip(weight, form)]
            if not any(weight[1:]):
                result.append({"side": side, "multiple_of_r": weight[0]})
    return result


def main():
    graphs = load_graphs()
    records = []
    summaries = {}
    for label, graph in graphs.items():
        summaries[str(label)] = {}
        for count in (1, 2, 3):
            subset_records = []
            for removed in independent_sets(graph, count):
                core = independent_reduction(graph, removed, ((1, 1, 1),) * count)
                cuts3 = separator(core, 3)
                cuts4 = separator(core, 4)
                for cut in cuts4:
                    isolated = [
                        component[0] for component in cut["component"]
                        if len(component) == 1
                    ]
                    cut["isolated_vertex_untouched"] = {
                        str(vertex): not bool(set(graph[vertex]) & set(removed))
                        for vertex in isolated
                    }
                planar_decompletion = [
                    vertex for vertex in sorted(core)
                    if nx.check_planarity(core.subgraph(set(core) - {vertex}))[0]
                ]
                record = {
                    "label": label,
                    "removed": removed,
                    "support_degree": sorted(dict(core.degree()).values()),
                    "support_edge_count": core.number_of_edges(),
                    "three_cut": cuts3,
                    "four_cut": cuts4,
                    "planar_decompletion": planar_decompletion,
                    "constant_nontrivial_edge_cut": constant_edge_cuts(graph, removed),
                }
                records.append(record)
                subset_records.append(record)
            summaries[str(label)][str(count)] = {
                "core_count": len(subset_records),
                "with_three_cut": sum(bool(row["three_cut"]) for row in subset_records),
                "three_cut_total": sum(len(row["three_cut"]) for row in subset_records),
                "with_four_cut": sum(bool(row["four_cut"]) for row in subset_records),
                "four_cut_total": sum(len(row["four_cut"]) for row in subset_records),
                "four_cut_component_patterns": dict(Counter(
                    ",".join(map(str, cut["component_size"]))
                    for row in subset_records for cut in row["four_cut"]
                )),
                "with_planar_decompletion": sum(bool(row["planar_decompletion"]) for row in subset_records),
                "planar_decompletion_total": sum(len(row["planar_decompletion"]) for row in subset_records),
                "all_four_cuts_isolate_one_untouched_vertex": all(
                    len(cut["component"]) == 2
                    and cut["component_size"][0] == 1
                    and all(cut["isolated_vertex_untouched"].values())
                    for row in subset_records for cut in row["four_cut"]
                ),
                "identically_four_r_nontrivial_edge_cut": sum(
                    cut["multiple_of_r"] == 4
                    for row in subset_records
                    for cut in row["constant_nontrivial_edge_cut"]
                ),
                "constant_edge_cut_multiple": sorted({
                    cut["multiple_of_r"]
                    for row in subset_records
                    for cut in row["constant_nontrivial_edge_cut"]
                }),
            }
    report = {
        "meaning": "Exact generic-support census; not a Martin sequence prefix",
        "positive_parameter_scope": "Every a_u,b_u,c_u>0; common r=a_u+b_u+c_u",
        "source": "source/periods-1603.04289v2.txt",
        "summary": summaries,
        "core": records,
    }
    (WORK / "weighted-core-cut.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
