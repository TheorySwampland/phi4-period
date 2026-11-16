"""Exact common-good-unit-corner geometry for all G31/G35 double cores."""

from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction
import gzip
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base
from double_transition_extension import determinant, matrix_rank, parameter_frames

WORK = Path(__file__).resolve().parent
CORNERS = base.CORNERS


def bit_string(mask):
    return "".join("1" if mask >> i & 1 else "0" for i in range(9))


def cells(mask):
    return [[i//3, i%3] for i in range(9) if mask >> i & 1]


def corner_minimum_cut(graph, corner):
    nodes = sorted(graph)
    positions = {u: i for i, u in enumerate(nodes)}
    edges = [
        (1 << positions[u], 1 << positions[v], sum(x*y for x, y in zip(data["weight"], corner)))
        for u, v, data in graph.edges(data=True)
    ]
    assert all(value >= 0 for u, v, value in edges)
    assert sum(value for u, v, value in edges) == 2*len(nodes)
    for node in nodes:
        assert sum(sum(x*y for x, y in zip(graph[node][v]["weight"], corner)) for v in graph[node]) == 4
    minimum = None
    witness = None
    for subset in range(1, (1 << len(nodes))-1, 2):
        value = sum(weight for u, v, weight in edges if bool(subset & u) != bool(subset & v))
        if minimum is None or value < minimum:
            minimum = value
            witness = [u for i, u in enumerate(nodes) if subset >> i & 1]
    return minimum, witness


def frame_table():
    result = []
    for index, (swap, p, q, substitutions) in enumerate(parameter_frames()):
        mapping = []
        for corner in CORNERS:
            point = tuple(sum(x*y for x, y in zip(row, corner)) for row in substitutions)
            mapping.append(CORNERS.index(point))
        assert sorted(mapping) == list(range(9))
        result.append({
            "frame": index, "block_swap": swap, "permutation": [p, q],
            "corner_pullback": mapping,
        })
    return result


def pullback(mask, frame):
    return sum(1 << i for i, old in enumerate(frame["corner_pullback"]) if mask >> old & 1)


def mask_record(mask, frames):
    graph = nx.Graph()
    graph.add_nodes_from(range(6))
    for i, j in cells(mask):
        graph.add_edge(i, 3+j)
    components = [sorted(component) for component in nx.connected_components(graph)]
    points = [CORNERS[i] for i in range(9) if mask >> i & 1]
    rank = matrix_rank(points)
    assert rank == 6-len(components)
    connected = len(components) == 1
    assert connected == (rank == 5)
    basis_indices = []
    basis = []
    for index in range(9):
        if mask >> index & 1 and matrix_rank(basis+[CORNERS[index]]) > len(basis):
            basis_indices.append(index)
            basis.append(CORNERS[index])
        if len(basis) == 5:
            break
    certificate = None
    if connected:
        minor = determinant(basis)
        assert abs(minor) == 1
        certificate = {
            "corner_indices": basis_indices, "cells": [[i//3, i%3] for i in basis_indices],
            "point_matrix": basis, "determinant": minor,
        }
    canonical = min(pullback(mask, frame) for frame in frames)
    return {
        "mask": mask, "row_major_bits": bit_string(mask), "cells": cells(mask),
        "good_cell_count": len(cells(mask)), "bipartite_components": components,
        "corner_parameter_rank": rank, "connected": connected,
        "canonical_mask_under_72_frames": canonical, "five_point_certificate": certificate,
    }


def universal_record(masks):
    common = 511
    for mask in masks:
        common &= mask
    assert common == 510
    weight = {index: Fraction(1, 6) if index in (1, 2, 3, 6) else Fraction(1, 12)
              for index in range(1, 9)}
    center = [sum(weight[i]*CORNERS[i][j] for i in weight) for j in range(5)]
    assert center == [1, Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)]
    return {
        "common_mask_for_all_cases": common,
        "five_point_certificate": masks[common]["five_point_certificate"],
        "positive_central_mixture": [
            {"cell": [i//3, i%3], "corner_index": i, "weight": str(weight[i])}
            for i in sorted(weight)
        ],
        "mixture_point": [str(value) for value in center],
    }


def run():
    started = time.monotonic()
    graphs = base.load_graphs()
    frames = frame_table()
    templates = {}
    template_by_label = defaultdict(list)
    for label in (31, 35):
        for index, (pair, orbit) in enumerate(base.independent_pair_orbits(graphs[label])):
            graph = base.core(graphs[label], pair)
            corner = []
            good = 0
            for i, point in enumerate(CORNERS):
                minimum, witness = corner_minimum_cut(graph, point)
                is_good = minimum >= 4
                if is_good:
                    good |= 1 << i
                corner.append({"index": i, "cell": [i//3, i%3], "point": point,
                               "minimum_cut": minimum, "minimum_cut_witness": witness, "good": is_good})
            key = f"{label}:{pair[0]},{pair[1]}"
            templates[key] = {
                "key": key, "label": label, "removed_pair": pair, "orbit_members": orbit,
                "good_mask": good, "row_major_bits": bit_string(good), "corner": corner,
            }
            template_by_label[label].append(key)

    cases = []
    pair_counts = []
    masks = {}
    failures = []
    for first in template_by_label[31]:
        for second in template_by_label[35]:
            counter = Counter()
            class_counter = Counter()
            for frame in frames:
                common = templates[first]["good_mask"] & pullback(templates[second]["good_mask"], frame)
                if common not in masks:
                    masks[common] = mask_record(common, frames)
                record = masks[common]
                item = {"source": first, "target": second, "frame": frame["frame"], "common_mask": common,
                        "corner_parameter_rank": record["corner_parameter_rank"]}
                cases.append(item)
                counter["admitted" if record["connected"] else "failed"] += 1
                class_counter[record["canonical_mask_under_72_frames"]] += 1
                if not record["connected"]:
                    failures.append(item)
            pair_counts.append({"source": first, "target": second, **dict(counter),
                                "canonical_mask_count": dict(sorted(class_counter.items()))})
    class_members = defaultdict(list)
    for mask, record in masks.items():
        class_members[record["canonical_mask_under_72_frames"]].append(mask)
    classes = []
    for canonical, members in sorted(class_members.items()):
        certificate = mask_record(canonical, frames)
        classes.append({**certificate, "observed_mask_count": len(members), "observed_masks": sorted(members),
                        "case_count": sum(1 for case in cases if masks[case["common_mask"]]["canonical_mask_under_72_frames"] == canonical)})
    result = {
        "purpose": "New unit-corner feasibility geometry, not Martin-prefix evaluation or orbit continuation",
        "coordinate": ["r", "a", "b", "d", "e"],
        "row_labels": ["a", "b", "c"], "column_labels": ["d", "e", "f"],
        "bit_convention": "bit3i+j is cell(row i,column j); row_major_bits lists bit0 first",
        "good_criterion": "minimum completed edge-cut at the unit corner is at least4",
        "source_template_count": len(template_by_label[31]), "target_template_count": len(template_by_label[35]),
        "relative_frame_count": len(frames), "case_count": len(cases),
        "admitted_case_count": len(cases)-len(failures), "failed_case_count": len(failures),
        "distinct_common_mask_count": len(masks), "mask_class_count": len(classes),
        "rank_distribution": dict(sorted(Counter(case["corner_parameter_rank"] for case in cases).items())),
        "universal_common_geometry": universal_record(masks),
        "elapsed_seconds": time.monotonic()-started,
        "template": list(templates.values()), "frame": frames, "mask": list(masks.values()), "mask_class": classes,
        "pair_summary": pair_counts, "failure": failures, "case": cases,
    }
    with gzip.open(WORK / "double-transition-good-corner.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {key: value for key, value in result.items() if key not in {"template", "frame", "mask", "case"}}
    summary["template_masks"] = [
        {key: row[key] for key in ("key", "removed_pair", "good_mask", "row_major_bits")}
        for row in templates.values()
    ]
    (WORK / "double-transition-good-corner-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({key: value for key, value in summary.items() if key not in {"pair_summary", "failure", "mask_class"}}), flush=True)


if __name__ == "__main__":
    run()
