"""Static good-unit-corner geometry for three independent transitions."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
import gzip
import json
from pathlib import Path
import time

import networkx as nx

from exceptional_pair import load_graphs

WORK = Path(__file__).resolve().parent
R = (1, 0, 0, 0, 0, 0, 0)
ZERO = (0,)*7
FULL = (4, 0, 0, 0, 0, 0, 0)
CENTRAL = (3, 1, 1, 1, 1, 1, 1)
CELLS = tuple(product(range(3), repeat=3))
CORNERS = tuple((1, *(entry for i in cell for entry in (int(i == 0), int(i == 1)))) for cell in CELLS)
ALL_MASK = (1 << 27)-1


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def triples():
    result = []
    for i in range(3):
        a = tuple(int(j == 1+2*i) for j in range(7))
        b = tuple(int(j == 2+2*i) for j in range(7))
        result.append((a, b, sub(sub(R, a), b)))
    return result


def core(graph, removed):
    out = nx.Graph()
    out.add_nodes_from(u for u in graph if u not in removed)
    for u, v in graph.edges:
        if u not in removed and v not in removed:
            out.add_edge(u, v, weight=R)
    for center, block in zip(removed, triples()):
        a, b, c, d = sorted(graph[center])
        for form, matching in zip(block, (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c)))):
            for u, v in matching:
                old = out.get_edge_data(u, v, {}).get("weight", ZERO)
                out.add_edge(u, v, weight=add(old, form))
    for u in out:
        degree = tuple(sum(out[u][v]["weight"][j] for v in out[u]) for j in range(7))
        assert degree == FULL
    return out


def independent_orbits(graph):
    available = {group for group in combinations(sorted(graph), 3)
                 if all(not graph.has_edge(u, v) for u, v in combinations(group, 2))}
    total = len(available)
    automorphisms = list(nx.isomorphism.GraphMatcher(graph, graph).isomorphisms_iter())
    result = []
    while available:
        group = min(available)
        orbit = {tuple(sorted(mapping[u] for u in group)) for mapping in automorphisms}
        result.append((group, sorted(orbit)))
        available -= orbit
    return total, result


def cut_forms(graph):
    nodes = sorted(graph)
    position = {u: i for i, u in enumerate(nodes)}
    edge = [(1 << position[u], 1 << position[v], data["weight"]) for u, v, data in graph.edges(data=True)]
    result = []
    for mask in range(1, (1 << len(nodes))-1, 2):
        form = ZERO
        for u, v, weight in edge:
            if bool(mask & u) != bool(mask & v):
                form = add(form, weight)
        result.append({"side": [u for i, u in enumerate(nodes) if mask >> i & 1],
                       "size": mask.bit_count(), "weight": form})
    return result


def frames():
    result = []
    perms = list(permutations(range(3)))
    for blocks in perms:
        for within in product(perms, repeat=3):
            inverse = [tuple(p.index(i) for i in range(3)) for p in within]
            mapping = [
                CELLS.index(tuple(inverse[j][cell[blocks[j]]] for j in range(3)))
                for cell in CELLS
            ]
            result.append({"frame": len(result), "block_permutation": blocks,
                           "within_permutation": within, "corner_pullback": mapping})
    assert len(result) == 1296
    return result


def pullback(mask, frame):
    return sum(1 << i for i, j in enumerate(frame["corner_pullback"]) if mask >> j & 1)


def exact_determinant(matrix):
    out = [list(map(Fraction, row)) for row in matrix]
    result = Fraction(1)
    for j in range(len(out)):
        pivot = next((i for i in range(j, len(out)) if out[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            out[j], out[pivot] = out[pivot], out[j]
            result = -result
        value = out[j][j]
        result *= value
        for i in range(j+1, len(out)):
            scale = out[i][j]/value
            out[i] = [a-scale*b for a, b in zip(out[i], out[j])]
    assert result.denominator == 1
    return int(result)


def rational_rank(points):
    matrix = [list(map(Fraction, point)) for point in points]
    row = 0
    for col in range(7):
        pivot = next((i for i in range(row, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        divisor = matrix[row][col]
        matrix[row] = [value/divisor for value in matrix[row]]
        for i in range(row+1, len(matrix)):
            factor = matrix[i][col]
            if factor:
                matrix[i] = [a-factor*b for a, b in zip(matrix[i], matrix[row])]
        row += 1
    return row


def mask_certificate(mask):
    echelon = {}
    basis = []
    prime = 1009
    for index, point in enumerate(CORNERS):
        if not mask >> index & 1:
            continue
        row = [x % prime for x in point]
        for column, pivot in sorted(echelon.items()):
            factor = row[column]
            if factor:
                row = [(a-factor*b) % prime for a, b in zip(row, pivot)]
        column = next((i for i, value in enumerate(row) if value), None)
        if column is None:
            continue
        scale = pow(row[column], -1, prime)
        echelon[column] = [value*scale % prime for value in row]
        basis.append(index)
        if len(basis) == 7:
            break
    rank = len(basis)
    certificate = None
    if rank == 7:
        matrix = [CORNERS[index] for index in basis]
        determinant = exact_determinant(matrix)
        assert determinant
        certificate = {"corner_indices": basis, "cells": [CELLS[i] for i in basis],
                       "point_matrix": matrix, "determinant": determinant}
    else:
        rank = rational_rank([CORNERS[i] for i in range(27) if mask >> i & 1])
    count = mask.bit_count()
    total = tuple(sum(CORNERS[i][j] for i in range(27) if mask >> i & 1) for j in range(7))
    return {"mask": mask, "good_cell_count": count, "rank": rank, "rank_certificate": certificate,
            "uniform_positive_mixture": {"point_numerator": total, "denominator": count},
            "cells": [CELLS[i] for i in range(27) if mask >> i & 1]}


def run(seconds):
    started = time.monotonic()
    graphs = load_graphs()
    frame = frames()
    templates = {}
    keys = defaultdict(list)
    raw_count = {}
    for label in (31, 35):
        raw_count[label], orbit = independent_orbits(graphs[label])
        for group, members in orbit:
            graph = core(graphs[label], group)
            cuts = cut_forms(graph)
            nontrivial = [cut for cut in cuts if 2 <= cut["size"] <= len(graph)-2]
            central = min(nontrivial, key=lambda cut: dot(sub(cut["weight"], FULL), CENTRAL))
            margin = dot(sub(central["weight"], FULL), CENTRAL)
            zero_cut = [cut for cut in nontrivial if cut["weight"] == FULL]
            good = 0
            corners = []
            for i, point in enumerate(CORNERS):
                cut = min(cuts, key=lambda cut: dot(cut["weight"], point))
                value = dot(cut["weight"], point)
                if value >= 4:
                    good |= 1 << i
                corners.append({"index": i, "cell": CELLS[i], "minimum_cut": value, "witness": cut["side"], "good": value >= 4})
            key = f"{label}:"+",".join(map(str, group))
            templates[key] = {
                "key": key, "label": label, "removed_triple": group, "orbit_members": members,
                "good_mask": good, "good_cell_count": good.bit_count(), "corner": corners,
                "central_point": CENTRAL, "minimum_nontrivial_central_margin": margin,
                "central_margin_witness": central["side"], "central_strict": margin > 0,
                "identically_tight_nontrivial_cut": zero_cut,
            }
            keys[label].append(key)
    orbit_cache = {}
    mask_cache = {}
    case_group = []
    failures = []
    pair_summary = []
    counts = Counter()
    stopped = None
    for first in keys[31]:
        if stopped:
            break
        for second in keys[35]:
            if time.monotonic()-started > seconds:
                stopped = "time_limit"
                break
            target_mask = templates[second]["good_mask"]
            if target_mask not in orbit_cache:
                orbit = defaultdict(list)
                for item in frame:
                    orbit[pullback(target_mask, item)].append(item["frame"])
                orbit_cache[target_mask] = orbit
            pair = Counter()
            for target, frame_ids in orbit_cache[target_mask].items():
                common = templates[first]["good_mask"] & target
                if common not in mask_cache:
                    mask_cache[common] = mask_certificate(common)
                certificate = mask_cache[common]
                full_rank = certificate["rank"] == 7
                strict = full_rank and not templates[first]["identically_tight_nontrivial_cut"] and not templates[second]["identically_tight_nontrivial_cut"]
                case = {"source": first, "target": second, "common_mask": common, "frame_ids": frame_ids,
                        "rank": certificate["rank"], "strict_positive_mixture": bool(strict)}
                case_group.append(case)
                pair["cases"] += len(frame_ids)
                counts["rank"+str(certificate["rank"])] += len(frame_ids)
                if strict:
                    pair["admitted"] += len(frame_ids)
                    counts["admitted"] += len(frame_ids)
                else:
                    pair["failed"] += len(frame_ids)
                    counts["failed"] += len(frame_ids)
                    failures.append(case)
            pair_summary.append({"source": first, "target": second, **dict(pair)})
    result = {
        "purpose": "Final finite p=3 common-good-unit-corner geometry; no Martin count or orbit search",
        "coordinate": ["r", "a1", "b1", "a2", "b2", "a3", "b3"],
        "corner_index_convention": "lexicographic cells in{0,1,2}^3; bit i corresponds to cell i",
        "independent_triple_count_before_automorphism": dict(raw_count),
        "source_template_count": len(keys[31]), "target_template_count": len(keys[35]),
        "relative_frame_count": len(frame), "expected_case_count": len(keys[31])*len(keys[35])*len(frame),
        "processed_case_count": sum(row["cases"] for row in pair_summary),
        "case_count": dict(counts), "common_mask_count": len(mask_cache),
        "target_mask_orbit_size": {str(mask): len(orbit) for mask, orbit in orbit_cache.items()},
        "all_template_centers_strict": all(row["central_strict"] for row in templates.values()),
        "minimum_template_central_margin": min(row["minimum_nontrivial_central_margin"] for row in templates.values()),
        "stopped": stopped, "time_limit_seconds": seconds, "elapsed_seconds": time.monotonic()-started,
        "template": list(templates.values()), "frame": frame,
        "mask": list(mask_cache.values()), "case_group": case_group, "failure": failures, "pair_summary": pair_summary,
    }
    with gzip.open(WORK / "triple-transition-good-corner.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {key: value for key, value in result.items() if key not in {"template", "frame", "mask", "case_group"}}
    summary["template_masks"] = [
        {key: row[key] for key in ("key", "removed_triple", "good_mask", "good_cell_count", "minimum_nontrivial_central_margin", "central_margin_witness", "central_strict")}
        for row in templates.values()
    ]
    summary["common_mask_cell_count_distribution"] = dict(sorted(Counter(row["good_cell_count"] for row in mask_cache.values()).items()))
    summary["certificate_determinant_distribution"] = dict(sorted(Counter(
        row["rank_certificate"]["determinant"] for row in mask_cache.values() if row["rank_certificate"]
    ).items()))
    (WORK / "triple-transition-good-corner-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({key: value for key, value in summary.items() if key not in {"pair_summary", "failure"}}), flush=True)


if __name__ == "__main__":
    run(60)
