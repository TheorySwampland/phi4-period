"""Classify the 32 internal clusters of each fixed first-core exterior.

This is a structural calculation only: no Martin prefix or numerical integral.
Run with uv run research/martin-sequence-completeness/work/first_core_collision.py.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def quotient_edges(edges, support, contracted, names):
    answer = []
    for left, right in edges:
        if left not in support or right not in support:
            continue
        a = "R" if left in contracted else names[left]
        b = "R" if right in contracted else names[right]
        if a != b:
            answer.append(sorted((a, b)))
    return sorted(answer)


def main():
    source = json.loads((WORK / "first-core-exterior.json").read_text())
    results = []
    for record in source["records"]:
        internal = sorted(map(int, record["internal_names"]))
        names = {int(key): value for key, value in record["internal_names"].items()}
        zero, one, moving, infinity = record["ordered_boundary_zero_one_z_infinity"]
        edges = [tuple(edge) for edge in record["finite_nonconstant_edges"]]
        rows = []
        for size in range(6):
            for vertices in combinations(internal, size):
                chosen = set(vertices)
                fused = chosen | {zero, moving}
                e_fused = sum(a in fused and b in fused for a, b in edges)
                fixed = chosen | {one}
                e_fixed = sum(a in fixed and b in fixed for a, b in edges)
                e_internal = sum(a in chosen and b in chosen for a, b in edges)
                e_incident = sum(a in chosen or b in chosen for a, b in edges)
                anchored_zero = chosen | {zero}
                anchored_moving = chosen | {moving}
                rows.append({
                    "original_label": list(vertices),
                    "internal_name": [names[v] for v in vertices],
                    "edge_inside_fused_cluster": e_fused,
                    "fused_defect": 2 * size - e_fused,
                    "fixed_one_defect": 2 * size - e_fixed if size else None,
                    "single_zero_defect": (
                        2 * size - sum(a in anchored_zero and b in anchored_zero for a, b in edges)
                    ) if size else None,
                    "single_moving_defect": (
                        2 * size - sum(a in anchored_moving and b in anchored_moving for a, b in edges)
                    ) if size else None,
                    "free_cluster_defect": 2 * (size - 1) - e_internal if size >= 2 else None,
                    "infinity_decay_defect": e_incident - 2 * size if size else None,
                })
        critical = [row for row in rows if row["original_label"] and row["fused_defect"] == 0]
        critical_sets = [set(row["original_label"]) for row in critical]
        assert len(rows) == 32
        assert min(row["fused_defect"] for row in rows) == 0
        assert [len(v) for v in critical_sets] == [1, 4, 5]
        assert all(critical_sets[j] < critical_sets[j + 1] for j in range(2))
        fixed_root = {zero, moving}
        quotients = []
        previous = fixed_root
        for vertices in critical_sets:
            support = vertices | fixed_root
            quotient = quotient_edges(edges, support, previous, names)
            quotients.append(quotient)
            previous = support
        middle_vertices = sorted({v for edge in quotients[1] for v in edge})
        assert len(middle_vertices) == 4
        assert quotients[1] == sorted([list(edge) for edge in combinations(middle_vertices, 2)])
        assert len(quotients[0]) == len(quotients[2]) == 2
        assert quotients[0][0] == quotients[0][1]
        assert quotients[2][0] == quotients[2][1]
        minima = {
            key: min(row[key] for row in rows if row[key] is not None)
            for key in (
                "fixed_one_defect", "single_zero_defect", "single_moving_defect",
                "free_cluster_defect", "infinity_decay_defect",
            )
        }
        assert all(value > 0 for value in minima.values())
        results.append({
            "label": record["label"],
            "cluster": rows,
            "fused_defect_histogram": dict(sorted(Counter(row["fused_defect"] for row in rows).items())),
            "critical_chain": [row["internal_name"] for row in critical],
            "quotient_edge_multiset": quotients,
            "other_region_minimum_defect": minima,
        })
    output = {
        "purpose": "Exact cluster certificate for z approaching zero; no period equality inference.",
        "source_graph_record": "first-core-exterior.json",
        "dimension": "D=4r",
        "collision_power": "epsilon^(2r*fused_defect)",
        "record": results,
    }
    (WORK / "first-core-collision.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps([
        {
            "label": row["label"],
            "critical_chain": row["critical_chain"],
            "histogram": row["fused_defect_histogram"],
            "other_region_minimum_defect": row["other_region_minimum_defect"],
        }
        for row in results
    ], indent=2))


if __name__ == "__main__":
    main()
