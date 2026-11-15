"""Enumerate nondegenerate three-box scalar Yang--Baxter topologies.

This is a topology check, not an assertion that unit exponents satisfy YBE.
Run with uv run --with networkx <this-file>.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import re

import networkx as nx

from screen_period_product import split_fields


WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"
LABELS = (30, 31, 35, 36)


def edge(a, b):
    return tuple(sorted((a, b)))


def graph(raw, label):
    match = re.search(rf"Period\[8,{label}\]:=\[(.*?)\]:", raw, re.S)
    fields = split_fields(match.group(1))
    edges = [tuple(map(int, pair)) for pair in re.findall(r"\{(\d+),\s*(\d+)\}", fields[0])]
    result = nx.Graph(edges)
    assert result.number_of_nodes() == 10 and result.number_of_edges() == 20
    assert all(degree == 4 for _, degree in result.degree())
    return result


def patches(g):
    triangles = []
    distinct = []
    witnesses = []
    for tri in combinations(sorted(g), 3):
        if not all(g.has_edge(a, b) for a, b in combinations(tri, 2)):
            continue
        triangles.append(tri)
        groups = [tuple(sorted(set(g[v]) - set(tri))) for v in tri]
        boundary = set().union(*map(set, groups))
        if len(boundary) != 6:
            continue
        distinct.append({"triangle": tri, "spoke_group": groups})
        group_index = {v: i for i, pair in enumerate(groups) for v in pair}
        available = [
            edge(a, b) for a, b in g.edges()
            if a in boundary and b in boundary and group_index[a] != group_index[b]
        ]
        for matching in combinations(sorted(available), 3):
            if len(set().union(*map(set, matching))) != 6:
                continue
            pairs = {edge(group_index[a], group_index[b]) for a, b in matching}
            if len(pairs) != 3:
                continue
            witnesses.append({
                "triangle": tri,
                "spoke_group": groups,
                "boundary_matching": matching,
                "deletion_vertex": sorted(set(g) - set(tri) - boundary),
            })
    return triangles, distinct, witnesses


def formal_rewrites(g, witness):
    """Apply the bare LHS/RHS topologies of R12(a)R23(b)R12(c).

    The six external variables remain fixed; internal vertices are dummy.
    All edge exponents are deliberately ignored for this structural test.
    """
    tri = tuple(witness["triangle"])
    groups = dict(zip(tri, witness["spoke_group"]))
    matching = {edge(*pair) for pair in witness["boundary_matching"]}
    old_edges = {edge(*pair) for pair in combinations(tri, 2)} | matching
    for v in tri:
        old_edges.update(edge(v, b) for b in groups[v])
    remainder = {edge(*pair) for pair in g.edges()} - old_edges
    for a, b, c in permutations(tri):
        # LHS triangle groups are A={x1,y1}, B={y2,y3}, C={x2,x3}.
        x1 = next(v for v in groups[a] if any(edge(v, w) in matching for w in groups[c]))
        y1 = next(v for v in groups[a] if v != x1)
        x2 = next(v for v in groups[c] if edge(x1, v) in matching)
        x3 = next(v for v in groups[c] if v != x2)
        y2 = next(v for v in groups[b] if edge(y1, v) in matching)
        y3 = next(v for v in groups[b] if v != y2)
        assert edge(x3, y3) in matching
        # RHS groups are {y1,y2}, {x3,y3}, {x1,x2}.
        new_edges = {edge(*pair) for pair in combinations(tri, 2)}
        new_edges.update(edge(a, v) for v in (y1, y2))
        new_edges.update(edge(b, v) for v in (x3, y3))
        new_edges.update(edge(c, v) for v in (x1, x2))
        new_edges.update((edge(x1, y1), edge(x2, x3), edge(y2, y3)))
        if new_edges & remainder:
            yield None, {"triangle_order": (a, b, c), "reason": "parallel edge"}
            continue
        out = nx.Graph(sorted(remainder | new_edges))
        assert out.number_of_edges() == 20
        assert all(degree == 4 for _, degree in out.degree())
        yield out, {
            "triangle_order": (a, b, c),
            "external_label": {"x1": x1, "x2": x2, "x3": x3,
                               "y1": y1, "y2": y2, "y3": y3},
            "deleted_edges": sorted(old_edges - new_edges),
            "added_edges": sorted(new_edges - old_edges),
        }


def main():
    raw_bytes = SOURCE.read_bytes()
    raw = raw_bytes.decode()
    graphs = {label: graph(raw, label) for label in LABELS}
    target = {30: 36, 36: 30, 31: 35, 35: 31}
    report = {
        "purpose": "Exact topology census only; unit scalar exponents fail the spectral condition",
        "source_sha256": sha256(raw_bytes).hexdigest(),
        "graph": {},
    }
    for label, g in graphs.items():
        triangles, distinct, witnesses = patches(g)
        outcomes = Counter()
        hits = []
        for witness_index, witness in enumerate(witnesses):
            for new, data in formal_rewrites(g, witness):
                if new is None:
                    outcomes["parallel_edge"] += 1
                    continue
                outcomes["simple"] += 1
                if nx.is_isomorphic(new, g):
                    outcomes["source_isomorphic"] += 1
                if nx.is_isomorphic(new, graphs[target[label]]):
                    outcomes["partner_isomorphic"] += 1
                    hits.append({"witness_index": witness_index, **data})
        report["graph"][str(label)] = {
            "triangle_count": len(triangles),
            "six_distinct_spoke_count": len(distinct),
            "three_box_topology_count": len(witnesses),
            "six_distinct_spoke_triangle": distinct,
            "patch": witnesses,
            "formal_rewrite": dict(outcomes),
            "partner_hit": hits,
        }
    output = WORK / "integrable-patch.json"
    output.write_text(json.dumps(report, indent=2) + "\n")
    for label, result in report["graph"].items():
        print(label, result["triangle_count"], result["six_distinct_spoke_count"],
              result["three_box_topology_count"], result["formal_rewrite"])


if __name__ == "__main__":
    main()
