"""One static inverse-Fourier pattern pass over two immutable saved archives.

No new output is expanded and no cut inequality is recomputed. The local
factorization theorem supplies the inverse identity and its convergence.
"""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import time

import networkx as nx

from exceptional_pair import first_reduction, load_graphs, permuted
from relative_fourier_meet import canonical, positive
from weighted_symmetry import add, degree, edge_weight, encode, isomorphism


WORK = Path(__file__).resolve().parent
SOURCE_NAMES = ('relative-fourier-meet.json.gz', 'relative-fourier-signed-pass.json.gz')
EXPECTED_COUNTS = (10000, 12746)
R = (1, 1, 1)
HALF = (2, 2, 2)
FULL = (4, 4, 4)
UNITS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def gamma_key(value):
    counter = Counter()
    for form, power in value:
        counter[tuple(form)] += power
    return tuple(sorted((form, power) for form, power in counter.items() if power))


SEED_GAMMA = gamma_key([(form, 1) for form in UNITS] +
                       [(tuple(2-x for x in form), -1) for form in UNITS])


def decode(row):
    graph = nx.Graph()
    for u, v, form in row['edges']:
        graph.add_edge(u, v, weight=tuple(form))
    return graph


def replace_pattern(graph, triangle, apex, terminal, ell):
    result = graph.copy()
    result.remove_nodes_from(triangle)
    center = min(triangle)
    result.add_node(center)
    for vertex in (apex, *terminal):
        result.add_edge(center, vertex, weight=R)
    correction = []
    for i in range(3):
        j, k = [j for j in range(3) if j != i]
        u, v = terminal[j], terminal[k]
        value = add(edge_weight(result, u, v), ell[i])
        if any(value):
            result.add_edge(u, v, weight=value)
        elif result.has_edge(u, v):
            result.remove_edge(u, v)
        correction.append([u, v, ell[i]])
    assert len(result) == len(graph)-2 == 9
    assert all(degree(result, vertex) == FULL for vertex in result)
    return result, {'kind': 'inverse_relative_fourier_star',
                    'removed_triangle': list(triangle), 'common_apex': apex,
                    'ordered_terminal': list(terminal), 'ordered_ell': list(ell),
                    'replacement_center': center,
                    'boundary_exponent_added': correction,
                    'gamma_added': [(tuple(2-x for x in form), 1) for form in ell] +
                                   [(form, -1) for form in ell]}


def main(args):
    assert 0 < args.seconds <= 60
    output_path = WORK/args.output
    assert not output_path.exists(), 'Use a distinct output path; do not silently rerun a saved pass.'
    proof_paths = [WORK/'relative-fourier-factorization.md', WORK/'relative-fourier-factorization.json']
    assert all(path.exists() for path in proof_paths), 'The saved factorization proof is required.'
    started = time.monotonic()
    deadline = started + args.seconds
    archives = []
    for name, expected in zip(SOURCE_NAMES, EXPECTED_COUNTS):
        path = WORK/name
        raw = path.read_bytes()
        document = json.loads(gzip.decompress(raw))
        assert len(document['state']) == expected
        archives.append({'path': path, 'sha256': sha256(raw).hexdigest(), 'document': document})
    old_rows = archives[0]['document']['state']
    seed_cache = {}

    def old_seed(index):
        trail = []
        while index not in seed_cache:
            row = old_rows[index]
            trail.append(index)
            if row['seed'] is not None:
                seed = row['seed']
                break
            assert isinstance(row['parent'], int)
            index = row['parent']
        else:
            seed = seed_cache[index]
        for vertex in trail:
            seed_cache[vertex] = seed
        return seed

    def seed_for(archive_index, state_index):
        if archive_index == 0:
            return old_seed(state_index)
        parent = archives[archive_index]['document']['state'][state_index]['parent']
        assert parent['archive'] == 'old'
        return old_seed(parent['index'])

    target_bucket = {}
    graphs = load_graphs()
    for label, removed in ((31, 3), (35, 1)):
        core = first_reduction(graphs[label], removed)
        for frame in permutations(range(3)):
            target = permuted(core, frame)
            target_bucket.setdefault(canonical(target), []).append(
                {'label': f'K{label},{removed}', 'parameter_frame': frame, 'graph': target})

    counts = Counter()
    classes = []
    seen = {}
    moves = []
    completed = [0]*len(archives)
    hit = None
    hit_count = 0
    stop = 'exhausted_static_source'
    cursor = (0, 0, 0, 0)
    interrupted = False
    for archive_index, archive in enumerate(archives):
        for state_index, row in enumerate(archive['document']['state']):
            cursor = (archive_index, state_index, 0, 0)
            if time.monotonic() >= deadline:
                interrupted = True
                break
            graph = decode(row)
            assert len(graph) == 11
            eligible = sorted(vertex for vertex in graph if graph.degree(vertex) == 4)
            adjacency = {vertex: set(graph[vertex]) for vertex in eligible}
            for triangle_index, triangle in enumerate(combinations(eligible, 3)):
                cursor = (archive_index, state_index, triangle_index, 0)
                if time.monotonic() >= deadline:
                    interrupted = True
                    break
                if any(edge_weight(graph, u, v) != R for u, v in combinations(triangle, 2)):
                    continue
                counts['all_r_degree_four_triangle'] += 1
                triangle_set = set(triangle)
                external = [adjacency[vertex]-triangle_set for vertex in triangle]
                assert all(len(neighbors) == 2 for neighbors in external)
                common = sorted(set.intersection(*external))
                for apex_index, apex in enumerate(common):
                    cursor = (archive_index, state_index, triangle_index, apex_index)
                    terminal = tuple(next(iter(neighbors-{apex})) for neighbors in external)
                    if len(set(terminal)) != 3:
                        continue
                    ell = tuple(edge_weight(graph, vertex, apex) for vertex in triangle)
                    if not all(positive(form) for form in ell):
                        continue
                    if tuple(map(sum, zip(*ell))) != R:
                        continue
                    if any(edge_weight(graph, vertex, x) != tuple(2-v for v in form)
                           for vertex, x, form in zip(triangle, terminal, ell)):
                        continue
                    # Three nonzero nonnegative integer triples with total
                    # coefficient mass three are precisely the three units.
                    assert sorted(ell) == sorted(UNITS)
                    incoming = gamma_key(row['gamma'])
                    assert incoming == SEED_GAMMA
                    reduced, pattern = replace_pattern(graph, triangle, apex, terminal, ell)
                    final_gamma = gamma_key(list(incoming)+pattern['gamma_added'])
                    assert final_gamma == ()
                    counts['accepted_inverse_pattern'] += 1
                    key = canonical(reduced)
                    class_index = seen.get((key, final_gamma))
                    matches = target_bucket.get(key, [])
                    if class_index is None:
                        class_index = len(classes)
                        seen[(key, final_gamma)] = class_index
                        classes.append({'edges': encode(reduced), 'gamma': final_gamma,
                                        'matching_initial': [
                                            {'label': item['label'], 'parameter_frame': item['parameter_frame'],
                                             'isomorphism': isomorphism(reduced, item['graph'])}
                                            for item in matches],
                                        'novel_relative_to_initial_frames': not bool(matches),
                                        'first_move_by_source': {}, 'occurrence_count': 0})
                        assert all(match['isomorphism'] is not None for match in classes[-1]['matching_initial'])
                    item = classes[class_index]
                    reference = {'archive': archive['path'].name, 'index': state_index}
                    move_index = len(moves)
                    record = {'parent': reference, 'source_label': row['label'],
                              'source_seed': seed_for(archive_index, state_index),
                              'pattern': pattern, 'reduced_class': class_index,
                              'gamma_before': incoming, 'gamma_after': final_gamma}
                    moves.append(record)
                    item['occurrence_count'] += 1
                    opposite_matches = [match for match in matches if match['label'] != row['label']]
                    if opposite_matches:
                        hit_count += 1
                        target = opposite_matches[0]
                        hit = {'kind': 'opposite_initial_core', 'move': move_index,
                               'target_label': target['label'], 'target_frame': target['parameter_frame'],
                               'isomorphism': isomorphism(reduced, target['graph']), 'gamma_equal': True}
                        assert hit['isomorphism'] is not None
                        stop = 'opposite_initial_hit'
                        interrupted = True
                    other_source = next((label for label in item['first_move_by_source'] if label != row['label']), None)
                    if other_source is not None:
                        counts['cross_source_reduced_core_meeting'] += 1
                        if hit is None:
                            hit = {'kind': 'reduced_core_meeting',
                                   'first_move': item['first_move_by_source'][other_source],
                                   'second_move': move_index, 'reduced_class': class_index,
                                   'gamma_equal': True}
                    item['first_move_by_source'].setdefault(row['label'], move_index)
                    cursor = (archive_index, state_index, triangle_index, apex_index+1)
                    if interrupted or len(classes) >= args.new_class_limit or time.monotonic() >= deadline:
                        interrupted = True
                        break
                if interrupted:
                    break
            if interrupted:
                break
            completed[archive_index] += 1
            cursor = (archive_index, state_index+1, 0, 0)
        if interrupted:
            break
    if interrupted and stop != 'opposite_initial_hit':
        stop = 'new_class_limit' if len(classes) >= args.new_class_limit else 'time_limit'
    elif not interrupted:
        cursor = (len(archives), 0, 0, 0)
    assert all(sha256(item['path'].read_bytes()).hexdigest() == item['sha256'] for item in archives)
    result = {
        'scope': 'One static inverse-Fourier pattern pass over exactly the two saved source archives',
        'new_output_expansion_count': 0,
        'convergence': 'Inherited from the saved local factorization and signed-period move theorem; no cut reruns',
        'analytic_proof': [{'file': path.name, 'sha256': sha256(path.read_bytes()).hexdigest()} for path in proof_paths],
        'source': [{'file': item['path'].name, 'sha256': item['sha256'],
                    'state_count': len(item['document']['state']), 'completed_state_count': completed[j]}
                   for j, item in enumerate(archives)],
        'gamma_orientation': 'P_reduced=Gamma_after * P_initial_in_source_seed_parameter_frame',
        'target_scope': 'Initial K31,3 and K35,1 in all six coefficient parameter frames, with zero Gamma counter',
        'seconds': time.monotonic()-started, 'seconds_limit': args.seconds,
        'new_class_limit': args.new_class_limit, 'stop': stop, 'next_scan_token': cursor,
        'cursor_convention': 'Inclusive archive index, state index, degree-four triangle index, common-apex index',
        'count': dict(counts), 'inverse_pattern_count': len(moves), 'reduced_class_count': len(classes),
        'novel_reduced_class_count': sum(item['novel_relative_to_initial_frames'] for item in classes),
        'opposite_initial_hit_count': hit_count, 'hit': hit, 'move': moves, 'state': classes,
    }
    with gzip.open(output_path, 'wt') as stream:
        json.dump(result, stream, separators=(',', ':'))
    print(json.dumps({key: value for key, value in result.items() if key not in ('move', 'state')}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--seconds', type=float, default=60)
    parser.add_argument('--new-class-limit', type=int, default=20000)
    parser.add_argument('--output', default='relative-fourier-inverse.json.gz')
    main(parser.parse_args())
