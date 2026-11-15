"""Meet-in-the-middle symbolic star/triangle certificate search."""

import argparse
from collections import Counter, deque
import gzip
import json
import time
from pathlib import Path

import networkx as nx
import star_triangle_orbit

from exceptional_pair import first_reduction, load_graphs, permuted
from star_triangle_orbit import CASES, WORK, FULL, canonical, change_factor, insertions, remove_star
from weighted_symmetry import compensated_twists, degree, encode, isomorphism


def search(case, maximum, limit, seconds, resume=None, original_q=None):
    left, u, right, v, order = CASES[case]
    graphs = load_graphs()
    initial = first_reduction(graphs[left], u)
    target = permuted(first_reduction(graphs[right], v), tuple(order.index(j) for j in range(3)))
    expected_degree = FULL
    if original_q is not None:
        assert original_q >= 1
        star_triangle_orbit.HALF = (2*original_q,)
        star_triangle_orbit.FULL = (4*original_q,)
        expected_degree = (4*original_q,)
        initial, target = graphs[left].copy(), graphs[right].copy()
        for graph in (initial, target):
            nx.set_edge_attributes(graph, (original_q,), 'weight')
    states = [{'graph': initial, 'factor': (), 'parent': None, 'move': None, 'side': 0},
              {'graph': target, 'factor': (), 'parent': None, 'move': None, 'side': 1}]
    seen = [{canonical(initial): 0}, {canonical(target): 1}]
    queue = [deque([0]), deque([1])]
    previous = None
    if resume is not None:
        with gzip.open(resume, 'rt') as stream:
            previous = json.load(stream)
        assert tuple(previous['case'][:4]) == CASES[case][:4]
        assert previous['maximum_vertices'] == maximum and previous['hit'] is None
        assert previous.get('original_duplication_factor') == original_q
        states = []
        seen = [{}, {}]
        side_indices = [[], []]
        for index, row in enumerate(previous['state']):
            graph = nx.Graph()
            for a, b, value in row['edges']:
                graph.add_edge(a, b, weight=tuple(value))
            state = {k:v for k,v in row.items() if k != 'edges'}
            state['graph'] = graph
            state['factor'] = tuple((tuple(form), count) for form, count in row['factor'])
            states.append(state)
            seen[state['side']][canonical(graph)] = index
            side_indices[state['side']].append(index)
        queue = [deque(indices[len(indices)-previous['queue'][side]:]) for side, indices in enumerate(side_indices)]
    started = time.monotonic()
    hit = None
    count = Counter(previous['move_count'] if previous else {})
    stop = None

    def insert(graph, factor, parent, move):
        nonlocal hit
        assert all(degree(graph, vertex) == expected_degree for vertex in graph)
        side = states[parent]['side']
        key = canonical(graph)
        if key in seen[side]:
            return
        index = len(states)
        seen[side][key] = index
        states.append({'graph': graph, 'factor': factor, 'parent': parent, 'move': move, 'side': side})
        queue[side].append(index)
        if key in seen[1-side]:
            other = seen[1-side][key]
            if factor == states[other]['factor']:
                hit = (index, other) if side == 0 else (other, index)

    processed = previous['processed'] if previous else 0
    while all(queue) and hit is None:
        if len(states) >= limit or time.monotonic() - started >= seconds:
            stop = 'state_or_time_limit'
            break
        side = min(range(2), key=lambda i: len(queue[i]))
        index = queue[side].popleft()
        state = states[index]
        graph = state['graph']
        moves = list((updated, (), (), {'kind': 'twist', **move}) for updated, move in compensated_twists(graph))
        if len(graph) < maximum:
            moves.extend(insertions(graph, True, original_q is not None))
        if len(graph) > 4:
            for center in graph:
                result = remove_star(graph, center)
                if result is not None:
                    updated, alpha, beta, move = result
                    moves.append((updated, beta, alpha, move))
        for updated, numerator, denominator, move in moves:
            count[move['kind']] += 1
            insert(updated, change_factor(state['factor'], numerator, denominator), index, move)
            if hit is not None:
                break
        processed += 1
        if processed % 100 == 0:
            print(json.dumps({'processed': processed, 'states': len(states), 'queue': list(map(len, queue)),
                              'seconds': time.monotonic()-started}), flush=True)
    chains = []
    for endpoint in hit or []:
        chain = []
        while endpoint is not None:
            state = states[endpoint]
            chain.append({'edges': encode(state['graph']), 'factor': state['factor'], 'move': state['move']})
            endpoint = state['parent']
        chains.append(list(reversed(chain)))
    result = {'case': CASES[case], 'maximum_vertices': maximum, 'partial_triangle': True,
              'state_count': len(states), 'processed': processed, 'queue': list(map(len, queue)),
              'state_limit': limit, 'time_limit': seconds, 'stopped': stop, 'hit': hit,
              'elapsed_seconds': time.monotonic()-started, 'move_count': dict(count),
              'resume_source': str(resume) if resume else None,
              'original_duplication_factor': original_q,
              'chain': chains, 'meeting_mapping': isomorphism(states[hit[0]]['graph'], states[hit[1]]['graph']) if hit else None,
              'state': [{**{k:v for k,v in state.items() if k != 'graph'}, 'edges': encode(state['graph'])} for state in states]}
    suffix = f'-{limit}' if resume else ''
    stem = f'star-triangle-bridge-{case}-{maximum}' if original_q is None else f'star-triangle-rational-{left}-{right}-q{original_q}-max{maximum}'
    with gzip.open(WORK/f'{stem}{suffix}.json.gz', 'wt') as stream:
        json.dump(result, stream, separators=(',', ':'))
    print(json.dumps({k:v for k,v in result.items() if k not in {'state','chain'}}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--case', type=int, default=0)
    parser.add_argument('--max-vertices', type=int, default=12)
    parser.add_argument('--limit', type=int, default=15000)
    parser.add_argument('--seconds', type=int, default=120)
    parser.add_argument('--resume', type=Path)
    parser.add_argument('--original-q', type=int)
    args = parser.parse_args()
    search(args.case, args.max_vertices, args.limit, args.seconds, args.resume, args.original_q)
