"""Common-good-corner Martin obstruction for complementary Gamma factors.

Reuses the double-corner counts and computes only the324 triple unit corners.
"""

from collections import Counter, defaultdict
from itertools import combinations
import gzip
import json
from pathlib import Path
import time

from exceptional_pair import load_graphs
import triple_transition_good_corner as triple

WORK = Path(__file__).resolve().parent


def triple_martin(graph, point):
    removed = min(graph)
    vertices = sorted(v for v in graph if v != removed)
    position = {u: i for i, u in enumerate(vertices)}
    edges = []
    for u, v, data in sorted(graph.edges(data=True)):
        if removed in (u, v):
            continue
        weight = triple.dot(data["weight"], point)
        assert weight >= 0
        edges.extend((position[u], position[v]) for _ in range(weight))
    assert len(vertices) == 6 and len(edges) == 10
    def tree(chosen):
        parent = list(range(6))
        for index in chosen:
            a, b = edges[index]
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            if a == b:
                return False
            parent[a] = b
        return True
    count = 0
    all_edges = set(range(10))
    for more in combinations(range(1, 10), 4):
        first = (0, *more)
        if tree(first) and tree(all_edges-set(first)):
            count += 1
    return count, {
        "deleted_vertex": removed, "retained_vertex_labels": vertices,
        "decompletion_labeled_edges": edges,
        "unordered_tree_pairs": count, "ordered_tree_pairs": 2*count,
        "candidate_unordered_splits": 126,
    }


def analyze(templates, frames, point, cells, p):
    by_label = defaultdict(list)
    for row in templates:
        by_label[row["label"]].append(row)
    target_cache = {}
    for target in by_label[35]:
        for frame in frames:
            values = tuple(target["values"][i] for i in frame["corner_pullback"])
            good = sum(1 << i for i, value in enumerate(values) if value > 0)
            target_cache[target["key"], frame["frame"]] = values, good
    cases, survivors, classes, pair_summary = [], [], {}, []
    for source in by_label[31]:
        for target in by_label[35]:
            count = Counter()
            for frame in frames:
                target_values, target_mask = target_cache[target["key"], frame["frame"]]
                common = source["good_mask"] & target_mask
                mismatches = [i for i in range(len(source["values"]))
                              if common >> i & 1 and source["values"][i] != target_values[i]]
                case = {"source": source["key"], "target": target["key"], "frame": frame["frame"],
                        "common_good_mask": common}
                if not mismatches:
                    survivors.append(case)
                    count["surviving"] += 1
                else:
                    first = mismatches[0]
                    key = tuple(source["values"]), target_values, common
                    if key not in classes:
                        classes[key] = {
                            "class": len(classes), "source_values": source["values"],
                            "target_values": target_values, "common_good_mask": common,
                            "mismatching_good_indices": mismatches,
                            "witness": {"corner_index": first, "cell": cells[first], "point": point[first],
                                        "source_martin": source["values"][first], "target_martin": target_values[first],
                                        "representative_target_base_corner": frame["corner_pullback"][first]},
                            "first_case": case, "case_count": 0,
                        }
                    classes[key]["case_count"] += 1
                    case["eliminated_class"] = classes[key]["class"]
                    count["eliminated"] += 1
                cases.append(case)
            pair_summary.append({"source": source["key"], "target": target["key"], **dict(count)})
    return {
        "independent_transition_count": p,
        "source_template_count": len(by_label[31]), "target_template_count": len(by_label[35]),
        "relative_frame_count": len(frames), "case_count": len(cases),
        "surviving_case_count": len(survivors), "eliminated_case_count": len(cases)-len(survivors),
        "distinct_eliminated_comparison_count": len(classes),
        "comparison_scope": "only cells whose Martin values are positive on both endpoints",
        "surviving_case": survivors, "case": cases, "eliminated_class": list(classes.values()),
        "pair_summary": pair_summary,
    }


def run():
    started = time.monotonic()
    with gzip.open(WORK / "double-transition-corner-martin.json.gz", "rt") as stream:
        double_old = json.load(stream)
    with gzip.open(WORK / "double-transition-good-corner.json.gz", "rt") as stream:
        double_geometry = json.load(stream)
    mask = {row["key"]: row["good_mask"] for row in double_geometry["template"]}
    double_templates = [
        {"key": row["key"], "label": row["label"], "removed": row["removed_pair"],
         "values": row["flat_values"], "good_mask": mask[row["key"]]}
        for row in double_old["template"]
    ]
    double_cells = [(i//3, i%3) for i in range(9)]
    double_points = [tuple(row["point"]) for row in double_geometry["template"][0]["corner"]]
    double_result = analyze(double_templates, double_old["frame"], double_points, double_cells, 2)
    double_result["all_existing_corner_table_sums"] = sorted({sum(row["values"]) for row in double_templates})
    with gzip.open(WORK / "triple-transition-good-corner.json.gz", "rt") as stream:
        geometry = json.load(stream)
    graphs = load_graphs()
    triple_templates = []
    for row in geometry["template"]:
        graph = triple.core(graphs[row["label"]], tuple(row["removed_triple"]))
        values, details = [], []
        for i, point in enumerate(triple.CORNERS):
            value, evidence = triple_martin(graph, point)
            assert (value > 0) == bool(row["good_mask"] >> i & 1)
            values.append(value)
            details.append({"corner_index": i, "cell": triple.CELLS[i], "point": point, "martin": value, **evidence})
        triple_templates.append({
            "key": row["key"], "label": row["label"], "removed": row["removed_triple"],
            "values": values, "good_mask": row["good_mask"], "corner": details,
        })
    triple_result = analyze(triple_templates, geometry["frame"], triple.CORNERS, triple.CELLS, 3)
    result = {
        "purpose": "New common-good-corner invariant for homogeneous complementary Gamma identities",
        "double_counts": "Reused from double-transition-corner-martin.json.gz; no new double-corner count",
        "new_unit_corner_count": sum(len(row["corner"]) for row in triple_templates),
        "new_count_normalization": "unordered partitions of10 labeled edges into two5-edge spanning trees",
        "no_original_graph_prefix": True, "no_higher_corner_index": True,
        "elapsed_seconds": time.monotonic()-started,
        "double": double_result, "triple": triple_result,
        "triple_template": triple_templates,
        "triple_frame": geometry["frame"],
    }
    with gzip.open(WORK / "independent-transition-good-martin.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {key: value for key, value in result.items() if key not in {"double", "triple", "triple_template", "triple_frame"}}
    for kind in ("double", "triple"):
        summary[kind] = {key: value for key, value in result[kind].items() if key not in {"case", "eliminated_class"}}
    summary["triple_template_values"] = [{key: row[key] for key in ("key", "removed", "values", "good_mask")} for row in triple_templates]
    (WORK / "independent-transition-good-martin-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({
        **{key: value for key, value in summary.items() if key not in {"double", "triple", "triple_template_values"}},
        "double": {key: value for key, value in summary["double"].items() if key not in {"pair_summary", "surviving_case"}},
        "triple": {key: value for key, value in summary["triple"].items() if key not in {"pair_summary", "surviving_case"}},
        "surviving_triple_cases": summary["triple"]["surviving_case"],
    }), flush=True)


if __name__ == "__main__":
    run()
