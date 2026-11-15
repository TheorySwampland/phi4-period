"""Search exact two-edge partial-diagonal certificates for exceptional pairs.

Run with uv run --with networkx --with pynauty <this-file>.
The certificate is equality of the unordered pair of polynomial products
{a*d, b*c}, where Psi=a*x*y+b*x+c*y+d.
"""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import time

import networkx as nx
import pynauty

from exceptional_pair import load_graphs


WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"
START = time.monotonic()
LIMIT = 180


def guard():
    if time.monotonic() - START > LIMIT:
        raise TimeoutError("180-second exploration cap reached")


def project(mask, first, second):
    low, high = sorted((first, second))
    mask = (mask & ((1 << high) - 1)) | ((mask >> (high + 1)) << high)
    return (mask & ((1 << low) - 1)) | ((mask >> (low + 1)) << low)


def binary_rank(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            bit = vector.bit_length() - 1
            if bit in pivots:
                vector ^= pivots[bit]
            else:
                pivots[bit] = vector
                break
    return len(pivots)


def cycle_space(graph, edges):
    index = {edge: i for i, edge in enumerate(edges)}
    basis = []
    for cycle in nx.cycle_basis(graph):
        vector = 0
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            vector ^= 1 << index[tuple(sorted((a, b)))]
        basis.append(vector)
    code = [0]
    for vector in basis:
        code += [word ^ vector for word in code]
    return code


def factors(code, edge_count):
    """Nonconstant irreducible Psi factors, as circuit hypergraphs."""
    circuits = []
    for word in sorted(set(code) - {0}, key=lambda x: (x.bit_count(), x)):
        if not any((prior & word) == prior for prior in circuits):
            circuits.append(word)
    parent = list(range(edge_count))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for circuit in circuits:
        members = [i for i in range(edge_count) if circuit >> i & 1]
        for member in members[1:]:
            parent[find(member)] = find(members[0])
    parts = defaultdict(list)
    for circuit in circuits:
        member = (circuit & -circuit).bit_length() - 1
        parts[find(member)].append(circuit)
    result = []
    for words in parts.values():
        support = 0
        for word in words:
            support |= word
        profile = (
            support.bit_count(),
            binary_rank(words),
            tuple(sorted(Counter(word.bit_count() for word in words).items())),
        )
        result.append((support, tuple(sorted(words)), profile))
    return tuple(result)


def marked_representatives(graph):
    automorphisms = list(nx.isomorphism.GraphMatcher(graph, graph).isomorphisms_iter())
    seen = set()
    for vertex in sorted(graph):
        h = graph.copy()
        h.remove_node(vertex)
        edges = sorted(tuple(sorted(edge)) for edge in h.edges())
        for selected in combinations(edges, 2):
            key = (vertex, selected)
            if key in seen:
                continue
            orbit = {
                (
                    perm[vertex],
                    tuple(sorted(tuple(sorted((perm[a], perm[b]))) for a, b in selected)),
                )
                for perm in automorphisms
            }
            seen.update(orbit)
            yield vertex, selected, len(orbit)


def make_state(graph, vertex, selected, orbit_size):
    h = graph.copy()
    h.remove_node(vertex)
    edges = sorted(tuple(sorted(edge)) for edge in h.edges())
    code = cycle_space(h, edges)
    e, f = (edges.index(edge) for edge in selected)
    mask_e, mask_f = 1 << e, 1 << f
    ground = [edge for i, edge in enumerate(edges) if i not in (e, f)]
    minor_code = (
        [project(word, e, f) for word in code if not word & (mask_e | mask_f)],
        [project(word, e, f) for word in code if not word & mask_e],
        [project(word, e, f) for word in code if not word & mask_f],
        [project(word, e, f) for word in code],
    )
    a, b, c, d = (factors(words, len(ground)) for words in minor_code)
    ranks = [binary_rank(words) for words in minor_code]
    if ranks != [6, 7, 7, 8]:
        raise ValueError(("A zero or rank-degenerate coefficient needs separate treatment", vertex, selected, ranks))
    layers = (a + d, b + c)
    layer_profile = tuple(
        sorted(tuple(sorted(factor[2] for factor in layer)) for layer in layers)
    )
    degree_profile = []
    for edge in range(len(ground)):
        degree_profile.append(tuple(sorted(
            sum(bool(support >> edge & 1) for support, _, _ in layer)
            for layer in layers
        )))
    return {
        "vertex": vertex,
        "selected": selected,
        "orbit_size": orbit_size,
        "ground": ground,
        "layers": layers,
        "profile": (layer_profile, tuple(sorted(degree_profile))),
        "minor_cycle_rank": ranks,
    }


def hypergraph(state):
    n = len(state["ground"])
    adjacency = {i: [] for i in range(n)}
    classes = defaultdict(set)
    classes[("edge",)].update(range(n))
    index = n

    def add(color, neighbors):
        nonlocal index
        vertex = index
        index += 1
        classes[color].add(vertex)
        adjacency[vertex] = list(neighbors)
        for other in neighbors:
            adjacency[other].append(vertex)
        return vertex

    for layer in state["layers"]:
        layer_vertex = add(("layer",), [])
        for support, circuits, profile in layer:
            factor_vertex = add(("factor", support.bit_count(), profile[1]), [layer_vertex])
            for circuit in circuits:
                members = [edge for edge in range(n) if circuit >> edge & 1]
                add(("circuit", len(members)), [factor_vertex] + members)
    keys = sorted(classes)
    graph = pynauty.Graph(
        number_of_vertices=index,
        adjacency_dict=adjacency,
        vertex_coloring=[classes[key] for key in keys],
    )
    color_profile = tuple((key, len(classes[key])) for key in keys)
    return graph, adjacency, color_profile


def certificate(state):
    graph, _, color_profile = hypergraph(state)
    return color_profile, pynauty.certificate(graph)


def witness(first, second):
    g1, a1, _ = hypergraph(first)
    g2, a2, _ = hypergraph(second)
    labels1, labels2 = pynauty.canon_label(g1), pynauty.canon_label(g2)
    mapping = dict(zip(labels1, labels2))
    if any(set(map(mapping.get, neighbors)) != set(a2[mapping[v]])
           for v, neighbors in a1.items()):
        raise AssertionError("Canonical-label direction needs correction")
    n = len(first["ground"])
    assert all(mapping[e] < n for e in range(n))
    return [
        [first["ground"][edge], second["ground"][mapping[edge]]]
        for edge in range(n)
    ]


def main():
    graphs = load_graphs()
    states = {}
    for label, graph in graphs.items():
        entries = []
        for vertex, selected, orbit_size in marked_representatives(graph):
            guard()
            entries.append(make_state(graph, vertex, selected, orbit_size))
        states[label] = entries
        print(label, "representatives", len(entries),
              "raw", sum(item["orbit_size"] for item in entries), flush=True)

    result = []
    for left, right in ((30, 36), (31, 35)):
        left_profiles, right_profiles = defaultdict(list), defaultdict(list)
        for state in states[left]:
            left_profiles[state["profile"]].append(state)
        for state in states[right]:
            right_profiles[state["profile"]].append(state)
        shared = set(left_profiles) & set(right_profiles)
        left_index = defaultdict(list)
        count_left = count_right = 0
        for profile in shared:
            for state in left_profiles[profile]:
                guard()
                left_index[certificate(state)].append(state)
                count_left += 1
        matches = []
        for profile in shared:
            for second in right_profiles[profile]:
                guard()
                count_right += 1
                for first in left_index.get(certificate(second), []):
                    matches.append({
                        "decompletion": [first["vertex"], second["vertex"]],
                        "selected_edge": [first["selected"], second["selected"]],
                        "remaining_edge_map": witness(first, second),
                        "meaning": "Exact unordered equality of polynomial products {ad,bc}",
                    })
        result.append({
            "pair": [left, right],
            "representative_count": [len(states[left]), len(states[right])],
            "shared_coarse_profile_count": len(shared),
            "canonicalized_state_count": [count_left, count_right],
            "exact_product_pair_match": matches,
        })
        print(left, right, "shared profiles", len(shared),
              "canon", count_left, count_right, "matches", len(matches), flush=True)
    report = {
        "purpose": "Exact all-index two-edge partial-diagonal certificate search",
        "source": str(SOURCE.relative_to(WORK)),
        "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
        "runtime_seconds": time.monotonic() - START,
        "runtime_cap_seconds": LIMIT,
        "complete": True,
        "raw_marked_state_count_per_graph": 1200,
        "representative_count": {str(k): len(v) for k, v in states.items()},
        "minor_cycle_rank_order": ["a", "b", "c", "d"],
        "all_minor_cycle_rank": [6, 7, 7, 8],
        "coarse_profile": {
            str(label): [
                {
                    "decompletion": state["vertex"],
                    "selected_edge": state["selected"],
                    "automorphism_orbit_size": state["orbit_size"],
                    "profile": repr(state["profile"]),
                }
                for state in entries
            ]
            for label, entries in states.items()
        },
        "pair": result,
        "scope": "All decompletions and two-edge choices, under a common permutation of remaining edges; permits swapping products",
    }
    (WORK / "two-edge-mutation.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
