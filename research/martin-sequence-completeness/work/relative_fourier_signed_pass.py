"""One static extension by twists excluded by the old positive-side filter.

uv run --with networkx --with pynauty <this-file>
Only the saved 10,000 old states are expanded. New outputs are never expanded.
"""

from collections import Counter
import gzip
import hashlib
from itertools import combinations
import json
from pathlib import Path
import time

import networkx as nx

from relative_fourier_meet import canonical, one_twist, positive, strict_cuts, substitute
import weighted_symmetry as symmetry


WORK = Path(__file__).resolve().parent
OLD_PATH = WORK / 'relative-fourier-meet.json.gz'
NEW_PATH = WORK / 'relative-fourier-signed-pass.json.gz'
SECONDS = 60
NEW_LIMIT = 20000


def decode(row):
    graph = nx.Graph()
    for u, v, form in row['edges']:
        graph.add_edge(u, v, weight=tuple(form))
    return graph


def gamma_key(row):
    return tuple((tuple(form), power) for form, power in row['gamma'])


def component_masks(outside, adjacency):
    parts = []
    pending = outside
    while pending:
        frontier = pending & -pending
        part = 0
        while frontier:
            bit = frontier & -frontier
            frontier ^= bit
            if part & bit:
                continue
            part |= bit
            frontier |= adjacency[bit.bit_length() - 1] & outside & ~part
        parts.append(part)
        pending &= ~part
    return parts


def excluded_twists(graph, state_index, deadline, progress):
    """Cursor tokens order (old state, boundary, union mask, ordering).

    A saved token is inclusive: resumption starts at that token. The frontier
    contains old-state indices only. Boundary and component ordering are fixed.
    """
    nodes = sorted(graph)
    location = {v: j for j, v in enumerate(nodes)}
    adjacency = [0] * len(nodes)
    unsafe = 0
    for u, v, data in graph.edges(data=True):
        i, j = location[u], location[v]
        adjacency[i] |= 1 << j
        adjacency[j] |= 1 << i
        if not positive(data['weight']):
            unsafe |= (1 << i) | (1 << j)
    for boundary_index, boundary_indices in enumerate(combinations(range(len(nodes)), 4)):
        progress['next_scan_token'] = (state_index, boundary_index, 0, 0)
        if time.monotonic() >= deadline:
            progress['deadline_reached'] = True
            return
        boundary_mask = sum(1 << j for j in boundary_indices)
        outside = ((1 << len(nodes)) - 1) ^ boundary_mask
        parts = component_masks(outside, adjacency)
        if len(parts) < 2:
            continue
        boundary = tuple(nodes[j] for j in boundary_indices)
        for mask in range(1, 1 << len(parts)):
            if not mask & 1 or mask == (1 << len(parts)) - 1:
                continue
            side_mask = 0
            for j, part in enumerate(parts):
                if mask >> j & 1:
                    side_mask |= part
            # A shore passes the old filter iff no bad edge meets it.
            if not (side_mask & unsafe and (outside ^ side_mask) & unsafe):
                continue
            side = {nodes[j] for j in range(len(nodes)) if side_mask >> j & 1}
            orders = (boundary, (boundary[0], boundary[2], boundary[1], boundary[3]),
                      (boundary[0], boundary[3], boundary[1], boundary[2]))
            for ordering_index, order in enumerate(orders):
                progress['next_scan_token'] = (state_index, boundary_index, mask, ordering_index)
                if time.monotonic() >= deadline:
                    progress['deadline_reached'] = True
                    return
                output, move = one_twist(graph, side, order)
                move['excluded_positive_side_filter'] = True
                move['scan_token'] = progress['next_scan_token']
                yield output, move
                progress['next_scan_token'] = (state_index, boundary_index, mask, ordering_index + 1)
    progress['next_scan_token'] = (state_index + 1, 0, 0, 0)


def exact_edges(graph):
    return {frozenset((u, v)): data['weight'] for u, v, data in graph.edges(data=True)}


def validate_hit(hit, old_rows, new_rows):
    """Rebuild both Fourier seeds and every twist; check all path cuts."""
    with gzip.open(WORK / 'relative-fourier-initial.json.gz', 'rt') as stream:
        static = json.load(stream)
    chains = []
    for endpoint in (hit['first'], hit['second']):
        chain = []
        ref = endpoint
        while ref is not None:
            row = (old_rows if ref['archive'] == 'old' else new_rows)[ref['index']]
            chain.append((ref, row))
            if ref['archive'] == 'new':
                ref = row['parent']
            else:
                parent = row['parent']
                ref = None if parent is None else {'archive': 'old', 'index': parent}
        chain.reverse()
        root = chain[0][1]
        seed = root['seed']
        family = static['graph'][seed['source']]['family'][seed['family_index']]
        graph = nx.Graph()
        for u, v, form in family['output_edges']:
            value = substitute(form, seed['allocation_assignment'], seed['parameter_frame'])
            if any(value):
                graph.add_edge(u, v, weight=value)
        expected_gamma = tuple(sorted((substitute(form, seed['allocation_assignment'], seed['parameter_frame']), power)
                                      for form, power in family['gamma_new_over_old']))
        assert exact_edges(graph) == exact_edges(decode(root))
        for position, (ref, row) in enumerate(chain):
            saved = decode(row)
            if position:
                move = row['move']
                graph, _ = one_twist(graph, set(move['interior_side']), tuple(move['boundary_order']))
                assert exact_edges(graph) == exact_edges(saved)
            assert gamma_key(row) == expected_gamma
            assert all(symmetry.degree(saved, v) == (4, 4, 4) for v in saved)
            assert strict_cuts(saved)[0]
        chains.append({'reference': [ref for ref, _ in chain], 'seed': seed,
                       'gamma': expected_gamma, 'every_step_rebuilt': True, 'every_cut_checked': True})
    assert chains[0]['gamma'] == chains[1]['gamma']
    return chains


def main():
    started = time.monotonic()
    deadline = started + SECONDS
    original_bytes = OLD_PATH.read_bytes()
    old_digest = hashlib.sha256(original_bytes).hexdigest()
    old = json.loads(gzip.decompress(original_bytes))
    old_rows = old['state']
    assert len(old_rows) == 10000 and old['hit'] is None
    labels = sorted({row['label'] for row in old_rows})
    seen = {}
    graphs = []
    for index, row in enumerate(old_rows):
        graph = decode(row)
        graphs.append(graph)
        seen[(canonical(graph), gamma_key(row), row['label'])] = {'archive': 'old', 'index': index}
    indexed_seconds = time.monotonic() - started
    new_rows = []
    count = Counter()
    hit = None
    progress = {'next_scan_token': (0, 0, 0, 0), 'deadline_reached': False}
    completed_old_states = 0
    stop = 'exhausted_static_source'
    for index, (row, graph) in enumerate(zip(old_rows, graphs)):
        gamma = gamma_key(row)
        for output, move in excluded_twists(graph, index, deadline, progress):
            count['additional_labeled_twist'] += 1
            assert all(symmetry.degree(output, v) == (4, 4, 4) for v in output)
            graph_key = canonical(output)
            key = (graph_key, gamma, row['label'])
            ref = seen.get(key)
            if ref is None:
                ref = {'archive': 'new', 'index': len(new_rows)}
                new_rows.append({'label': row['label'], 'gamma': gamma, 'edges': symmetry.encode(output),
                                 'parent': {'archive': 'old', 'index': index}, 'move': move,
                                 'cut_convergence': 'inherited by signed compensated-twist theorem'})
                seen[key] = ref
            else:
                count['duplicate_output'] += 1
            opposite = next(label for label in labels if label != row['label'])
            matched = seen.get((graph_key, gamma, opposite))
            if matched is not None:
                other = (old_rows if matched['archive'] == 'old' else new_rows)[matched['index']]
                hit = {'first': matched, 'second': ref, 'gamma_equal': True,
                       'isomorphism': symmetry.isomorphism(decode(other), output)}
                assert hit['isomorphism'] is not None
                stop = 'hit'
            # The yielded candidate has been consumed even if the generator is
            # closed here; advance its inclusive resume token explicitly.
            token = list(move['scan_token'])
            token[3] += 1
            progress['next_scan_token'] = tuple(token)
            if hit is not None or len(new_rows) >= NEW_LIMIT or time.monotonic() >= deadline:
                if hit is None:
                    stop = 'new_state_limit' if len(new_rows) >= NEW_LIMIT else 'time_limit'
                break
        if hit is not None or len(new_rows) >= NEW_LIMIT or time.monotonic() >= deadline:
            if hit is None:
                stop = 'new_state_limit' if len(new_rows) >= NEW_LIMIT else 'time_limit'
            break
        completed_old_states += 1
    search_seconds = time.monotonic() - started
    if hit is not None:
        hit['validated_chain'] = validate_hit(hit, old_rows, new_rows)
    assert hashlib.sha256(OLD_PATH.read_bytes()).hexdigest() == old_digest
    report = {
        'scope': 'One static pass over the saved old states; new outputs are never expanded',
        'additional_move_class': 'Compensated twists for which neither interior shore passes the old full-cone-positive incident-edge filter',
        'analytic_basis': 'signed-period-move.md, Signed compensated twist; no new per-output cut enumeration',
        'old_archive': OLD_PATH.name, 'old_sha256': old_digest, 'old_state_count': len(old_rows),
        'old_parameter_frame_scope': old['scope'],
        'seconds_limit': SECONDS, 'new_state_limit': NEW_LIMIT,
        'seconds': search_seconds, 'old_index_seconds': indexed_seconds,
        'completed_old_state_count': completed_old_states,
        'new_state_count': len(new_rows), 'new_state_count_by_source': dict(Counter(row['label'] for row in new_rows)),
        'count': dict(count), 'stop': stop, 'hit': hit,
        'next_scan_token': progress['next_scan_token'],
        'cursor_convention': 'Inclusive (old_state_index, lexicographic_boundary_index, component_union_mask, ordering_index); skip all earlier nested-loop tokens. Components ordered by least vertex; ordering index 0,1,2. Index 3 advances past that mask.',
        'state': new_rows,
    }
    with gzip.open(NEW_PATH, 'wt') as stream:
        json.dump(report, stream, separators=(',', ':'))
    print(json.dumps({key: value for key, value in report.items() if key != 'state'}, indent=2))


if __name__ == '__main__':
    main()
