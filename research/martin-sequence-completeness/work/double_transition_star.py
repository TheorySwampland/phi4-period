"""Bounded exact star/twist search on two-independent-transition 31/35 cores."""

import argparse
from collections import Counter, deque
import gzip
from itertools import combinations, permutations, product
import json
from pathlib import Path
import time

import networkx as nx
import pynauty

from exceptional_pair import load_graphs

WORK = Path(__file__).resolve().parent
ZERO = (0, 0, 0, 0, 0)
R = (1, 0, 0, 0, 0)
HALF = (2, 0, 0, 0, 0)
FULL = (4, 0, 0, 0, 0)
TRIPLES = (
    ((0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (1, -1, -1, 0, 0)),
    ((0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (1, 0, 0, -1, -1)),
)
CORNERS = tuple((1, a, b, d, e) for (a, b), (d, e) in product(((1, 0), (0, 1), (0, 0)), repeat=2))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def nonnegative(a):
    return all(sum(x*y for x, y in zip(a, corner)) >= 0 for corner in CORNERS)


def ew(graph, u, v):
    return graph.get_edge_data(u, v, {}).get("weight", ZERO)


def degree(graph, u):
    value = ZERO
    for v in graph[u]:
        value = add(value, ew(graph, u, v))
    return value


def encode(graph):
    return [[min(u, v), max(u, v), list(data["weight"])] for u, v, data in sorted(graph.edges(data=True))]


def decode(edges):
    graph = nx.Graph()
    for u, v, weight in edges:
        graph.add_edge(u, v, weight=tuple(weight))
    return graph


def canonical(graph):
    nodes = sorted(graph)
    position = {u: i for i, u in enumerate(nodes)}
    adjacency = {i: [] for i in range(len(nodes))}
    classes = {}
    index = len(nodes)
    for u, v, data in graph.edges(data=True):
        a, b = position[u], position[v]
        adjacency[index] = [a, b]
        adjacency[a].append(index)
        adjacency[b].append(index)
        classes.setdefault(data["weight"], set()).add(index)
        index += 1
    coloring = [set(range(len(nodes)))] + [classes[c] for c in sorted(classes)]
    item = pynauty.Graph(number_of_vertices=index, adjacency_dict=adjacency, vertex_coloring=coloring)
    return (len(nodes), tuple((c, len(classes[c])) for c in sorted(classes)), pynauty.certificate(item))


def independent_pair_orbits(graph):
    pairs = {pair for pair in combinations(sorted(graph), 2) if not graph.has_edge(*pair)}
    automorphisms = list(nx.isomorphism.GraphMatcher(graph, graph).isomorphisms_iter())
    orbits = []
    while pairs:
        representative = min(pairs)
        orbit = {tuple(sorted((m[representative[0]], m[representative[1]]))) for m in automorphisms}
        orbits.append((representative, sorted(orbit)))
        pairs -= orbit
    return orbits


def core(graph, removed, triples=TRIPLES):
    result = nx.Graph()
    result.add_nodes_from(v for v in graph if v not in removed)
    for u, v in graph.edges:
        if u not in removed and v not in removed:
            result.add_edge(u, v, weight=R)
    for center, triple in zip(removed, triples):
        a, b, c, d = sorted(graph[center])
        for form, matching in zip(triple, (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c)))):
            for u, v in matching:
                result.add_edge(u, v, weight=add(ew(result, u, v), form))
    assert all(degree(result, u) == FULL for u in result)
    assert all(nonnegative(data["weight"]) for u, v, data in result.edges(data=True))
    return result


def twists(graph):
    nodes = sorted(graph)
    seen = set()
    for boundary in combinations(nodes, 4):
        boundary_set = set(boundary)
        components = [tuple(sorted(c)) for c in nx.connected_components(graph.subgraph(set(nodes) - boundary_set))]
        if len(components) < 2:
            continue
        components.sort()
        for mask in range(1, 1 << len(components)):
            if not mask & 1 or mask == (1 << len(components))-1:
                continue
            side = {u for i, component in enumerate(components) if mask >> i & 1 for u in component}
            for ordering in (boundary, (boundary[0], boundary[2], boundary[1], boundary[3]),
                             (boundary[0], boundary[3], boundary[1], boundary[2])):
                a, b, c, d = ordering
                sigma = {a: b, b: a, c: d, d: c}
                ds = []
                for vertex in ordering:
                    value = ZERO
                    for u in side:
                        value = add(value, ew(graph, vertex, u))
                    ds.append(value)
                twice_t = add(sub(ds[0], ds[1]), sub(ds[2], ds[3]))
                twice_w = sub(sub(ds[0], ds[1]), sub(ds[2], ds[3]))
                if any(x % 2 for x in twice_t + twice_w):
                    continue
                t, w = tuple(x//2 for x in twice_t), tuple(x//2 for x in twice_w)
                out = nx.Graph()
                out.add_nodes_from(nodes)
                for u, v, data in graph.edges(data=True):
                    if u in side and v in boundary_set:
                        v = sigma[v]
                    elif v in side and u in boundary_set:
                        u = sigma[u]
                    out.add_edge(u, v, weight=data["weight"])
                valid = True
                for u, v, delta in ((a, c, t), (b, d, neg(t)), (a, d, w), (b, c, neg(w))):
                    form = add(ew(out, u, v), delta)
                    if not nonnegative(form):
                        valid = False
                        break
                    if any(form):
                        out.add_edge(u, v, weight=form)
                    elif out.has_edge(u, v):
                        out.remove_edge(u, v)
                if not valid:
                    continue
                key = tuple((min(u, v), max(u, v), data["weight"]) for u, v, data in sorted(out.edges(data=True)))
                if key not in seen:
                    seen.add(key)
                    yield out, {"kind": "twist", "boundary": ordering, "side": sorted(side), "t": t, "w": w}


def normalize(counter):
    return tuple(sorted((form, count) for form, count in counter.items() if any(form) and count))


def factor_update(factor, numerator, denominator):
    counter = Counter(dict(factor))
    counter.update(numerator)
    counter.subtract(denominator)
    return normalize(counter)


def insertions(graph):
    for vertices in combinations(sorted(graph), 3):
        beta = [ew(graph, u, v) for u, v in combinations(vertices, 2)]
        if any(not any(form) for form in beta) or tuple(map(sum, zip(*beta))) != HALF:
            continue
        alpha = [sub(HALF, beta[2]), sub(HALF, beta[1]), sub(HALF, beta[0])]
        if any(not nonnegative(form) or not any(form) for form in alpha):
            continue
        out = graph.copy()
        out.remove_edges_from(combinations(vertices, 2))
        center = next(i for i in range(1, len(graph)+2) if i not in graph)
        for vertex, form in zip(vertices, alpha):
            out.add_edge(center, vertex, weight=form)
        yield out, alpha, beta, {"kind": "insert", "triangle": vertices, "center": center, "alpha": alpha, "beta": beta}


def contractions(graph):
    for center in sorted(graph):
        vertices = sorted(graph[center])
        if len(vertices) != 3:
            continue
        alpha = [ew(graph, center, v) for v in vertices]
        beta = [sub(HALF, alpha[2]), sub(HALF, alpha[1]), sub(HALF, alpha[0])]
        if any(not nonnegative(form) for form in beta):
            continue
        out = graph.copy()
        out.remove_node(center)
        for (u, v), form in zip(combinations(vertices, 2), beta):
            new = add(ew(out, u, v), form)
            if any(new):
                out.add_edge(u, v, weight=new)
        yield out, alpha, beta, {"kind": "contract", "center": center, "triangle": vertices, "alpha": alpha, "beta": beta}


def run(seconds, limit, maximum, minimum, tag):
    graphs = load_graphs()
    orbit = {label: independent_pair_orbits(graphs[label]) for label in (31, 35)}
    targets = {}
    for pair, members in orbit[35]:
        for swap in (False, True):
            ordered = TRIPLES[::-1] if swap else TRIPLES
            for p, q in product(permutations(range(3)), repeat=2):
                triples = (tuple(ordered[0][i] for i in p), tuple(ordered[1][i] for i in q))
                graph = core(graphs[35], pair, triples)
                targets.setdefault(canonical(graph), []).append((pair, swap, p, q, graph))
    states = []
    seen = {}
    queue = deque()
    moves = Counter()
    hit = None
    target_nonzero_factor = []
    started = time.monotonic()

    def add_state(graph, factor, parent, move, origin):
        nonlocal hit
        assert all(degree(graph, u) == FULL for u in graph)
        assert all(nonnegative(data["weight"]) for u, v, data in graph.edges(data=True))
        graph_key = canonical(graph)
        key = graph_key, factor
        if key in seen:
            return
        index = len(states)
        seen[key] = index
        states.append({"graph": graph, "factor": factor, "parent": parent, "move": move, "origin": origin})
        queue.append(index)
        if graph_key in targets:
            if not factor:
                hit = index
            else:
                target_nonzero_factor.append(index)

    for pair, members in orbit[31]:
        add_state(core(graphs[31], pair), (), None, None, pair)
    initial = len(states)
    stopped = None
    while queue and hit is None:
        if len(states) >= limit or time.monotonic()-started >= seconds:
            stopped = "state_or_time_limit"
            break
        index = queue.popleft()
        state = states[index]
        graph = state["graph"]
        for out, move in twists(graph):
            moves["twist"] += 1
            add_state(out, state["factor"], index, move, state["origin"])
        if len(graph) < maximum:
            for out, alpha, beta, move in insertions(graph):
                moves["insert"] += 1
                add_state(out, factor_update(state["factor"], alpha, beta), index, move, state["origin"])
        if len(graph) > minimum:
            for out, alpha, beta, move in contractions(graph):
                moves["contract"] += 1
                add_state(out, factor_update(state["factor"], beta, alpha), index, move, state["origin"])
        if index % 100 == 0:
            print(json.dumps({"processed": index+1, "states": len(states), "queue": len(queue),
                              "seconds": round(time.monotonic()-started, 3)}), flush=True)

    chain = []
    target_detail = None
    cursor = hit
    while cursor is not None:
        state = states[cursor]
        chain.append({"edges": encode(state["graph"]), "factor": state["factor"], "move": state["move"],
                      "origin": state["origin"]})
        cursor = state["parent"]
    if hit is not None:
        graph = states[hit]["graph"]
        pair, swap, p, q, target = targets[canonical(graph)][0]
        match = nx.isomorphism.GraphMatcher(graph, target, edge_match=lambda x, y: x["weight"] == y["weight"])
        assert match.is_isomorphic()
        target_detail = {"pair": pair, "block_swap": swap, "permutation": [p, q], "mapping": dict(match.mapping)}
    result = {
        "coordinate": ["r", "a", "b", "d", "e"], "corners": CORNERS,
        "domain": "r>=0; a,b>=0,a+b<=r; d,e>=0,d+e<=r; c=r-a-b,f=r-d-e",
        "class": "whole nonnegative triangle insertion with sum2r; compensated integer twists; safe contractions",
        "pair_orbit": {str(label): [{"representative": pair, "members": members} for pair, members in orbit[label]] for label in orbit},
        "initial_core_count": initial, "target_parameter_core_count": len(targets),
        "maximum_vertices": maximum, "minimum_vertices": minimum, "limit": limit, "seconds_limit": seconds,
        "state_count": len(states), "processed_count": len(states)-len(queue), "queue_remaining": len(queue),
        "exhausted": not queue and hit is None, "stopped": stopped, "hit": hit,
        "target_nonzero_factor": target_nonzero_factor, "move_count": dict(moves),
        "elapsed_seconds": time.monotonic()-started,
        "vertex_count_distribution": dict(sorted(Counter(len(s["graph"]) for s in states).items())),
        "chain": list(reversed(chain)), "target": target_detail,
        "state": [{"edges": encode(s["graph"]), "factor": s["factor"], "parent": s["parent"],
                   "move": s["move"], "origin": s["origin"]} for s in states],
    }
    path = WORK / f"double-transition-star-{tag}.json.gz"
    with gzip.open(path, "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {k: v for k, v in result.items() if k not in {"state", "chain", "pair_orbit"}}
    (WORK / f"double-transition-star-{tag}-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary), flush=True)


def analyze(tag):
    """Extract a lower-state obstruction from the completed stored closure."""
    path = WORK / f"double-transition-star-{tag}.json.gz"
    with gzip.open(path, "rt") as stream:
        result = json.load(stream)
    graphs = load_graphs()
    targets = {}
    for pair, members in independent_pair_orbits(graphs[35]):
        for swap in (False, True):
            ordered = TRIPLES[::-1] if swap else TRIPLES
            for p, q in product(permutations(range(3)), repeat=2):
                target = core(graphs[35], pair, (tuple(ordered[0][i] for i in p), tuple(ordered[1][i] for i in q)))
                targets[canonical(target)] = target
    def edge_signature(graph):
        return tuple(sorted(data["weight"] for u, v, data in graph.edges(data=True)))
    target_signatures = {edge_signature(graph) for graph in targets.values()}
    lower = [(i, state, decode(state["edges"])) for i, state in enumerate(result["state"])
             if len(decode(state["edges"])) == 8]
    queue = deque(decode(state["edges"]) for state in result["state"] if state["parent"] is None)
    twist_seen = {canonical(graph) for graph in queue}
    while queue:
        graph = queue.popleft()
        for out, move in twists(graph):
            key = canonical(out)
            if key not in twist_seen:
                twist_seen.add(key)
                queue.append(out)
    data = {
        "source_closure": path.name,
        "source_closure_exhausted": result["exhausted"],
        "target_parameter_core_count": len(targets),
        "target_edge_form_multiset_count": len(target_signatures),
        "lower_state_count": len(lower),
        "lower_edge_form_multiset_count": len({edge_signature(graph) for i, state, graph in lower}),
        "lower_state_with_target_edge_form_multiset": [
            i for i, state, graph in lower if edge_signature(graph) in target_signatures
        ],
        "initial_twist_closure_count": len(twist_seen),
        "star_generated_lower_state": [
            {"state": i, "origin": state["origin"], "factor": state["factor"]}
            for i, state, graph in lower if canonical(graph) not in twist_seen
        ],
    }
    (WORK / f"double-transition-star-{tag}-obstruction.json").write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps(data), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=180)
    parser.add_argument("--limit", type=int, default=15000)
    parser.add_argument("--maximum", type=int, default=10)
    parser.add_argument("--minimum", type=int, default=4)
    parser.add_argument("--tag", default="initial")
    parser.add_argument("--analyze-existing", action="store_true")
    args = parser.parse_args()
    if args.analyze_existing:
        analyze(args.tag)
    else:
        run(args.seconds, args.limit, args.maximum, args.minimum, args.tag)
