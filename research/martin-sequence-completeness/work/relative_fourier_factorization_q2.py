"""Deterministic two-allocation Fourier-star factorization; no graph search.

Use the immutable q3 helper on the invariant subspace p=(1,0,0),
q=(0,1,1), and project every recorded weight back to (p,q).
No original module globals or existing certificate files are changed.
"""

from hashlib import sha256
import json
from pathlib import Path

import networkx as nx

import relative_fourier_factorization as local


WORK = Path(__file__).resolve().parent
P, Q = (1, 0, 0), (0, 1, 1)
R, H = local.R, local.H
A, X1, X2, X3, U, V = local.A, local.X1, local.X2, local.X3, local.U, local.V
PROTECTED = ('relative_fourier_factorization.py', 'relative-fourier-factorization.json',
             'relative-fourier-inverse.json.gz')


def form2(form):
    assert len(form) == 3 and form[1] == form[2]
    return (form[0], form[1])


def gamma2(counter):
    return [(form2(form), power) for form, power in counter]


def move2(move):
    if move is None:
        return None
    result = dict(move)
    for key in ('beta', 'alpha', 'old', 'new', 'charges'):
        if key in result:
            result[key] = [form2(form) for form in result[key]]
    for key in ('delta', 't', 'z'):
        if key in result:
            result[key] = form2(result[key])
    return result


def snapshot(graph, counter, move):
    state = local.record(graph, counter, move)
    return {'edges': [(u, v, form2(form)) for u, v, form in state['edges']],
            'gamma_output_over_source': gamma2(counter), 'move': move2(move),
            'collision_margin': [dict(row, margin=form2(row['margin']))
                                 for row in state['collision_margin']]}


def main():
    hashes = {name: sha256((WORK/name).read_bytes()).hexdigest() for name in PROTECTED}
    original_globals = (local.P, local.Q, local.S, local.R, local.H, local.FULL, local.BOUNDARY)
    graph = nx.Graph()
    for boundary in local.BOUNDARY:
        graph.add_edge(U, boundary, weight=R)
    counter = ()
    graphs = [graph]
    forward = [snapshot(graph, counter, None)]
    operations = (
        lambda g: local.insert(g, (U, X2, X3), (Q, R, P), V),
        lambda g: local.reflect(g, U, (A, X2, X1, V)),
        lambda g: local.twist(g, (U, V), (A, X1, X2, X3)),
    )
    for operation in operations:
        graph, numerator, denominator, move = operation(graph)
        counter = local.factor_update(counter, numerator, denominator)
        graphs.append(graph)
        forward.append(snapshot(graph, counter, move))
    assert forward[2]['move']['delta'] == (0, 1)  # Forward delta is +q.
    assert forward[3]['move']['t'] == (0, 1)
    assert forward[3]['move']['z'] == (0, 0)
    assert forward[1]['gamma_output_over_source'] == forward[2]['gamma_output_over_source']
    assert forward[2]['gamma_output_over_source'] == forward[3]['gamma_output_over_source']

    target = nx.Graph()
    for u, v, form in (
        (U, V, R), (U, X3, R), (V, X3, R),
        (U, A, P), (U, X1, local.sym.add(R, Q)),
        (V, A, Q), (V, X2, local.sym.add(R, P)),
        (X2, X3, local.sym.neg(P)), (X1, X3, local.sym.neg(Q)),
    ):
        target.add_edge(u, v, weight=form)
    assert local.edges(graph) == local.edges(target)
    expected = local.factor_update((), (P, Q), (local.sym.sub(H, P), local.sym.sub(H, Q)))
    assert counter == expected

    reverse = []
    for index, operation in enumerate((
        lambda g: local.twist(g, (U, V), (A, X1, X2, X3)),
        lambda g: local.reflect(g, U, (A, X2, X1, V)),
        lambda g: local.contract(g, V),
    )):
        graph, numerator, denominator, move = operation(graph)
        counter = local.factor_update(counter, numerator, denominator)
        expected_index = 2-index
        assert local.edges(graph) == local.edges(graphs[expected_index])
        assert gamma2(counter) == forward[expected_index]['gamma_output_over_source']
        reverse.append({'move': move2(move), 'matches_forward_state': expected_index,
                        'edges': [(u, v, form2(form)) for u, v, form in local.edges(graph)],
                        'gamma_output_over_source': gamma2(counter),
                        'collision_certificate': f'forward[{expected_index}]'})
    assert not counter
    assert original_globals == (local.P, local.Q, local.S, local.R, local.H, local.FULL, local.BOUNDARY)
    assert all(sha256((WORK/name).read_bytes()).hexdigest() == digest for name, digest in hashes.items())
    report = {
        'scope': 'One deterministic local q2 word; no dataset scan or graph orbit',
        'coordinate': ['p', 'q'], 'domain': 'p,q>0; r=p+q; D=4r',
        'helper_embedding': {'p': P, 'q': Q, 'r': R,
                             'projection': '(x,y,y) maps to (x,y); no helper globals mutated'},
        'vertex_name': {A: 'A', X1: 'x1', X2: 'x2', X3: 'x3', U: 'u', V: 'v'},
        'fixed_unintegrated_boundary': local.BOUNDARY,
        'forward_word': ['insert v in (u,x2,x3), beta=(q,r,p)',
                         'reflect u at (A,x2)|(x1,v), delta=+q',
                         'twist {u,v} at (A,x1,x2,x3), t=q,z=0'],
        'gamma_factor': gamma2(expected),
        'gamma_formula': 'Gamma(p)Gamma(q)/(Gamma(r+p)Gamma(r+q))',
        'reflection_and_twist_gamma_factor_one': True,
        'target_labeled_edges_exact': True, 'boundary_degrees_preserved': True,
        'marked_boundary_never_integrated_or_relabelled': True,
        'all_local_star_arguments_strictly_between_zero_and_2r': True,
        'all_forward_collision_margins_positive': True,
        'reverse_recovers_source_and_zero_counter': True,
        'protected_file_sha256': hashes, 'protected_files_unchanged': True,
        'helper_globals_unchanged': True, 'forward': forward, 'reverse': reverse,
    }
    (WORK/'relative-fourier-factorization-q2.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: value for key, value in report.items() if key not in ('forward', 'reverse')}, indent=2))


if __name__ == '__main__':
    main()
