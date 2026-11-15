"""Resume output10 frontier with its proved two-element source symmetry."""

import argparse
from collections import Counter, deque
from functools import lru_cache
import gzip
from itertools import permutations, product
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base
from double_transition_duality import cut_check, counter_decode
from double_transition_extension import matrix_rank, parameter_frames, transform_graph
from double_transition_signed import contractions, reflections
from double_transition_transport import rank_mod

WORK = Path(__file__).resolve().parent
SOURCE = WORK / "double-transition-duality-extension.json.gz"


@lru_cache(None)
def tau(form):
    r, a, b, d, e = form
    return r+b, a-b, -b, e, d


def gamma_tau(gamma):
    return tuple(sorted((tau(form), power) for form, power in gamma))


def graph_tau(graph):
    updated = graph.copy()
    for u, v, data in graph.edges(data=True):
        updated[u][v]["weight"] = tau(data["weight"])
    return updated


def orbit_key(graph, gamma):
    original = (tuple(sorted(data["weight"] for u, v, data in graph.edges(data=True))), gamma)
    transformed_gamma = gamma_tau(gamma)
    transformed = (tuple(sorted(tau(data["weight"]) for u, v, data in graph.edges(data=True))), transformed_gamma)
    if original < transformed:
        return (base.canonical(graph), gamma), 0
    reflected = graph_tau(graph)
    if transformed < original:
        return (base.canonical(reflected), transformed_gamma), 1
    first, second = base.canonical(graph), base.canonical(reflected)
    return ((first, gamma), 0) if first <= second else ((second, transformed_gamma), 1)


def run(seconds, limit, source_path=SOURCE, output_path=None):
    started = time.monotonic()
    output_path = output_path or WORK / "double-transition-resume.json.gz"
    if source_path.resolve() == output_path.resolve():
        raise ValueError("Choose a different --output file when resuming a saved frontier.")
    with gzip.open(source_path, "rt") as stream:
        prior = json.load(stream)
    states = prior["state"]
    source_count = len(states)
    initial = base.decode(states[0]["edges"])
    initial_gamma = counter_decode(states[0]["gamma"])
    assert base.canonical(initial) == base.canonical(graph_tau(initial))
    assert gamma_tau(initial_gamma) == initial_gamma
    seen = {}
    source_keys = []
    for index, row in enumerate(states):
        key, frame = orbit_key(base.decode(row["edges"]), counter_decode(row["gamma"]))
        seen.setdefault(key, index)
        source_keys.append(key)
    completed_indices = list(prior["completed_state_indices"]) if "completed_state_indices" in prior else list(range(prior["processed"]))
    completed = {source_keys[i] for i in completed_indices}
    pending = ([prior["partial_expansion"]] if prior["partial_expansion"] is not None else []) + prior["queue"]
    queue = deque()
    queued_keys = set()
    for index in pending:
        key = source_keys[index]
        if key not in completed and key not in queued_keys:
            queue.append(index)
            queued_keys.add(key)
    original_pending = len(pending)
    initial_queue_count = len(queue)
    initial_unique_classes = len(seen)

    targets = {}
    graphs = base.load_graphs()
    for pair, _ in base.independent_pair_orbits(graphs[35]):
        graph = base.core(graphs[35], pair)
        for swap, p, q, substitutions in parameter_frames():
            target = transform_graph(graph, substitutions)
            targets.setdefault(base.canonical(target), (pair, swap, p, q, target))
    lower = {}
    for filename, field in (
        ("double-transition-star-initial.json.gz", "state"),
        ("double-transition-duality.json.gz", "output"),
        ("double-transition-signed-anchor14.json.gz", "state"),
    ):
        with gzip.open(WORK/filename, "rt") as stream:
            saved = json.load(stream)
        for row in saved[field]:
            graph = base.decode(row["edges"])
            if len(graph) <= 8:
                lower.setdefault(base.canonical(graph), graph)
    known_lower = set()
    for graph in lower.values():
        for swap, p, q, substitutions in parameter_frames():
            known_lower.add(base.canonical(transform_graph(graph, substitutions)))

    counts = Counter()
    rank_pruned = Counter()
    rank_witness = []
    hit = None
    stopped = None
    partial = None
    processed = 0
    base.nonnegative = lambda form: True

    def add_state(graph, gamma, parent, move):
        nonlocal hit, stopped
        if hit is not None or stopped is not None:
            return
        if len(states) >= limit or time.monotonic()-started >= seconds:
            stopped = "total_state_or_time_limit"
            return
        assert all(base.degree(graph, u) == base.FULL for u in graph)
        if move["kind"] == "star_to_triangle":
            forms = [data["weight"] for u, v, data in graph.edges(data=True)]
            rank = rank_mod(forms)
            if rank < 5:
                rank = matrix_rank(forms)
            if rank < 5:
                rank_pruned[rank] += 1
                if len(rank_witness) < 12:
                    rank_witness.append({"parent": parent, "move": move, "rank": rank, "edges": base.encode(graph)})
                return
        key, frame = orbit_key(graph, gamma)
        if key in seen:
            return
        index = len(states)
        seen[key] = index
        states.append({"edges": base.encode(graph), "gamma": gamma, "parent": parent, "move": move,
                       "symmetry_frame_for_key": frame})
        queue.append(index)
        queued_keys.add(key)
        if key[0] in targets and not key[1]:
            hit = {"kind": "gamma_one_target", "state": index}
        elif len(graph) <= 8 and key[0] not in known_lower:
            hit = {"kind": "new_rank_five_lower_graph", "state": index}

    print(json.dumps({"loaded_states": source_count, "symmetry_classes": initial_unique_classes,
                      "pending_before": original_pending, "pending_after_symmetry": initial_queue_count,
                      "seconds": round(time.monotonic()-started, 3)}), flush=True)
    while queue and hit is None and stopped is None:
        if len(states) >= limit or time.monotonic()-started >= seconds:
            stopped = "total_state_or_time_limit"
            break
        index = queue.popleft()
        row = states[index]
        graph = base.decode(row["edges"])
        gamma = counter_decode(row["gamma"])
        key, frame = orbit_key(graph, gamma)
        queued_keys.discard(key)
        if key in completed:
            continue
        operations = [(updated, (), (), move) for updated, move in base.twists(graph)]
        operations.extend(reflections(graph))
        if len(graph) > 3:
            operations.extend(contractions(graph))
        for updated, numerator, denominator, move in operations:
            counts[move["kind"]] += 1
            add_state(updated, base.factor_update(gamma, numerator, denominator), index, move)
            if hit is not None or stopped is not None:
                partial = index
                break
        else:
            processed += 1
            completed.add(key)
            completed_indices.append(index)
        if processed and processed % 500 == 0:
            print(json.dumps({"processed_this_run": processed, "total_states": len(states),
                              "queue": len(queue), "seconds": round(time.monotonic()-started, 3)}), flush=True)
    chain = []
    if hit:
        index = hit["state"]
        final = base.decode(states[index]["edges"])
        hit["vertices"] = len(final)
        hit["gamma"] = states[index]["gamma"]
        hit["cut_check"] = cut_check(final)
        exact_key = base.canonical(final)
        if exact_key in targets:
            pair, swap, p, q, target = targets[exact_key]
            matcher = nx.isomorphism.GraphMatcher(final, target, edge_match=lambda x, y: x["weight"] == y["weight"])
            assert matcher.is_isomorphic()
            hit["target"] = {"pair": pair, "block_swap": swap, "permutation": [p, q], "mapping": dict(matcher.mapping)}
        while index is not None:
            row = states[index]
            chain.append({"state": index, **row})
            index = row["parent"]
    output = {
        "purpose": "Resumable continuation modulo a proved two-element source graph/gamma symmetry",
        "source": source_path.name, "source_state_count": source_count,
        "source_partial_expansion": prior["partial_expansion"],
        "symmetry": "(r,a,b,d,e)->(r,a,r-a-b,e,d)",
        "symmetry_certificate": "double-transition-frame-quotient-summary.json",
        "initial_symmetry_class_count": initial_unique_classes,
        "initial_pending_count": original_pending,
        "initial_pending_after_symmetry": initial_queue_count,
        "rank_pruning": "Only contractions can lower the inherited edge-form rank; rank<5 cannot reach any target",
        "rank_pruned_generated_move": dict(rank_pruned), "rank_pruning_witness": rank_witness,
        "state_count": len(states), "new_state_count": len(states)-source_count,
        "symmetry_class_count": len(seen),
        "processed_this_run": processed, "completed_state_indices": completed_indices,
        "queue": list(queue), "partial_expansion": partial,
        "stopped": stopped, "exhausted": not queue and hit is None and stopped is None,
        "hit": hit, "move_count_this_run": dict(counts),
        "vertex_count_distribution": dict(sorted(Counter(len(base.decode(row["edges"])) for row in states).items())),
        "time_limit_seconds": seconds, "total_state_limit": limit,
        "elapsed_seconds": time.monotonic()-started, "chain": list(reversed(chain)), "state": states,
    }
    with gzip.open(output_path, "wt") as stream:
        json.dump(output, stream, separators=(",", ":"))
    summary = {k: v for k, v in output.items() if k not in {"state", "chain", "queue", "completed_state_indices", "rank_pruning_witness"}}
    summary["queue_remaining"] = len(queue)
    summary["completed_state_index_count"] = len(completed_indices)
    summary_path = output_path.with_name(output_path.name.removesuffix(".json.gz")+"-summary.json")
    summary_path.write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--limit", type=int, default=100000)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=WORK / "double-transition-resume.json.gz")
    args = parser.parse_args()
    run(args.seconds, args.limit, args.source, args.output)
