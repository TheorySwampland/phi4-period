"""Exact unit-corner Martin matrices, a necessary pointwise-family invariant."""

from collections import Counter, defaultdict
from itertools import combinations
import gzip
import json
from pathlib import Path
import time

import double_transition_star as base
from double_transition_good_corner import frame_table

WORK = Path(__file__).resolve().parent


def partition_count(graph, corner):
    removed = min(graph)
    nodes = sorted(u for u in graph if u != removed)
    position = {u: i for i, u in enumerate(nodes)}
    labelled = []
    for u, v, data in sorted(graph.edges(data=True)):
        if removed in (u, v):
            continue
        multiplicity = sum(a*b for a, b in zip(data["weight"], corner))
        assert multiplicity >= 0
        labelled.extend((position[u], position[v]) for _ in range(multiplicity))
    rank = len(nodes)-1
    assert len(nodes) == 7 and rank == 6 and len(labelled) == 12
    def tree(indices):
        parent = list(range(len(nodes)))
        for index in indices:
            a, b = labelled[index]
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            if a == b:
                return False
            parent[a] = b
        return True
    # An unordered complementary pair has exactly one tree containing edge0.
    count = 0
    full = set(range(len(labelled)))
    for extra in combinations(range(1, len(labelled)), rank-1):
        first = (0, *extra)
        if tree(first) and tree(full-set(first)):
            count += 1
    return count, {
        "deleted_vertex": removed, "retained_vertex_labels": nodes,
        "decompletion_labeled_edges": labelled,
        "unordered_tree_pair_count": count, "ordered_tree_pair_count": 2*count,
        "candidate_unordered_splits": 462,
    }


def transformed(values, frame):
    return tuple(values[index] for index in frame["corner_pullback"])


def elementary_obstruction(template):
    source = [row for row in template if row["label"] == 31]
    target = [row for row in template if row["label"] == 35]
    entry_eliminated = 0
    exceptional = []
    def sums(row):
        matrix = row["matrix"]
        return sorted([sorted(map(sum, matrix)), sorted(sum(line[j] for line in matrix) for j in range(3))])
    for first in source:
        for second in target:
            if sorted(first["flat_values"]) != sorted(second["flat_values"]):
                entry_eliminated += 1
            else:
                a, b = sums(first), sums(second)
                assert a != b
                exceptional.append({"source": first["key"], "target": second["key"],
                                    "source_row_column_sum_profile": a, "target_row_column_sum_profile": b})
    return {"template_pair_count": len(source)*len(target), "eliminated_by_entry_multiset": entry_eliminated,
            "remaining_eliminated_by_row_column_sum_profile": exceptional}


def marginal_obstruction(template):
    classes = {31: defaultdict(list), 35: defaultdict(list)}
    entries = []
    for row in template:
        matrix = row["matrix"]
        rows = tuple(sorted(map(sum, matrix)))
        columns = tuple(sorted(sum(line[j] for line in matrix) for j in range(3)))
        signature = tuple(sorted((rows, columns)))
        classes[row["label"]][signature].append(row["key"])
        entries.append({"template": row["key"], "first_vertex": row["removed_pair"][0],
                        "second_vertex": row["removed_pair"][1],
                        "sorted_row_sums": rows, "sorted_column_sums": columns, "profile": signature})
    shared = sorted(set(classes[31]) & set(classes[35]))
    assert not shared
    u, v = (144, 240, 240), (172, 226, 226)
    assert all(v not in signature and signature != (u, u) for signature in classes[31])
    assert set(classes[35]) == {tuple(sorted((u, v))), (u, u), (v, v)}
    return {
        "invariant": "unordered pair of sorted row sums and sorted column sums",
        "U": u, "V": v, "source_contains_V": False, "source_contains_pair_U_U": False,
        "shared_profile": shared, "template_profile": entries,
        "source_profile_class": [{"profile": signature, "templates": names} for signature, names in classes[31].items()],
        "target_profile_class": [{"profile": signature, "templates": names} for signature, names in classes[35].items()],
    }


def run():
    started = time.monotonic()
    with gzip.open(WORK / "double-transition-good-corner.json.gz", "rt") as stream:
        geometry = json.load(stream)
    graphs = base.load_graphs()
    frames = frame_table()
    template = []
    by_label = defaultdict(list)
    for old in geometry["template"]:
        graph = base.core(graphs[old["label"]], tuple(old["removed_pair"]))
        values, details = [], []
        for index, corner in enumerate(base.CORNERS):
            value, proof = partition_count(graph, corner)
            values.append(value)
            details.append({"corner_index": index, "cell": [index//3, index%3], "point": corner,
                            "martin": value, **proof})
        assert all((value > 0) == bool(old["good_mask"] >> i & 1) for i, value in enumerate(values))
        canonical = min(transformed(values, frame) for frame in frames)
        row = {"key": old["key"], "label": old["label"], "removed_pair": old["removed_pair"],
               "matrix": [values[3*i:3*i+3] for i in range(3)],
               "flat_values": values, "canonical_values": canonical, "corner": details}
        template.append(row)
        by_label[old["label"]].append(row)
    surviving, eliminated = [], []
    classes = {}
    pair_summary = []
    for source in by_label[31]:
        for target in by_label[35]:
            count = Counter()
            for frame in frames:
                value = transformed(target["flat_values"], frame)
                difference = tuple(a-b for a, b in zip(source["flat_values"], value))
                case = {"source": source["key"], "target": target["key"], "frame": frame["frame"]}
                if not any(difference):
                    surviving.append(case)
                    count["surviving"] += 1
                    continue
                index = next(i for i, delta in enumerate(difference) if delta)
                witness = {
                    "corner_index": index, "cell": [index//3, index%3], "point": base.CORNERS[index],
                    "source_martin": source["flat_values"][index], "target_martin": value[index],
                    "target_base_corner": frame["corner_pullback"][index],
                }
                class_key = (tuple(source["flat_values"]), value)
                if class_key not in classes:
                    classes[class_key] = {
                        "class": len(classes), "source_values": source["flat_values"], "target_values": value,
                        "difference": difference, "witness": witness, "case_count": 0, "first_case": case,
                    }
                classes[class_key]["case_count"] += 1
                eliminated.append({**case, "class": classes[class_key]["class"]})
                count["eliminated"] += 1
            pair_summary.append({"source": source["key"], "target": target["key"], **dict(count)})
    source_classes = defaultdict(list)
    target_classes = defaultdict(list)
    for row in template:
        (source_classes if row["label"] == 31 else target_classes)[tuple(row["canonical_values"])].append(row["key"])
    result = {
        "purpose": "Unit-corner Martin invariant needed for pointwise double-core identity; no original-graph prefix or higher corner index",
        "corner_graph_count": sum(len(row["corner"]) for row in template),
        "template_count": len(template), "relative_frame_count": len(frames),
        "case_count": len(surviving)+len(eliminated), "surviving_case_count": len(surviving),
        "eliminated_case_count": len(eliminated), "distinct_eliminated_matrix_pair_count": len(classes),
        "normalization": "unordered partitions of12 labeled decompletion edges into two6-edge spanning trees",
        "elapsed_seconds": time.monotonic()-started,
        "source_canonical_matrix_class": [{"values": key, "templates": value} for key, value in source_classes.items()],
        "target_canonical_matrix_class": [{"values": key, "templates": value} for key, value in target_classes.items()],
        "shared_canonical_matrix": sorted(set(source_classes) & set(target_classes)),
        "elementary_obstruction": elementary_obstruction(template),
        "marginal_obstruction": marginal_obstruction(template),
        "template": template, "frame": frames, "surviving_case": surviving,
        "eliminated_case": eliminated, "eliminated_class": list(classes.values()), "pair_summary": pair_summary,
    }
    with gzip.open(WORK / "double-transition-corner-martin.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {key: value for key, value in result.items() if key not in {"template", "frame", "eliminated_case", "eliminated_class"}}
    summary["template_matrices"] = [{key: row[key] for key in ("key", "removed_pair", "matrix", "canonical_values")} for row in template]
    (WORK / "double-transition-corner-martin-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({key: value for key, value in summary.items() if key != "pair_summary"}), flush=True)


if __name__ == "__main__":
    run()
