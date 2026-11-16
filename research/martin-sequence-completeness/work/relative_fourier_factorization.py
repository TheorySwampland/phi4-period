"""Exact local word for the three-allocation relative Fourier star.

uv run --with networkx <this-file>
No orbit search. The four marked boundary vertices are never integrated.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import networkx as nx
import weighted_symmetry as sym


WORK = Path(__file__).resolve().parent
P, Q, S = (1, 0, 0), (0, 1, 0), (0, 0, 1)
R, H, FULL = (1, 1, 1), (2, 2, 2), (4, 4, 4)
A, X1, X2, X3, U, V, W = range(7)
BOUNDARY = (A, X1, X2, X3)


def positive(form):
    return min(form) >= 0 and any(form)


def change(graph, u, v, delta):
    value = sym.add(sym.edge_weight(graph, u, v), delta)
    if any(value):
        graph.add_edge(u, v, weight=value)
    elif graph.has_edge(u, v):
        graph.remove_edge(u, v)


def factor_update(factor, numerator, denominator):
    updated = Counter(dict(factor))
    updated.update(numerator)
    updated.subtract(denominator)
    return tuple(sorted((form, count) for form, count in updated.items() if count))


def insert(graph, triangle, beta, center):
    assert center not in graph and center not in BOUNDARY
    assert tuple(map(sum, zip(*beta))) == H
    alpha = [sym.sub(H, beta[j]) for j in (2, 1, 0)]
    assert all(positive(form) for form in (*alpha, *beta))
    output = graph.copy()
    for (u, v), form in zip(combinations(triangle, 2), beta):
        change(output, u, v, sym.neg(form))
    for u, form in zip(triangle, alpha):
        output.add_edge(u, center, weight=form)
    return output, beta, alpha, {'kind': 'star_insertion', 'triangle': triangle,
                                'beta': beta, 'center': center, 'alpha': alpha}


def reflect(graph, center, order):
    assert center not in BOUNDARY and set(graph[center]) == set(order)
    old = [sym.edge_weight(graph, center, u) for u in order]
    new = [sym.sub(H, old[j]) for j in (1, 0, 3, 2)]
    assert all(positive(form) for form in (*old, *new))
    delta = sym.sub(H, sym.add(old[0], old[1]))
    output = graph.copy()
    for u, form in zip(order, new):
        output.add_edge(center, u, weight=form)
    change(output, order[0], order[1], sym.neg(delta))
    change(output, order[2], order[3], delta)
    return output, old, new, {'kind': 'four_star_reflection', 'center': center,
                            'order': order, 'delta': delta, 'old': old, 'new': new}


def twist(graph, interior, order):
    assert not set(interior) & set(BOUNDARY)
    assert not set(interior) & set(order)
    assert all(v in order or v in interior for u in interior for v in graph[u])
    a, b, c, d = order
    sigma = {a: b, b: a, c: d, d: c}
    charges = []
    for vertex in order:
        value = (0, 0, 0)
        for u in interior:
            value = sym.add(value, sym.edge_weight(graph, u, vertex))
        charges.append(value)
    t = sym.half(sym.add(sym.sub(charges[0], charges[1]), sym.sub(charges[2], charges[3])))
    z = sym.half(sym.sub(sym.sub(charges[0], charges[1]), sym.sub(charges[2], charges[3])))
    output = nx.Graph()
    output.add_nodes_from(graph)
    for u, v, data in graph.edges(data=True):
        if u in interior and v in sigma:
            v = sigma[v]
        elif v in interior and u in sigma:
            u = sigma[u]
        output.add_edge(u, v, weight=data['weight'])
    for u, v, delta in ((a, c, t), (b, d, sym.neg(t)), (a, d, z), (b, c, sym.neg(z))):
        change(output, u, v, delta)
    return output, (), (), {'kind': 'compensated_twist', 'interior': interior,
                           'order': order, 'charges': charges, 't': t, 'z': z}


def contract(graph, center):
    assert center not in BOUNDARY
    neighbors = sorted(graph[center])
    assert len(neighbors) == 3
    alpha = [sym.edge_weight(graph, center, u) for u in neighbors]
    beta = [sym.sub(H, alpha[j]) for j in (2, 1, 0)]
    assert tuple(map(sum, zip(*alpha))) == FULL
    assert all(positive(form) for form in (*alpha, *beta))
    output = graph.copy()
    output.remove_node(center)
    for (u, v), form in zip(combinations(neighbors, 2), beta):
        change(output, u, v, form)
    return output, alpha, beta, {'kind': 'star_contraction', 'center': center,
                                'neighbors': neighbors, 'alpha': alpha, 'beta': beta}


def edges(graph):
    return tuple(sorted((min(u, v), max(u, v), data['weight']) for u, v, data in graph.edges(data=True)))


def convergence(graph, integrated=None, boundary=BOUNDARY):
    """Exact collision inequalities with marked boundary positions distinct.

    Full internal conformal degree identifies infinity with a boundary collision
    by inversion. Boundary-to-boundary factors do not enter these inequalities.
    """
    if integrated is None:
        integrated = sorted(set(graph) - set(boundary))
    margins = []
    for size in range(1, len(integrated) + 1):
        for subset in combinations(integrated, size):
            internal = (0, 0, 0)
            for u, v in combinations(subset, 2):
                internal = sym.add(internal, sym.edge_weight(graph, u, v))
            if size >= 2:
                form = tuple(2 * (size - 1) - value for value in internal)
                assert positive(form)
                margins.append({'interior': subset, 'boundary': None, 'margin': form})
            for b in boundary:
                value = internal
                for u in subset:
                    value = sym.add(value, sym.edge_weight(graph, u, b))
                form = tuple(2 * size - entry for entry in value)
                assert positive(form)
                margins.append({'interior': subset, 'boundary': b, 'margin': form})
    return margins


def record(graph, factor, move):
    assert all(sym.degree(graph, u) == (R if u in BOUNDARY else FULL) for u in graph)
    return {'edges': edges(graph), 'gamma_output_over_source': factor, 'move': move,
            'collision_margin': convergence(graph)}


def main():
    graph = nx.Graph()
    for b in BOUNDARY:
        graph.add_edge(U, b, weight=R)
    factor = ()
    states = [record(graph, factor, None)]
    operations = (
        lambda g: insert(g, (U, X2, X3), (sym.sub(R, P), R, P), V),
        lambda g: reflect(g, U, (A, X2, X1, V)),
        lambda g: insert(g, (V, X1, X3), (S, sym.add(R, P), Q), W),
        lambda g: twist(g, (U, V), (A, X1, X2, W)),
    )
    graphs = [graph]
    for operation in operations:
        graph, numerator, denominator, move = operation(graph)
        factor = factor_update(factor, numerator, denominator)
        states.append(record(graph, factor, move))
        graphs.append(graph)
    target = nx.Graph()
    for u, v in combinations((U, V, W), 2):
        target.add_edge(u, v, weight=R)
    for center, external, ell, opposite in ((U, X1, P, (X2, X3)),
                                           (V, X2, Q, (X1, X3)),
                                           (W, X3, S, (X1, X2))):
        target.add_edge(A, center, weight=ell)
        target.add_edge(external, center, weight=sym.sub(H, ell))
        target.add_edge(*opposite, weight=sym.neg(ell))
    assert edges(graph) == edges(target)
    expected_factor = factor_update((), (P, Q, S), tuple(sym.sub(H, ell) for ell in (P, Q, S)))
    assert factor == expected_factor
    assert states[1]['gamma_output_over_source'] == states[2]['gamma_output_over_source']
    assert states[3]['gamma_output_over_source'] == states[4]['gamma_output_over_source']
    # The twist kernel has only U,V integrated; W is held as a separator point.
    kernel_margins = [convergence(g, (U, V), (A, X1, X2, W)) for g in graphs[3:5]]

    reverse = []
    for j, operation in enumerate((
        lambda g: twist(g, (U, V), (A, X1, X2, W)),
        lambda g: contract(g, W),
        lambda g: reflect(g, U, (A, X2, X1, V)),
        lambda g: contract(g, V),
    )):
        graph, numerator, denominator, move = operation(graph)
        factor = factor_update(factor, numerator, denominator)
        assert edges(graph) == edges(graphs[3-j])
        reverse.append(record(graph, factor, move))
    assert not factor
    report = {
        'scope': 'A deterministic local word, not a graph search',
        'coordinate': ['p', 'q', 's'], 'domain': 'p,q,s>0; r=p+q+s; D=4r',
        'vertex_name': {A: 'A', X1: 'x1', X2: 'x2', X3: 'x3', U: 'u', V: 'v', W: 'w'},
        'fixed_unintegrated_boundary': BOUNDARY,
        'generic_boundary_data': 'Any six additional boundary distance powers factor out unchanged',
        'maximum_total_patch_vertices': max(len(g) for g in graphs),
        'forward_word': ['insert v', 'reflect u', 'insert w', 'twist interior {u,v}'],
        'gamma_factor': expected_factor, 'forward': states, 'reverse': reverse,
        'twist_kernel_collision_margin': kernel_margins,
        'target_labeled_edges_exact': True, 'boundary_degrees_preserved': True,
        'reverse_recovers_source_and_zero_counter': True,
    }
    (WORK / 'relative-fourier-factorization.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ('forward', 'reverse', 'twist_kernel_collision_margin')}, indent=2))


if __name__ == '__main__':
    main()
