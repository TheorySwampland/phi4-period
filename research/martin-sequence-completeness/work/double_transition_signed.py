"""Bounded signed period closure from static dual output 14; no insertions."""

import argparse
from collections import Counter, deque
import gzip
from itertools import combinations, permutations, product
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base
from double_transition_duality import at_center, cut_check

WORK = Path(__file__).resolve().parent


def positive(form):
    return at_center(form) > 0


def reflections(graph):
    for center in sorted(graph):
        neighbors = sorted(graph[center])
        if len(neighbors) != 4:
            continue
        spoke = [base.ew(graph, center, u) for u in neighbors]
        if not all(positive(w) and positive(base.sub(base.HALF, w)) for w in spoke):
            continue
        for index in range(1, 4):
            ordered = [neighbors[0], neighbors[index], *(u for u in neighbors[1:] if u != neighbors[index])]
            a, b, c, d = ordered
            old = [base.ew(graph, center, u) for u in ordered]
            delta = base.sub(base.HALF, base.add(old[0], old[1]))
            if not any(delta):
                continue
            new = [base.sub(base.HALF, old[j]) for j in (1, 0, 3, 2)]
            out = graph.copy()
            for u, form in zip(ordered, new):
                out.add_edge(center, u, weight=form)
            for u, v, form in (
                (a, b, base.sub(base.ew(graph, a, b), delta)),
                (c, d, base.add(base.ew(graph, c, d), delta)),
            ):
                if any(form):
                    out.add_edge(u, v, weight=form)
                elif out.has_edge(u, v):
                    out.remove_edge(u, v)
            yield out, old, new, {
                "kind": "four_star_reflection", "center": center, "neighbor_order": ordered,
                "old_spoke": old, "new_spoke": new, "delta": delta,
            }


def contractions(graph):
    for center in sorted(graph):
        neighbors = sorted(graph[center])
        if len(neighbors) != 3:
            continue
        alpha = [base.ew(graph, center, u) for u in neighbors]
        beta = [base.sub(base.HALF, alpha[j]) for j in (2, 1, 0)]
        if not all(positive(w) for w in (*alpha, *beta)):
            continue
        out = graph.copy()
        out.remove_node(center)
        for (u, v), form in zip(combinations(neighbors, 2), beta):
            value = base.add(base.ew(out, u, v), form)
            if any(value):
                out.add_edge(u, v, weight=value)
            elif out.has_edge(u, v):
                out.remove_edge(u, v)
        yield out, alpha, beta, {
            "kind": "star_to_triangle", "center": center, "triangle": neighbors,
            "star_weight": alpha, "triangle_weight": beta,
        }


def run(seconds, limit):
    started = time.monotonic()
    source_path = WORK / "double-transition-duality.json.gz"
    with gzip.open(source_path, "rt") as stream:
        source = json.load(stream)
    anchor = source["output"][14]
    initial = base.decode(anchor["edges"])
    initial_check = cut_check(initial)
    assert len(initial) == 8 and not anchor["factorial_potential"]
    assert initial_check["strict_at_central_ray"]
    graphs = base.load_graphs()
    targets = {}
    for pair, _ in base.independent_pair_orbits(graphs[35]):
        for swap in (False, True):
            ordered = base.TRIPLES[::-1] if swap else base.TRIPLES
            for p, q in product(permutations(range(3)), repeat=2):
                target = base.core(graphs[35], pair, (tuple(ordered[0][i] for i in p), tuple(ordered[1][i] for i in q)))
                targets.setdefault(base.canonical(target), (pair, swap, p, q, target))
    states = [{"graph": initial, "gamma": (), "parent": None, "move": None}]
    seen = {(base.canonical(initial), ()): 0}
    queue = deque([0])
    counts = Counter()
    hit = None
    nontrivial_target = []
    # Change only this imported module's in-memory residual predicate.
    # The saved nonnegative search and its source files are untouched.
    base.nonnegative = lambda form: True

    def add_state(graph, gamma, parent, move):
        nonlocal hit
        assert len(graph) <= 8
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
                hit = index
            else:
                nontrivial_target.append(index)

    stopped = None
    processed = 0
    while queue and hit is None:
        if len(states)-1 >= limit or time.monotonic()-started >= seconds:
            stopped = "new_state_or_time_limit"
            break
        index = queue.popleft()
        state = states[index]
        graph = state["graph"]
        for updated, move in base.twists(graph):
            counts["signed_twist"] += 1
            add_state(updated, state["gamma"], index, move)
        for updated, numerator, denominator, move in reflections(graph):
            counts["four_star_reflection"] += 1
            add_state(updated, base.factor_update(state["gamma"], numerator, denominator), index, move)
        if len(graph) > 3:
            for updated, numerator, denominator, move in contractions(graph):
                counts["star_to_triangle"] += 1
                add_state(updated, base.factor_update(state["gamma"], numerator, denominator), index, move)
        processed += 1
        if processed % 100 == 0:
            print(json.dumps({"processed": processed, "states": len(states), "queue": len(queue),
                              "seconds": round(time.monotonic()-started, 3)}), flush=True)
    chain = []
    cursor = hit
    while cursor is not None:
        state = states[cursor]
        chain.append({"edges": base.encode(state["graph"]), "gamma": state["gamma"], "move": state["move"]})
        cursor = state["parent"]
    target_detail = None
    if hit is not None:
        pair, swap, p, q, target = targets[base.canonical(states[hit]["graph"])]
        matcher = nx.isomorphism.GraphMatcher(states[hit]["graph"], target, edge_match=lambda x, y: x["weight"] == y["weight"])
        assert matcher.is_isomorphic()
        target_detail = {"pair": pair, "block_swap": swap, "permutation": [p, q], "mapping": dict(matcher.mapping)}
    result = {
        "purpose": "Signed PERIOD closure from new gamma-zero eight-vertex dual anchor; no Martin assignment to signed states",
        "source": source_path.name, "source_output": 14, "initial": anchor,
        "initial_cut_check": initial_check,
        "central_point": [3, 1, 1, 1, 1],
        "move_domain": "strict local Gamma positivity at central point; arbitrary exact signed residuals",
        "move_class": ["signed compensated twist", "safe four-star reflection", "positive three-star contraction"],
        "no_insertions": True, "maximum_vertices": 8, "minimum_vertices": 3,
        "gamma_convention": "P(state)=product Gamma(form)^count P(anchor)",
        "new_state_limit": limit, "seconds_limit": seconds,
        "target_parameter_core_count": len(targets),
        "state_count": len(states), "new_state_count": len(states)-1,
        "processed": processed, "queue": list(queue), "exhausted": not queue and hit is None,
        "stopped": stopped, "hit": hit, "target_nonzero_gamma": nontrivial_target,
        "target": target_detail, "move_count": dict(counts),
        "vertex_count_distribution": dict(sorted(Counter(len(s["graph"]) for s in states).items())),
        "elapsed_seconds": time.monotonic()-started, "chain": list(reversed(chain)),
        "state": [{"edges": base.encode(s["graph"]), "gamma": s["gamma"], "parent": s["parent"], "move": s["move"]} for s in states],
    }
    with gzip.open(WORK / "double-transition-signed-anchor14.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {k: v for k, v in result.items() if k not in {"state", "chain", "initial", "queue"}}
    summary["queue_remaining"] = len(queue)
    (WORK / "double-transition-signed-anchor14-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=60)
    parser.add_argument("--limit", type=int, default=5000)
    args = parser.parse_args()
    run(args.seconds, args.limit)
