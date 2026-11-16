"""Record exact edge grouping for the two remaining first-core exteriors."""

from collections import Counter
import hashlib
import json
from pathlib import Path

from exceptional_pair import SOURCE, load_graphs


WORK = Path(__file__).resolve().parent


def edge(u, v):
    return tuple(sorted((u, v)))


def star(center, boundary):
    return [edge(center, v) for v in boundary]


def main():
    graphs = load_graphs()
    source_groups = {
        "outside": [(1, 4), (2, 4), (4, 8)],
        "T_0_z_U": star(5, (1, 6, 8)),
        "T_1_z_U": star(9, (2, 6, 8)),
        "T_X_z_U": star(10, (4, 6, 8)),
    }
    target_groups = {
        "B_0_z_1_E": [(2, 6), (4, 6), (6, 7), (6, 10), (3, 7), (7, 10)],
        "B_1_z_0_E": [(3, 8), (4, 8), (8, 9), (8, 10), (2, 9), (9, 10)],
    }
    records = []
    for label, removed, names, groups in (
        (31, 3, {4: "X", 5: "Y", 8: "U", 9: "V", 10: "W"}, source_groups),
        (35, 1, {6: "A", 7: "B", 8: "C", 9: "H", 10: "E"}, target_groups),
    ):
        graph = graphs[label]
        boundary = sorted(graph.neighbors(removed))
        infinity = boundary[-1]
        unit_edge = edge(*boundary[:2])
        old_edges = sorted(edge(*e) for e in graph.edges if removed not in e)
        finite = [e for e in old_edges if infinity not in e]
        nonconstant = [e for e in finite if e != unit_edge]
        grouped = Counter(edge(*e) for values in groups.values() for e in values)
        assert unit_edge in finite
        assert grouped == Counter(nonconstant)
        assert len(nonconstant) == 12
        assert set(names) == set(graph) - set(boundary) - {removed}
        records.append({
            "label": label,
            "removed_vertex": removed,
            "ordered_boundary_zero_one_z_infinity": boundary,
            "internal_names": names,
            "old_edges": old_edges,
            "deleted_infinity_edges": [e for e in old_edges if infinity in e],
            "unit_edge": unit_edge,
            "finite_nonconstant_edges": nonconstant,
            "factor_groups": groups,
            "edge_multiset_equal": True,
        })
    record = {
        "meaning": "Exact symbolic grouping of exterior propagators; no integral or Martin evaluation",
        "source": str(SOURCE.relative_to(WORK)),
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "dimension": "D=4r, integer D>=2",
        "edge_exponent": "r",
        "records": records,
    }
    (WORK / "first-core-exterior.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"exteriors": len(records), "nonconstant_edges_each": 12,
                      "exact_grouping": True}))


if __name__ == "__main__":
    main()
