"""Symbolic compensated-twist exploration of exceptional transition cores.

Run with uv run --with networkx <this-file>.
No Martin sequence prefix is computed.
"""

from collections import deque
from itertools import combinations, permutations
import json
from pathlib import Path

import networkx as nx

from exceptional_pair import first_reduction, load_graphs, permuted


WORK = Path(__file__).resolve().parent


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def half(a):
    assert all(x % 2 == 0 for x in a), a
    return tuple(x // 2 for x in a)


def nonnegative(weight):
    """First-step coordinates are independent a,b,c >= 0."""
    return all(x >= 0 for x in weight)


def edge_weight(graph, u, v):
    return graph.get_edge_data(u, v, {}).get("weight", (0, 0, 0))


def degree(graph, u):
    value = (0, 0, 0)
    for v in graph[u]:
        value = add(value, edge_weight(graph, u, v))
    return value


def compensated_twists(graph):
    """All component-side four-cut twists, valid on the whole parameter cone."""
    nodes = sorted(graph)
    seen_labeled = set()
    for boundary in combinations(nodes, 4):
        boundary_set = set(boundary)
        components = [
            tuple(sorted(c))
            for c in nx.connected_components(graph.subgraph(set(nodes) - boundary_set))
        ]
        if len(components) < 2:
            continue
        components.sort()
        for mask in range(1, 1 << len(components)):
            if not mask & 1 or mask == (1 << len(components)) - 1:
                continue
            side = {v for i, component in enumerate(components) if mask >> i & 1 for v in component}
            for ordering in (
                boundary,
                (boundary[0], boundary[2], boundary[1], boundary[3]),
                (boundary[0], boundary[3], boundary[1], boundary[2]),
            ):
                a, b, c, d = ordering
                sigma = {a: b, b: a, c: d, d: c}
                ds = []
                for vertex in ordering:
                    value = (0, 0, 0)
                    for u in side:
                        value = add(value, edge_weight(graph, vertex, u))
                    ds.append(value)
                t = half(add(sub(ds[0], ds[1]), sub(ds[2], ds[3])))
                w = half(sub(sub(ds[0], ds[1]), sub(ds[2], ds[3])))
                updated = nx.Graph()
                updated.add_nodes_from(nodes)
                for u, v, data in graph.edges(data=True):
                    if u in side and v in boundary_set:
                        v = sigma[v]
                    elif v in side and u in boundary_set:
                        u = sigma[u]
                    updated.add_edge(u, v, weight=data["weight"])
                valid = True
                for u, v, delta in ((a, c, t), (b, d, neg(t)), (a, d, w), (b, c, neg(w))):
                    weight = add(edge_weight(updated, u, v), delta)
                    if not nonnegative(weight):
                        valid = False
                        break
                    if any(weight):
                        updated.add_edge(u, v, weight=weight)
                    elif updated.has_edge(u, v):
                        updated.remove_edge(u, v)
                if not valid:
                    continue
                assert all(degree(updated, u) == degree(graph, u) for u in nodes)
                key = tuple(sorted((min(u, v), max(u, v), data["weight"]) for u, v, data in updated.edges(data=True)))
                if key in seen_labeled:
                    continue
                seen_labeled.add(key)
                yield updated, {
                    "boundary_order": ordering,
                    "interior_side": sorted(side),
                    "shift_ac_minus_bd": t,
                    "shift_ad_minus_bc": w,
                }


def fingerprint(graph):
    colored = graph.copy()
    for u, v in colored.edges:
        colored[u][v]["color"] = repr(colored[u][v]["weight"])
    return (
        len(graph),
        tuple(sorted(data["weight"] for u, v, data in graph.edges(data=True))),
        nx.weisfeiler_lehman_graph_hash(colored, edge_attr="color", iterations=3),
    )


def isomorphism(first, second):
    matcher = nx.isomorphism.GraphMatcher(
        first,
        second,
        edge_match=lambda x, y: x["weight"] == y["weight"],
    )
    if matcher.is_isomorphic():
        return dict(matcher.mapping)
    return None


def encode(graph):
    return [[u, v, list(data["weight"])] for u, v, data in sorted(graph.edges(data=True))]


def search_pair(graphs, left_label, right_label, limit=5000):
    targets = {}
    for removed in sorted(graphs[right_label]):
        base = first_reduction(graphs[right_label], removed)
        for permutation in permutations(range(3)):
            graph = permuted(base, permutation)
            targets.setdefault(fingerprint(graph), []).append((removed, permutation, graph))
    states = []
    bucket = {}
    queue = deque()

    def insert(graph, origin, parent, move):
        key = fingerprint(graph)
        for index in bucket.get(key, []):
            if isomorphism(graph, states[index]["graph"]) is not None:
                return None
        index = len(states)
        states.append({"graph": graph, "origin": origin, "parent": parent, "move": move})
        bucket.setdefault(key, []).append(index)
        queue.append(index)
        return index

    for removed in sorted(graphs[left_label]):
        insert(first_reduction(graphs[left_label], removed), removed, None, None)
    initial_count = len(states)
    hit = None
    transition_count = 0
    while queue and len(states) <= limit:
        index = queue.popleft()
        state = states[index]
        graph = state["graph"]
        for removed, parameter_permutation, target in targets.get(fingerprint(graph), []):
            mapping = isomorphism(graph, target)
            if mapping is not None:
                chain = []
                cursor = index
                while cursor is not None:
                    item = states[cursor]
                    chain.append({"edges": encode(item["graph"]), "move": item["move"]})
                    cursor = item["parent"]
                hit = {
                    "removed_vertices": [state["origin"], removed],
                    "parameter_permutation": parameter_permutation,
                    "vertex_mapping": mapping,
                    "chain": list(reversed(chain)),
                }
                queue.clear()
                break
        if hit:
            break
        for updated, move in compensated_twists(graph):
            transition_count += 1
            insert(updated, state["origin"], index, move)
    return {
        "pair": [left_label, right_label],
        "initial_isomorphism_class_count": initial_count,
        "state_count": len(states),
        "valid_labeled_transition_count": transition_count,
        "queue_remaining": len(queue),
        "state_limit": limit,
        "exhausted": not queue and not hit,
        "hit": hit,
        "state": [
            {
                "origin_removed_vertex": state["origin"],
                "parent": state["parent"],
                "move": state["move"],
                "edges": encode(state["graph"]),
            }
            for state in states
        ],
    }


def main():
    graphs = load_graphs()
    report = {
        "purpose": "Symbolic all-parameter weighted-twist closure, not a sequence-prefix check",
        "coordinate": ["a", "b", "c"],
        "parameter_domain": "a,b,c >= 0; a+b+c=r >= 1",
        "result": [],
    }
    for pair in ((30, 36), (31, 35)):
        result = search_pair(graphs, *pair)
        report["result"].append(result)
        print(json.dumps({key: value for key, value in result.items() if key != "state"}), flush=True)
    (WORK / "weighted-symmetry.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
