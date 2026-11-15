"""Rank obstruction for dual anchor14 and bounded reduction of dual output10."""

import argparse
from collections import Counter, deque
from fractions import Fraction
import gzip
from itertools import permutations, product
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base
from double_transition_duality import counter_decode, cut_check
from double_transition_signed import contractions, reflections

WORK = Path(__file__).resolve().parent


def matrix_rank(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    pivot = 0
    for column in range(5):
        row = next((i for i in range(pivot, len(matrix)) if matrix[i][column]), None)
        if row is None:
            continue
        matrix[pivot], matrix[row] = matrix[row], matrix[pivot]
        factor = matrix[pivot][column]
        matrix[pivot] = [value/factor for value in matrix[pivot]]
        for i in range(len(matrix)):
            if i == pivot or not matrix[i][column]:
                continue
            factor = matrix[i][column]
            matrix[i] = [a-factor*b for a, b in zip(matrix[i], matrix[pivot])]
        pivot += 1
    return pivot


def determinant(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    value = Fraction(1)
    for column in range(len(matrix)):
        row = next((i for i in range(column, len(matrix)) if matrix[i][column]), None)
        if row is None:
            return 0
        if row != column:
            matrix[column], matrix[row] = matrix[row], matrix[column]
            value = -value
        pivot = matrix[column][column]
        value *= pivot
        for i in range(column+1, len(matrix)):
            factor = matrix[i][column]/pivot
            matrix[i] = [a-factor*b for a, b in zip(matrix[i], matrix[column])]
    assert value.denominator == 1
    return int(value)


def rank_only():
    """Produce small explicit nonzero minors, without any orbit calculation."""
    with gzip.open(WORK / "double-transition-duality.json.gz", "rt") as stream:
        duality = json.load(stream)
    anchor = base.decode(duality["output"][14]["edges"])
    basis = (base.R, base.add(base.TRIPLES[0][0], base.TRIPLES[1][0]),
             base.add(base.TRIPLES[0][1], base.TRIPLES[1][1]))
    kernel = ((0, 1, 0, -1, 0), (0, 0, 1, 0, -1))
    basis_edges = []
    for form in basis:
        edge = next((sorted((u, v)) for u, v, data in anchor.edges(data=True) if data["weight"] == form), None)
        assert edge is not None
        basis_edges.append({"edge": edge, "form": form})
    assert all(sum(a*b for a, b in zip(data["weight"], vector)) == 0
               for u, v, data in anchor.edges(data=True) for vector in kernel)
    graphs = base.load_graphs()
    targets = []
    for pair, _ in base.independent_pair_orbits(graphs[35]):
        graph = base.core(graphs[35], pair)
        rows, edges = [], []
        for u, v, data in sorted(graph.edges(data=True)):
            proposed = rows + [data["weight"]]
            if matrix_rank(proposed) > len(rows):
                rows = proposed
                edges.append(sorted((u, v)))
            if len(rows) == 5:
                break
        minor = determinant(rows)
        assert len(rows) == 5 and minor
        targets.append({"removed_pair": pair, "witness_edges": edges, "minor_matrix": rows,
                        "minor_determinant": minor, "full_parameter_rank": 5, "fixed_r_rank": 4})
    result = {
        "coordinate": ["r", "a", "b", "d", "e"],
        "anchor_source": "double-transition-duality.json.gz", "anchor_output": 14,
        "anchor_basis_edges": basis_edges, "anchor_full_rank": 3, "anchor_fixed_r_rank": 2,
        "anchor_fixed_r_kernel_basis": kernel,
        "all_anchor_edge_forms_annihilate_kernel": True,
        "target": targets, "allowed_parameter_maps_per_template": 72,
        "labelled_target_choices": 288, "stored_weighted_isomorphism_classes": 117,
    }
    (WORK / "double-transition-rank-certificate.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result), flush=True)


def parameter_frames():
    for swap in (False, True):
        ordered = base.TRIPLES[::-1] if swap else base.TRIPLES
        for p, q in product(permutations(range(3)), repeat=2):
            substitutions = (base.R, ordered[0][p[0]], ordered[0][p[1]], ordered[1][q[0]], ordered[1][q[1]])
            yield swap, p, q, substitutions


def transform_graph(graph, substitutions):
    updated = graph.copy()
    for u, v, data in graph.edges(data=True):
        updated[u][v]["weight"] = tuple(sum(data["weight"][j]*substitutions[j][i] for j in range(5)) for i in range(5))
    return updated


def run(seconds, limit):
    started = time.monotonic()
    with gzip.open(WORK / "double-transition-duality.json.gz", "rt") as stream:
        duality = json.load(stream)
    with gzip.open(WORK / "double-transition-star-initial.json.gz", "rt") as stream:
        old = json.load(stream)
    with gzip.open(WORK / "double-transition-signed-anchor14.json.gz", "rt") as stream:
        old_signed = json.load(stream)
    graphs = base.load_graphs()
    orbit = base.independent_pair_orbits(graphs[35])
    rank_certificate = {
        "anchor14_edge_form_rank": matrix_rank([row[2] for row in duality["output"][14]["edges"]]),
        "anchor14_span_generators": [base.R, base.add(base.TRIPLES[0][0], base.TRIPLES[1][0]),
                                    base.add(base.TRIPLES[0][1], base.TRIPLES[1][1])],
        "target_orbit_rank": [],
        "branch_A_graph_search": "not run; excluded at every length by inherited edge-form span",
        "scope": "whole triangles and inherited-form twists, reflections, contractions, compressed duality; fresh partial profiles excluded from this obstruction",
    }
    targets = {}
    for pair, _ in orbit:
        core = base.core(graphs[35], pair)
        rank_certificate["target_orbit_rank"].append({
            "pair": pair, "rank": matrix_rank([data["weight"] for u, v, data in core.edges(data=True)]),
        })
        for swap, p, q, substitutions in parameter_frames():
            target = transform_graph(core, substitutions)
            targets.setdefault(base.canonical(target), (pair, swap, p, q, target))
    rank_certificate["target_parameter_core_count"] = len(targets)
    rank_certificate["all_targets_rank_five"] = all(row["rank"] == 5 for row in rank_certificate["target_orbit_rank"])
    assert rank_certificate["anchor14_edge_form_rank"] == 3 and rank_certificate["all_targets_rank_five"]

    lower = {}
    for row in (*old["state"], *duality["output"], *old_signed["state"]):
        graph = base.decode(row["edges"])
        if len(graph) <= 8:
            lower.setdefault(base.canonical(graph), graph)
    known_lower = set()
    for graph in lower.values():
        for swap, p, q, substitutions in parameter_frames():
            known_lower.add(base.canonical(transform_graph(graph, substitutions)))
    anchor = duality["output"][10]
    initial = base.decode(anchor["edges"])
    gamma = tuple((tuple(form), -power) for form, power in anchor["factorial_potential"])
    initial_cut = anchor["cut_check"]
    assert len(initial) == 10 and initial_cut["strict_at_central_ray"]
    states = [{"graph": initial, "gamma": gamma, "parent": None, "move": None}]
    seen = {(base.canonical(initial), gamma): 0}
    queue = deque([0])
    counts = Counter()
    hit = None
    stop_kind = None
    target_nonzero = []
    stopped = None
    partial_expansion = None
    base.nonnegative = lambda form: True

    def add_state(graph, gamma, parent, move):
        nonlocal hit, stop_kind, stopped
        if hit is not None or stopped is not None:
            return
        if len(states)-1 >= limit or time.monotonic()-started >= seconds:
            stopped = "new_state_or_time_limit"
            return
        assert len(graph) <= 10
        assert all(base.degree(graph, u) == base.FULL for u in graph)
        assert all(any(data["weight"]) for u, v, data in graph.edges(data=True))
        key = base.canonical(graph)
        fullkey = key, gamma
        if fullkey in seen:
            return
        index = len(states)
        seen[fullkey] = index
        states.append({"graph": graph, "gamma": gamma, "parent": parent, "move": move})
        queue.append(index)
        if key in targets:
            if not gamma:
                hit, stop_kind = index, "gamma_one_target"
                return
            target_nonzero.append(index)
        if len(graph) <= 8 and key not in known_lower:
            hit, stop_kind = index, "new_lower_graph"

    processed = 0
    while queue and hit is None and stopped is None:
        if len(states)-1 >= limit or time.monotonic()-started >= seconds:
            stopped = "new_state_or_time_limit"
            break
        index = queue.popleft()
        state = states[index]
        graph = state["graph"]
        operations = [(updated, (), (), move) for updated, move in base.twists(graph)]
        operations.extend(reflections(graph))
        if len(graph) > 3:
            operations.extend(contractions(graph))
        for updated, numerator, denominator, move in operations:
            counts[move["kind"]] += 1
            add_state(updated, base.factor_update(state["gamma"], numerator, denominator), index, move)
            if hit is not None or stopped is not None:
                partial_expansion = index
                break
        else:
            processed += 1
        if processed and processed % 100 == 0:
            print(json.dumps({"processed": processed, "states": len(states), "queue": len(queue),
                              "seconds": round(time.monotonic()-started, 3)}), flush=True)

    chain = []
    cursor = hit
    while cursor is not None:
        state = states[cursor]
        chain.append({"edges": base.encode(state["graph"]), "gamma": state["gamma"], "move": state["move"]})
        cursor = state["parent"]
    outcome = None
    if hit is not None:
        final = states[hit]["graph"]
        outcome = {"kind": stop_kind, "state": hit, "vertices": len(final), "gamma": states[hit]["gamma"],
                   "cut_check": cut_check(final), "edge_form_rank": matrix_rank([d["weight"] for u, v, d in final.edges(data=True)])}
        key = base.canonical(final)
        if key in targets:
            pair, swap, p, q, target = targets[key]
            match = nx.isomorphism.GraphMatcher(final, target, edge_match=lambda a, b: a["weight"] == b["weight"])
            assert match.is_isomorphic()
            outcome["target"] = {"pair": pair, "block_swap": swap, "permutation": [p, q],
                                  "gamma_one": not states[hit]["gamma"], "mapping": dict(match.mapping)}
    result = {
        "purpose": "Final bounded static-duality extension without replaying old orbits",
        "branch_A_rank_certificate": rank_certificate,
        "branch_B_source": "double-transition-duality.json.gz", "branch_B_output": 10,
        "branch_B_initial": anchor,
        "central_point": [3, 1, 1, 1, 1],
        "branch_B_moves": ["signed compensated twists", "safe four-star reflections", "positive three-star contractions"],
        "branch_B_no_insertions": True, "maximum_vertices": 10,
        "target_frames": len(targets), "known_lower_frames": len(known_lower),
        "gamma_convention": "P(state)=product Gamma(form)^count P(original two-transition core)",
        "shared_time_limit_seconds": seconds, "shared_new_state_limit": limit,
        "state_count": len(states), "new_state_count": len(states)-1, "processed": processed,
        "queue": list(queue), "partial_expansion": partial_expansion,
        "exhausted": not queue and hit is None and stopped is None,
        "stopped": stopped, "outcome": outcome, "target_nonzero_gamma": target_nonzero,
        "move_count": dict(counts), "vertex_count_distribution": dict(sorted(Counter(len(s["graph"]) for s in states).items())),
        "elapsed_seconds": time.monotonic()-started, "chain": list(reversed(chain)),
        "state": [{"edges": base.encode(s["graph"]), "gamma": s["gamma"], "parent": s["parent"], "move": s["move"]} for s in states],
    }
    with gzip.open(WORK / "double-transition-duality-extension.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {k: v for k, v in result.items() if k not in {"state", "chain", "branch_B_initial", "queue"}}
    summary["queue_remaining"] = len(queue)
    (WORK / "double-transition-duality-extension-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=60)
    parser.add_argument("--limit", type=int, default=10000)
    parser.add_argument("--rank-only", action="store_true")
    args = parser.parse_args()
    if args.rank_only:
        rank_only()
    else:
        run(args.seconds, args.limit)
