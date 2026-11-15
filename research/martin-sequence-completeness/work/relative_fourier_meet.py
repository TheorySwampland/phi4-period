"""A bounded twist-only meet from the two-auxiliary relative Fourier seeds.

uv run --with networkx --with pynauty <this-file>
No new star insertion, contraction, or Fourier replacement is performed.
"""

from collections import Counter, deque
import gzip
from itertools import combinations, permutations
import json
from pathlib import Path
import time

import networkx as nx
import pynauty

import weighted_symmetry as symmetry


WORK = Path(__file__).resolve().parent
FULL = (4, 4, 4)
LIMIT = 10000
SECONDS = 60


def positive(form):
    return min(form) >= 0 and any(form)


def canonical(graph):
    nodes = sorted(graph)
    location = {v: j for j, v in enumerate(nodes)}
    adjacency = {j: [] for j in range(len(nodes))}
    colors = {('vertex', ()): set(range(len(nodes)))}
    for j, (u, v, data) in enumerate(graph.edges(data=True), len(nodes)):
        a, b = location[u], location[v]
        adjacency[j] = [a, b]
        adjacency[a].append(j)
        adjacency[b].append(j)
        colors.setdefault(('edge', data['weight']), set()).add(j)
    item = pynauty.Graph(number_of_vertices=len(adjacency), adjacency_dict=adjacency,
                        vertex_coloring=[colors[color] for color in sorted(colors)])
    return tuple((color, len(colors[color])) for color in sorted(colors)), pynauty.certificate(item)


def substitute(form, assignment, frame):
    value = list(form[:3])
    for j in range(2):
        value[assignment[j]] += form[3 + j]
    return tuple(value[j] for j in frame)


def strict_cuts(graph):
    """Exact full-positive-cone test, with complementary cuts identified."""
    vertices = sorted(graph)[:-1]
    cuts = [(0, 0, 0)] * (1 << len(vertices))
    weights = [[symmetry.edge_weight(graph, u, v) for v in vertices] for u in vertices]
    count = 0
    for mask in range(1, len(cuts)):
        bit = mask & -mask
        j = bit.bit_length() - 1
        rest = mask ^ bit
        internal = [0, 0, 0]
        remaining = rest
        while remaining:
            other_bit = remaining & -remaining
            k = other_bit.bit_length() - 1
            for p in range(3):
                internal[p] += weights[j][k][p]
            remaining ^= other_bit
        cut = tuple(cuts[rest][p] + 4 - 2 * internal[p] for p in range(3))
        cuts[mask] = cut
        if 2 <= mask.bit_count() <= len(graph) - 2:
            count += 1
            if not positive(tuple(value - 4 for value in cut)):
                return False, count
    return True, count


def one_twist(graph, side, order):
    a, b, c, d = order
    sigma = {a: b, b: a, c: d, d: c}
    degree = []
    for v in order:
        value = (0, 0, 0)
        for u in side:
            value = symmetry.add(value, symmetry.edge_weight(graph, u, v))
        degree.append(value)
    t = symmetry.half(symmetry.add(symmetry.sub(degree[0], degree[1]), symmetry.sub(degree[2], degree[3])))
    w = symmetry.half(symmetry.sub(symmetry.sub(degree[0], degree[1]), symmetry.sub(degree[2], degree[3])))
    output = nx.Graph()
    output.add_nodes_from(graph)
    for u, v, data in graph.edges(data=True):
        if u in side and v in sigma:
            v = sigma[v]
        elif v in side and u in sigma:
            u = sigma[u]
        output.add_edge(u, v, weight=data['weight'])
    for u, v, delta in ((a, c, t), (b, d, symmetry.neg(t)), (a, d, w), (b, c, symmetry.neg(w))):
        total = symmetry.add(symmetry.edge_weight(output, u, v), delta)
        if any(total):
            output.add_edge(u, v, weight=total)
        elif output.has_edge(u, v):
            output.remove_edge(u, v)
    return output, {'boundary_order': order, 'interior_side': sorted(side),
                    'shift_ac_minus_bd': t, 'shift_ad_minus_bc': w}


def twists(graph, deadline):
    nodes = set(graph)
    emitted = set()
    for boundary in combinations(sorted(nodes), 4):
        if time.monotonic() >= deadline:
            return
        outside = nodes - set(boundary)
        parts = sorted(tuple(sorted(part)) for part in nx.connected_components(graph.subgraph(outside)))
        if len(parts) < 2:
            continue
        for mask in range(1, 1 << len(parts)):
            if not mask & 1 or mask == (1 << len(parts)) - 1:
                continue
            side = set().union(*(set(parts[j]) for j in range(len(parts)) if mask >> j & 1))
            local_positive = lambda shore: all(positive(data['weight']) for u, v, data in graph.edges(data=True)
                                                if u in shore or v in shore)
            if not local_positive(side):
                side = outside - side
                if not local_positive(side):
                    continue
            # Complementary-side twists differ by a global boundary relabeling.
            for order in (boundary, (boundary[0], boundary[2], boundary[1], boundary[3]),
                          (boundary[0], boundary[3], boundary[1], boundary[2])):
                output, move = one_twist(graph, side, order)
                key = tuple((min(u, v), max(u, v), data['weight'])
                            for u, v, data in sorted(output.edges(data=True)))
                if key not in emitted:
                    emitted.add(key)
                    yield output, move


def main():
    started = time.monotonic()
    deadline = started + SECONDS
    with gzip.open(WORK / 'relative-fourier-initial.json.gz', 'rt') as stream:
        source = json.load(stream)
    states, seed_record = [], []
    seen = {}
    queue = deque()
    hit = None
    counts = Counter()

    def insert(graph, gamma, label, parent=None, move=None, seed=None):
        nonlocal hit
        key = (canonical(graph), gamma)
        old = seen.get((key, label))
        if old is not None:
            return old
        if len(states) >= LIMIT:
            return None
        assert len(graph) == 11
        assert all(symmetry.degree(graph, v) == FULL for v in graph)
        valid, cut_count = strict_cuts(graph)
        counts['cut_checked_candidate'] += 1
        if not valid:
            counts['cut_rejected_candidate'] += 1
            return None
        index = len(states)
        states.append({'graph': graph, 'gamma': gamma, 'label': label,
                       'parent': parent, 'move': move, 'seed': seed, 'checked_cut_count': cut_count})
        seen[(key, label)] = index
        queue.append(index)
        other_label = next(name for name in source['graph'] if name != label)
        other = seen.get((key, other_label))
        if other is not None:
            hit = {'first': other, 'second': index,
                   'isomorphism': symmetry.isomorphism(states[other]['graph'], graph),
                   'gamma_equal': True}
            assert hit['isomorphism'] is not None
        return index

    for label, data in source['graph'].items():
        for family_index, row in enumerate(data['family']):
            if len(row['positive_allocation_index']) != 3:
                continue
            for assignment in permutations(range(3)):
                for frame in permutations(range(3)):
                    graph = nx.Graph()
                    for u, v, form in row['output_edges']:
                        value = substitute(form, assignment, frame)
                        if any(value):
                            graph.add_edge(u, v, weight=value)
                    gamma = tuple(sorted((substitute(form, assignment, frame), power)
                                         for form, power in row['gamma_new_over_old']))
                    seed = {'source': label, 'family_index': family_index,
                            'allocation_assignment': assignment, 'parameter_frame': frame}
                    index = insert(graph, gamma, label, seed=seed)
                    seed_record.append({**seed, 'state': index, 'edges': symmetry.encode(graph), 'gamma': gamma})
    seed_classes = len(states)
    # Alternate the two sides after initialization, then use the common queue.
    queues = [deque(i for i in queue if states[i]['label'] == label) for label in source['graph']]
    queue.clear()
    while any(queues):
        for item in queues:
            if item:
                queue.append(item.popleft())
    processed = 0
    while queue and hit is None and len(states) < LIMIT and time.monotonic() < deadline:
        index = queue.popleft()
        row = states[index]
        for output, move in twists(row['graph'], deadline):
            counts['labeled_twist'] += 1
            insert(output, row['gamma'], row['label'], parent=index, move=move)
            if hit is not None or len(states) >= LIMIT or time.monotonic() >= deadline:
                break
        processed += 1
    stopped = 'hit' if hit else ('state_limit' if len(states) >= LIMIT else ('time_limit' if queue else 'exhausted'))
    report = {
        'scope': 'q=3 ell=(a,b,c), all 6 assignments and all 6 parameter frames; compensated twists only',
        'domain': 'a,b,c>0; local patch exponents positive, exterior exponents may be signed',
        'gamma_orientation': 'P_state=Gamma_counter * P_original_in_recorded_parameter_frame',
        'seconds': time.monotonic() - started, 'seconds_limit': SECONDS, 'state_limit': LIMIT,
        'seed_count': len(seed_record), 'seed_class_count': seed_classes,
        'state_count': len(states), 'state_count_by_source': dict(Counter(row['label'] for row in states)),
        'processed': processed, 'queue_remaining': len(queue), 'stop': stopped,
        'count': dict(counts), 'hit': hit, 'seed': seed_record,
        'state': [{**{key: value for key, value in row.items() if key != 'graph'},
                   'edges': symmetry.encode(row['graph'])} for row in states],
    }
    with gzip.open(WORK / 'relative-fourier-meet.json.gz', 'wt') as stream:
        json.dump(report, stream, separators=(',', ':'))
    print(json.dumps({key: value for key, value in report.items() if key not in ('seed', 'state')}, indent=2))


if __name__ == '__main__':
    main()
