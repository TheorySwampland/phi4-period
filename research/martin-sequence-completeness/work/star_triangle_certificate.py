"""Replay an all-parameter Martin identity certificate, without orbit search.

Only the Python standard library is needed. Weights are coefficient triples
of independent nonnegative integers a,b,c; all degrees are 4(a+b+c).
"""

import ast
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
ZERO = (0, 0, 0)
HALF = (2, 2, 2)
FULL = (4, 4, 4)


def add(*values):
    return tuple(map(sum, zip(*values))) if values else ZERO


def neg(value):
    return tuple(-x for x in value)


def pair(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def decode(rows):
    result = {}
    for u, v, weight in rows:
        edge = pair(u, v)
        assert edge not in result
        result[edge] = tuple(weight)
    return result


def nodes(graph):
    return set().union(*map(set, graph))


def weight(graph, u, v):
    return graph.get(pair(u, v), ZERO)


def change(graph, u, v, delta):
    edge = pair(u, v)
    value = add(graph.get(edge, ZERO), delta)
    assert min(value) >= 0, (edge, value)
    if any(value):
        graph[edge] = value
    else:
        graph.pop(edge, None)


def regular(graph):
    assert len(nodes(graph)) >= 4
    assert all(min(value) >= 0 and any(value) for value in graph.values())
    for u in nodes(graph):
        assert add(*(value for edge, value in graph.items() if u in edge)) == FULL


def core(edges, removed, order=(0, 1, 2)):
    adjacent = sorted(v if u == removed else u for u, v in edges if removed in (u, v))
    assert len(adjacent) == 4
    graph = {pair(u, v): (1, 1, 1) for u, v in edges if removed not in (u, v)}
    i, j, k, l = adjacent
    for color, matching in enumerate((((i, j), (k, l)), ((i, k), (j, l)), ((i, l), (j, k)))):
        delta = tuple(int(index == order[color]) for index in range(3))
        for u, v in matching:
            change(graph, u, v, delta)
    regular(graph)
    return graph


def twist(graph, move):
    a, b, c, d = move['boundary_order']
    boundary = {a, b, c, d}
    side = set(move['interior_side'])
    exterior = nodes(graph) - boundary - side
    assert side and exterior and not side & boundary
    assert not any((u in side and v in exterior) or (v in side and u in exterior) for u, v in graph)
    ds = [add(*(weight(graph, u, v) for v in side)) for u in (a, b, c, d)]
    twice_t = add(ds[0], neg(ds[1]), ds[2], neg(ds[3]))
    twice_w = add(ds[0], neg(ds[1]), neg(ds[2]), ds[3])
    assert all(value % 2 == 0 for value in (*twice_t, *twice_w))
    t, w = tuple(value // 2 for value in twice_t), tuple(value // 2 for value in twice_w)
    assert t == tuple(move['shift_ac_minus_bd'])
    assert w == tuple(move['shift_ad_minus_bc'])
    sigma = {a: b, b: a, c: d, d: c}
    result = {}
    for (u, v), value in graph.items():
        if u in side and v in boundary:
            v = sigma[v]
        elif v in side and u in boundary:
            u = sigma[u]
        change(result, u, v, value)
    for u, v, delta in ((a, c, t), (b, d, neg(t)), (a, d, w), (b, c, neg(w))):
        change(result, u, v, delta)
    return result


def star_move(graph, move, factor):
    vertices = move['triangle']
    center = move['center']
    alpha = [tuple(value) for value in move['star_weight']]
    beta = [tuple(value) for value in move['triangle_weight']]
    assert all(min(value) >= 0 for value in (*alpha, *beta))
    assert add(*beta) == HALF and add(*alpha) == FULL
    assert alpha == [add(HALF, neg(beta[i])) for i in (2, 1, 0)]
    result = graph.copy()
    if move['kind'] == 'triangle_to_star':
        assert center not in nodes(graph)
        for (u, v), value in zip(combinations(vertices, 2), beta):
            assert weight(result, u, v) == value
            change(result, u, v, neg(value))
        for u, value in zip(vertices, alpha):
            change(result, center, u, value)
        factor.update(alpha)
        factor.subtract(beta)
    else:
        assert move['kind'] == 'star_to_triangle'
        assert {v if u == center else u for u, v in graph if center in (u, v)} == set(vertices)
        for u, value in zip(vertices, alpha):
            assert weight(result, center, u) == value
            change(result, center, u, neg(value))
        for (u, v), value in zip(combinations(vertices, 2), beta):
            change(result, u, v, value)
        factor.update(beta)
        factor.subtract(alpha)
    factor.pop(ZERO, None)
    return result


def main():
    certificate = json.loads((WORK / 'star-triangle-certificate.json').read_text())
    source = WORK / certificate['source']['path']
    assert sha256(source.read_bytes()).hexdigest() == certificate['source']['sha256']
    source_text = source.read_text()
    completed = {}
    for label, edges in certificate['completed_graph'].items():
        match = re.search(rf'Period\[8,{label}\]:=\[(\[.*?\]),', source_text)
        assert match
        original = ast.literal_eval(match.group(1).replace('{', '(').replace('}', ')'))
        assert {pair(*edge) for edge in edges} == {pair(*edge) for edge in original}
        completed[int(label)] = edges
    result = []
    for case in certificate['case']:
        left, u, right, v, parameter_order = case['identity']
        graph = core(completed[left], u)
        assert graph == decode(case['chain'][0]['edges'])
        factor = Counter()
        for state in case['chain'][1:]:
            move = state['move']
            graph = twist(graph, move) if move['kind'] == 'twist' else star_move(graph, move, factor)
            regular(graph)
            assert graph == decode(state['edges'])
            assert {key: value for key, value in factor.items() if value} == {tuple(key): value for key, value in state['factor']}
        assert not any(factor.values())
        mapping = {int(key): value for key, value in case['final_vertex_mapping'].items()}
        target = core(completed[right], v, tuple(parameter_order))
        assert set(mapping) == nodes(graph)
        assert set(mapping.values()) == nodes(target) and len(set(mapping.values())) == len(mapping)
        mapped = {pair(mapping[u], mapping[v]): value for (u, v), value in graph.items()}
        assert mapped == target
        result.append({'identity': case['identity'], 'moves': len(case['chain']) - 1,
                       'final_factor': 1, 'all_parameter_replay': True})
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
