"""Exact symbolic star/triangle and twist search for a pointwise core identity.

All weights are linear forms in independent a,b,c; degree is 4(a+b+c).
The factorial normalization is retained as a signed multiset of linear forms.
"""

import argparse
from collections import Counter, deque
from itertools import combinations, product
import gzip
import json
from pathlib import Path
import time

import networkx as nx
import pynauty

from exceptional_pair import first_reduction, load_graphs, permuted
from weighted_symmetry import (
    add, sub, nonnegative, edge_weight, degree, compensated_twists, encode,
)


WORK = Path(__file__).resolve().parent
HALF = (2, 2, 2)
FULL = (4, 4, 4)
CASES = (
    (31, 3, 35, 1, (0, 1, 2)),
    (30, 3, 36, 1, (0, 2, 1)),
    (30, 5, 36, 2, (2, 0, 1)),
)


def canonical(graph):
    nodes = sorted(graph)
    position = {node: i for i, node in enumerate(nodes)}
    adjacency = {i: [] for i in range(len(nodes))}
    classes = {(-1, -1, -1): set(range(len(nodes)))}
    index = len(nodes)
    for a, b, data in graph.edges(data=True):
        aa, bb = position[a], position[b]
        adjacency[index] = [aa, bb]
        adjacency[aa].append(index)
        adjacency[bb].append(index)
        classes.setdefault(data["weight"], set()).add(index)
        index += 1
    item = pynauty.Graph(
        number_of_vertices=index, adjacency_dict=adjacency,
        vertex_coloring=[classes[color] for color in sorted(classes)],
    )
    return tuple((color, len(classes[color])) for color in sorted(classes)), pynauty.certificate(item)


def normalize(counter):
    return tuple(sorted((form, count) for form, count in counter.items() if any(form) and count))


def change_factor(factor, numerator, denominator):
    out = Counter(dict(factor))
    out.update(numerator)
    out.subtract(denominator)
    return normalize(out)


def insert_star(graph, vertices, beta=None, allow_zero=False):
    a, b, c = vertices
    available = [edge_weight(graph, a, b), edge_weight(graph, a, c), edge_weight(graph, b, c)]
    if beta is None:
        beta = available
    if (not allow_zero and any(not any(weight) for weight in beta)) or tuple(map(sum, zip(*beta))) != HALF:
        return None
    if not all(nonnegative(sub(old, removed)) for old, removed in zip(available, beta)):
        return None
    # alpha_i = k minus the opposite triangle weight.
    alpha = [sub(HALF, beta[2]), sub(HALF, beta[1]), sub(HALF, beta[0])]
    if not all(nonnegative(weight) for weight in alpha):
        return None
    if not all(any(weight) for weight in alpha):
        return None
    out = graph.copy()
    for edge, old, removed in zip(((a, b), (a, c), (b, c)), available, beta):
        residual = sub(old, removed)
        if any(residual):
            out.add_edge(*edge, weight=residual)
        elif out.has_edge(*edge):
            out.remove_edge(*edge)
    center = next(i for i in range(1, len(graph)+2) if i not in graph)
    out.add_node(center)
    for vertex, weight in zip(vertices, alpha):
        if any(weight):
            out.add_edge(center, vertex, weight=weight)
    return out, alpha, beta, {
        "kind": "triangle_to_star", "triangle": vertices, "center": center,
        "star_weight": alpha, "triangle_weight": beta,
    }


def insertions(graph, partial, degenerate=False):
    for triangle in combinations(sorted(graph), 3):
        if not partial:
            result = insert_star(graph, triangle, allow_zero=degenerate)
            if result is not None:
                yield result
            continue
        available = [edge_weight(graph, *edge) for edge in combinations(triangle, 2)]
        if sum(any(weight) for weight in available) < (2 if degenerate else 3):
            continue
        choices = []
        for coordinate in range(len(HALF)):
            total = HALF[coordinate]
            choices.append([
                (x, y, total-x-y) for x in range(total+1) for y in range(total+1-x)
                if all(v <= available[j][coordinate] for j, v in enumerate((x, y, total-x-y)))
            ])
        for columns in product(*choices):
            beta = list(zip(*columns))
            result = insert_star(graph, triangle, beta, allow_zero=degenerate)
            if result is not None:
                yield result


def remove_star(graph, center):
    neighbors = sorted(graph[center])
    if len(neighbors) != 3:
        return None
    alpha = [edge_weight(graph, center, vertex) for vertex in neighbors]
    beta = [sub(HALF, alpha[2]), sub(HALF, alpha[1]), sub(HALF, alpha[0])]
    if not all(nonnegative(weight) for weight in beta):
        return None
    out = graph.copy()
    out.remove_node(center)
    for (a, b), weight in zip(combinations(neighbors, 2), beta):
        combined = add(edge_weight(out, a, b), weight)
        if any(combined):
            out.add_edge(a, b, weight=combined)
    return out, alpha, beta, {
        "kind": "star_to_triangle", "center": center, "triangle": neighbors,
        "star_weight": alpha, "triangle_weight": beta,
    }


def search(case_index, maximum, limit, seconds, partial=False, minimum=None, degenerate=False):
    first, u, second, v, parameter_order = CASES[case_index]
    graphs = load_graphs()
    initial = first_reduction(graphs[first], u)
    inverse_order = tuple(parameter_order.index(i) for i in range(3))
    target = permuted(first_reduction(graphs[second], v), inverse_order)
    target_key = canonical(target)
    started = time.monotonic()
    states = [{"graph": initial, "factor": (), "parent": None, "move": None}]
    seen = {canonical(initial): 0}
    queue = deque([0])
    counts = Counter()
    cycles = []
    hit = None
    stopped = None

    def add_state(graph, factor, parent, move):
        nonlocal hit
        assert all(degree(graph, node) == FULL for node in graph)
        key = canonical(graph)
        if key in seen:
            old = seen[key]
            if factor != states[old]["factor"]:
                cycles.append({"old": old, "parent": parent, "move": move,
                               "factor": factor, "old_factor": states[old]["factor"]})
            return
        index = len(states)
        seen[key] = index
        states.append({"graph": graph, "factor": factor, "parent": parent, "move": move})
        queue.append(index)
        if key == target_key:
            hit = index

    while queue and hit is None:
        if len(states) >= limit or time.monotonic()-started > seconds:
            stopped = "state_or_time_limit"
            break
        index = queue.popleft()
        state = states[index]
        graph = state["graph"]
        for updated, move in compensated_twists(graph):
            counts["twist"] += 1
            add_state(updated, state["factor"], index, {"kind": "twist", **move})
        if len(graph) < maximum:
            for updated, alpha, beta, move in insertions(graph, partial, degenerate):
                counts["triangle_to_star"] += 1
                add_state(updated, change_factor(state["factor"], alpha, beta), index, move)
        if len(graph) > (len(initial) if minimum is None else minimum):
            for center in sorted(graph):
                result = remove_star(graph, center)
                if result is not None:
                    updated, alpha, beta, move = result
                    counts["star_to_triangle"] += 1
                    add_state(updated, change_factor(state["factor"], beta, alpha), index, move)
        if index % 50 == 0:
            print(json.dumps({"processed": index+1, "states": len(states),
                              "queue": len(queue), "seconds": time.monotonic()-started}), flush=True)
    chain = []
    cursor = hit
    while cursor is not None:
        item = states[cursor]
        chain.append({"edges": encode(item["graph"]), "factor": item["factor"], "move": item["move"]})
        cursor = item["parent"]
    output = {
        "purpose": "Symbolic all-parameter search with exact star-triangle factorial factors",
        "case": list(CASES[case_index]), "maximum_vertices": maximum,
        "partial_triangle": partial, "minimum_vertices": minimum,
        "zero_triangle_bundle": degenerate,
        "state_limit": limit, "runtime_limit_seconds": seconds,
        "state_count": len(states), "queue_remaining": len(queue),
        "exhausted": not queue and hit is None, "stopped": stopped,
        "move_count": dict(counts), "hit": hit,
        "hit_factor_is_one": hit is not None and not states[hit]["factor"],
        "chain": list(reversed(chain)), "factor_cycle": cycles,
        "elapsed_seconds": time.monotonic()-started,
        "state": [
            {"edges": encode(item["graph"]), "factor": item["factor"],
             "parent": item["parent"], "move": item["move"]} for item in states
        ],
    }
    suffix = ("-partial" if partial else "") + (f"-min{minimum}" if minimum is not None else "") + ("-degenerate" if degenerate else "")
    with gzip.open(WORK / f"star-triangle-orbit-{case_index}-{maximum}{suffix}.json.gz", "wt") as stream:
        json.dump(output, stream, separators=(",", ":"))
    print(json.dumps({key: value for key, value in output.items() if key not in {"state", "chain", "factor_cycle"}}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=int, choices=range(3), default=0)
    parser.add_argument("--max-vertices", type=int, default=10)
    parser.add_argument("--limit", type=int, default=2000)
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--min-vertices", type=int)
    parser.add_argument("--degenerate", action="store_true")
    args = parser.parse_args()
    search(args.case, args.max_vertices, args.limit, args.seconds, args.partial, args.min_vertices, args.degenerate)
