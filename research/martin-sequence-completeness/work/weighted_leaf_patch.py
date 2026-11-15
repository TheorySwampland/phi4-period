"""Initial-core census for the gamma-weighted leaf-compensated reflection.

This adds a new local operation to the already enumerated patch class.
It does not recompute any Martin invariant or rerun the strict five-twist
reflections. Completion exponents may be signed; convergence is tested by
the exact completed-cut inequalities on an arbitrary open positive chamber.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
import gzip
import json
from pathlib import Path
import time

import networkx as nx

from chamber_escape import positive_polygon
from exceptional_pair import first_reduction, load_graphs, permuted
from star_triangle_orbit import canonical
from weighted_five_patch import (
    HALF, FULL, UNIT, balanced_embeddings, change, cut_forms,
    cycle_candidates, outer_arcs,
)
from weighted_symmetry import add, sub, degree, edge_weight, encode, isomorphism


WORK = Path(__file__).resolve().parent


def labeled_edges(graph):
    return tuple(sorted((min(u, v), max(u, v), data['weight']) for u, v, data in graph.edges(data=True)))


def compensate(core, infinity, patch, first, second, delta):
    """Reflect the patch, shift its two leaf exponents, then re-complete."""
    assert patch.degree(first) == patch.degree(second) == 1
    first_neighbor = next(iter(patch[first]))
    second_neighbor = next(iter(patch[second]))
    old_first = edge_weight(patch, first, first_neighbor)
    old_second = edge_weight(patch, second, second_neighbor)
    new_first = sub(old_second, delta)
    new_second = add(old_first, delta)
    sigma = {first: second, second: first}
    updated_patch = nx.Graph()
    updated_patch.add_nodes_from(patch)
    for u, v, data in patch.edges(data=True):
        updated_patch.add_edge(sigma.get(u, u), sigma.get(v, v), weight=data['weight'])
    # The internal endpoints stay put under the boundary permutation.
    change(updated_patch, first, second_neighbor, tuple(-x for x in delta))
    change(updated_patch, second, first_neighbor, delta)
    graph = core.copy()
    graph.remove_node(infinity)
    for u, v, data in patch.edges(data=True):
        change(graph, u, v, tuple(-x for x in data['weight']))
    for u, v, data in updated_patch.edges(data=True):
        change(graph, u, v, data['weight'])
    finite = list(graph)
    for vertex in finite:
        value = sub(FULL, degree(graph, vertex))
        if any(value):
            graph.add_edge(infinity, vertex, weight=value)
    assert set(graph) == set(core)
    assert all(degree(graph, vertex) == FULL for vertex in graph)
    gamma = Counter((sub(HALF, new_first), sub(HALF, new_second), old_first, old_second))
    gamma.subtract((new_first, new_second, sub(HALF, old_first), sub(HALF, old_second)))
    gamma = tuple(sorted((form, multiplicity) for form, multiplicity in gamma.items() if multiplicity))
    local_forms = (old_first, old_second, new_first, new_second,
                   sub(HALF, old_first), sub(HALF, old_second),
                   sub(HALF, new_first), sub(HALF, new_second))
    return graph, gamma, local_forms, {
        'swapped_terminal': [first, second],
        'old_internal_endpoint': [first_neighbor, second_neighbor],
        'old_leaf_exponent': [old_first, old_second],
        'new_leaf_exponent': [new_first, new_second],
        'delta': delta,
        'gamma_factor': gamma,
    }


def census(label, removed, other, other_removed):
    graphs = load_graphs()
    core = first_reduction(graphs[label], removed)
    target = first_reduction(graphs[other], other_removed)
    target_variants = [(order, permuted(target, order)) for order in permutations(range(3))]
    start_key = canonical(core)
    counts = Counter()
    shape = Counter()
    rejected = []
    moves = []
    results = {}
    for infinity in sorted(core):
        graph = core.copy()
        graph.remove_node(infinity)
        for boundary in combinations(sorted(graph), 4):
            components = list(nx.connected_components(graph.subgraph(set(graph)-set(boundary))))
            for mask in range(1, 1 << len(components)):
                side = set().union(*(component for j, component in enumerate(components) if mask >> j & 1))
                patch = graph.subgraph(side | set(boundary)).copy()
                patch.remove_edges_from(list(patch.subgraph(boundary).edges()))
                if not nx.is_connected(patch):
                    continue
                apex = patch.copy()
                apex.add_edges_from((-1, vertex) for vertex in boundary)
                if not nx.check_planarity(apex)[0]:
                    continue
                betti = patch.number_of_edges()-len(patch)+1
                if len(cycle_candidates(patch)) < betti:
                    continue
                counts['qualified_patch'] += 1
                shape[(len(side), betti)] += 1
                for rotation, ff, outer_index in balanced_embeddings(patch, boundary):
                    counts['balanced_embedding'] += 1
                    for cyclic, arcs, q in outer_arcs(patch, boundary, ff[outer_index]):
                        for offset in (0, 1):
                            first, second = cyclic[offset], cyclic[(offset+2) % 4]
                            if patch.degree(first) != 1 or patch.degree(second) != 1:
                                counts['nonleaf_diagonal'] += 1
                                continue
                            counts['leaf_diagonal'] += 1
                            # Every adjacent outer chord touches one of this
                            # opposite terminal pair, so any nonempty chord
                            # allocation destroys the two-leaf hypothesis.
                            assert all(first in (cyclic[j], cyclic[(j+1) % 4]) or
                                       second in (cyclic[j], cyclic[(j+1) % 4]) for j in range(4))
                            alt = add(sub(q[offset], q[(offset+1) % 4]),
                                      sub(q[(offset+2) % 4], q[(offset+3) % 4]))
                            record = {'infinity': infinity, 'boundary': boundary, 'side': sorted(side),
                                      'betti': betti, 'rotation': rotation, 'outer_walk': ff[outer_index],
                                      'cyclic_boundary': cyclic, 'outer_arc': arcs, 'dual_degree': q,
                                      'swapped_terminal': [first, second], 'alternating_imbalance': alt}
                            if any(alt):
                                counts['nonzero_alternating_imbalance'] += 1
                                rejected.append(record)
                                continue
                            delta = sub(q[offset], q[(offset+1) % 4])
                            counts['balanced_leaf_compensation'] += 1
                            if any(delta):
                                counts['nonzero_delta'] += 1
                            updated, gamma, local_forms, move = compensate(core, infinity, patch, first, second, delta)
                            record.update(move)
                            feasible = positive_polygon([*UNIT, *local_forms])
                            if feasible is None:
                                counts['no_open_local_fourier_domain'] += 1
                                rejected.append(record)
                                continue
                            feasible = positive_polygon([*UNIT, *local_forms, *cut_forms(updated)])
                            if feasible is None:
                                counts['no_open_completed_convergence_domain'] += 1
                                rejected.append(record)
                                continue
                            counts['convergent_leaf_compensation'] += 1
                            same = canonical(updated) == start_key
                            counts['isomorphic_to_start' if same else 'nonisomorphic_to_start'] += 1
                            counts['gamma_factor_one' if not gamma else 'gamma_factor_nontrivial'] += 1
                            exact_same = labeled_edges(updated) == labeled_edges(core)
                            if exact_same:
                                counts['same_labeled_edge_list'] += 1
                            hits = []
                            for order, target_graph in target_variants:
                                mapping = isomorphism(updated, target_graph)
                                if mapping is not None:
                                    hits.append({'parameter_coefficient_order': order, 'vertex_mapping': mapping})
                            record.update({'positive_witness': feasible['witness'],
                                           'strict_domain_inequality': feasible['strict_constraint'],
                                           'closed_domain_polygon': feasible['polygon'],
                                           'local_fourier_form': local_forms, 'same_start': same,
                                           'same_labeled_edge_list': exact_same, 'target_hit': hits})
                            moves.append(record)
                            result_key = canonical(updated), gamma
                            if result_key not in results:
                                results[result_key] = {'edges': encode(updated), 'gamma_factor': gamma,
                                                       'same_start': same, 'target_hit': hits,
                                                       'witness_move': len(moves)-1}
    return {'core': [label, removed], 'target': [other, other_removed], 'count': dict(counts),
            'patch_shape': [{'interior_vertices': shape_key[0], 'internal_faces': shape_key[1], 'count': count}
                            for shape_key, count in sorted(shape.items())],
            'unique_graph_and_gamma_count': len(results), 'result': list(results.values()),
            'move': moves, 'rejected': rejected}


def main():
    started = time.monotonic()
    source = WORK/'weighted-five-twist-boundary.md'
    result = {'purpose': 'Exact initial-core leaf-compensated reflection census',
              'source_note': source.name, 'source_note_sha256': sha256(source.read_bytes()).hexdigest(),
              'patch_scope': 'Connected component-side cofacial patches with symbolically balanced internal faces',
              'adjacent_chord_scope': 'Every nonempty adjacent outer-chord allocation destroys an opposite two-leaf condition',
              'signed_completion_and_exterior_allowed': True,
              'local_fourier_condition': '0<Re(w_old),Re(w_new)<2r',
              'endpoint_condition': 'All nontrivial completed cuts exceed 4r on some open positive parameter chamber',
              'domain_method': 'Exact rational polygon clipping on a+b+c=1',
              'case': []}
    for args in ((31, 3, 35, 1), (35, 1, 31, 3)):
        case = census(*args)
        result['case'].append(case)
        print(json.dumps({key: case[key] for key in ('core', 'count', 'patch_shape', 'unique_graph_and_gamma_count')}), flush=True)
    result['elapsed_seconds'] = time.monotonic()-started
    with gzip.open(WORK/'weighted-leaf-patch.json.gz', 'wt') as stream:
        json.dump(result, stream, separators=(',', ':'))
    print(json.dumps({'elapsed_seconds': result['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
