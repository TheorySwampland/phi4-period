"""Exact weighted five-twist patch census on the exceptional first cores.

No Martin term is evaluated. Enumerate connected component-side patches,
all their planar rotation systems, and optional adjacent-boundary chords.
The optional chord weight is fixed by its new internal-face equation.
"""

from collections import Counter
import argparse
from itertools import combinations, permutations, product
import gzip
import json
from pathlib import Path
import time

import networkx as nx

from chamber_escape import positive_polygon
from exceptional_pair import first_reduction, load_graphs, permuted
from star_triangle_orbit import canonical
from weighted_symmetry import add, sub, degree, edge_weight, encode, isomorphism


WORK = Path(__file__).resolve().parent
HALF = (2, 2, 2)
FULL = (4, 4, 4)
UNIT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def cycle_candidates(graph):
    """The initial-core coefficient bound forces internal faces of length <=4."""
    output = []
    for length in (3, 4):
        for chosen in combinations(sorted(graph), length):
            for tail in permutations(chosen[1:]):
                cycle = (chosen[0],) + tail
                if cycle[1] > cycle[-1]:
                    continue
                edges = list(zip(cycle, cycle[1:]+cycle[:1]))
                if not all(graph.has_edge(*edge) for edge in edges):
                    continue
                weight = tuple(sum(graph[u][v]['weight'][j] for u, v in edges) for j in range(3))
                if weight == (2*(length-2),)*3:
                    output.append(cycle)
    return output


def faces(graph, rotation):
    remaining = {(u, v) for u in graph for v in graph[u]}
    output = []
    position = {u: {v: i for i, v in enumerate(rotation[u])} for u in graph}
    while remaining:
        first = min(remaining)
        cursor = first
        face = []
        while True:
            assert cursor in remaining
            remaining.remove(cursor)
            face.append(cursor)
            u, v = cursor
            cursor = (v, rotation[v][(position[v][u]+1) % len(rotation[v])])
            if cursor == first:
                break
        output.append(face)
    return output


def balanced_embeddings(graph, boundary):
    nodes = sorted(graph)
    options = []
    for node in nodes:
        neighbors = sorted(graph[node])
        options.append([(neighbors[0],)+tail for tail in permutations(neighbors[1:])])
    for orders in product(*options):
        rotation = dict(zip(nodes, orders))
        ff = faces(graph, rotation)
        if len(ff) != graph.number_of_edges()-len(graph)+2:
            continue
        for index, outer in enumerate(ff):
            if not set(boundary) <= {u for u, v in outer}:
                continue
            valid = True
            for j, face in enumerate(ff):
                if j == index:
                    continue
                value = tuple(sum(graph[u][v]['weight'][c] for u, v in face) for c in range(3))
                if value != (2*(len(face)-2),)*3:
                    valid = False
                    break
            if valid:
                yield rotation, ff, index


def outer_arcs(graph, boundary, walk):
    position = {u: [i for i, edge in enumerate(walk) if edge[0] == u] for u in boundary}
    seen = set()
    for corners in product(*(position[u] for u in boundary)):
        selected = sorted(corners)
        labels = [walk[i][0] for i in selected]
        start = labels.index(min(labels))
        labels = labels[start:] + labels[:start]
        selected = selected[start:] + selected[:start]
        arcs = []
        q = []
        for i, left in enumerate(selected):
            right = selected[(i+1) % 4]
            arc = []
            while left != right:
                arc.append(walk[left])
                left = (left+1) % len(walk)
            arcs.append(arc)
            q.append(tuple(sum(2-graph[u][v]['weight'][j] for u, v in arc) for j in range(3)))
        key = tuple(labels), tuple(q)
        if key not in seen:
            seen.add(key)
            yield labels, arcs, q


def change(graph, u, v, delta):
    value = add(edge_weight(graph, u, v), delta)
    if any(value):
        graph.add_edge(u, v, weight=value)
    elif graph.has_edge(u, v):
        graph.remove_edge(u, v)


def reflected(core, infinity, patch, sigma):
    graph = core.copy()
    graph.remove_node(infinity)
    for u, v, data in patch.edges(data=True):
        change(graph, u, v, tuple(-x for x in data['weight']))
    for u, v, data in patch.edges(data=True):
        change(graph, sigma.get(u, u), sigma.get(v, v), data['weight'])
    finite = list(graph)
    for u in finite:
        value = sub(FULL, degree(graph, u))
        if any(value):
            graph.add_edge(infinity, u, weight=value)
    assert all(degree(graph, u) == FULL for u in graph)
    return graph


def cut_forms(graph):
    nodes = sorted(graph)
    for size in range(2, len(nodes)-1):
        for chosen in combinations(nodes, size):
            if nodes[0] not in chosen:
                continue
            side = set(chosen)
            yield tuple(sum(data['weight'][j] for u, v, data in graph.edges(data=True) if (u in side) != (v in side))-4 for j in range(3))


def census(label, removed, other, other_removed, signed_exterior=False):
    graphs = load_graphs()
    core = first_reduction(graphs[label], removed)
    allowed = {(1, 1, 1), (2, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)}
    assert {data['weight'] for u, v, data in core.edges(data=True)} <= allowed
    target_base = first_reduction(graphs[other], other_removed)
    targets = [(order, permuted(target_base, order)) for order in permutations(range(3))]
    counts = Counter()
    records = []
    unique = {}
    start_key = canonical(core)
    for infinity in sorted(core):
        graph = core.copy()
        graph.remove_node(infinity)
        for boundary in combinations(sorted(graph), 4):
            components = list(nx.connected_components(graph.subgraph(set(graph)-set(boundary))))
            for mask in range(1, 1 << len(components)):
                side = set().union(*(component for i, component in enumerate(components) if mask >> i & 1))
                patch = graph.subgraph(side | set(boundary)).copy()
                patch.remove_edges_from(list(patch.subgraph(boundary).edges()))
                counts['patch_placement'] += 1
                if not nx.is_connected(patch):
                    continue
                counts['connected_patch'] += 1
                apex = patch.copy()
                apex.add_edges_from((-1, u) for u in boundary)
                if not nx.check_planarity(apex)[0]:
                    continue
                counts['cofacial_planar_patch'] += 1
                betti = patch.number_of_edges()-len(patch)+1
                if len(cycle_candidates(patch)) < betti:
                    continue
                counts['face_candidate_patch'] += 1
                counts[f'face_candidate_betti_{betti}'] += 1
                assert len(patch) <= 6
                for rotation, ff, outer_index in balanced_embeddings(patch, boundary):
                    counts['balanced_embedding'] += 1
                    for cyclic, arcs, q in outer_arcs(patch, boundary, ff[outer_index]):
                        counts['outer_corner_choice'] += 1
                        for chord_mask in range(16):
                            assigned = patch.copy()
                            qq = list(q)
                            constraints = list(UNIT)
                            chord = []
                            possible = True
                            for i in range(4):
                                if not chord_mask >> i & 1:
                                    continue
                                u, v = cyclic[i], cyclic[(i+1) % 4]
                                value = sub(q[i], HALF)
                                available = edge_weight(graph, u, v)
                                if not any(value) or (not signed_exterior and not any(available)):
                                    possible = False
                                    break
                                constraints.append(value)
                                residual = sub(available, value)
                                if signed_exterior:
                                    constraints.append(sub(HALF, value))
                                elif any(residual):
                                    constraints.append(residual)
                                assigned.add_edge(u, v, weight=value)
                                qq[i] = sub(FULL, q[i])
                                chord.append([u, v, value])
                            if not possible:
                                continue
                            for mode, pairs, swap in (
                                ('diagonal_02', ((0, 1), (2, 3)), ((0, 2),)),
                                ('diagonal_13', ((0, 3), (1, 2)), ((1, 3),)),
                                ('both_diagonals', ((0, 2), (1, 3)), ((0, 2), (1, 3))),
                            ):
                                if any(qq[i] != qq[j] for i, j in pairs):
                                    continue
                                counts['symbolically_balanced_reflection'] += 1
                                sigma = {}
                                for i, j in swap:
                                    sigma[cyclic[i]], sigma[cyclic[j]] = cyclic[j], cyclic[i]
                                updated = reflected(core, infinity, assigned, sigma)
                                forms = constraints if signed_exterior else constraints+[data['weight'] for u, v, data in updated.edges(data=True)]
                                feasible = positive_polygon(forms)
                                if feasible is None:
                                    counts['infeasible_edge_or_allocation'] += 1
                                    continue
                                feasible = positive_polygon(forms+list(cut_forms(updated)))
                                if feasible is None:
                                    counts['infeasible_completed_cut'] += 1
                                    continue
                                counts['convergent_reflection'] += 1
                                key = canonical(updated)
                                same = key == start_key
                                counts['isomorphic_to_start' if same else 'nonisomorphic_to_start'] += 1
                                hits = []
                                for order, target in targets:
                                    mapping = isomorphism(updated, target)
                                    if mapping is not None:
                                        hits.append({'parameter_coefficient_order': order, 'vertex_mapping': mapping})
                                record = {'infinity': infinity, 'boundary': boundary, 'side': sorted(side),
                                          'rotation': rotation, 'outer_walk': ff[outer_index], 'cyclic_boundary': cyclic,
                                          'outer_arc': arcs, 'dual_degree_before': q, 'dual_degree_after': qq,
                                          'allocated_chord': chord, 'mode': mode, 'sigma': sigma,
                                          'positive_witness': feasible['witness'], 'same_start': same, 'target_hit': hits}
                                records.append(record)
                                if key not in unique:
                                    unique[key] = {'edges': encode(updated), 'witness_record': len(records)-1,
                                                   'same_start': same, 'target_hit': hits}
    return {'core': [label, removed], 'target': [other, other_removed], 'count': dict(counts),
            'unique_result_count': len(unique), 'result': list(unique.values()), 'move': records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--signed-exterior', action='store_true')
    args = parser.parse_args()
    signed = args.signed_exterior
    started = time.monotonic()
    output = {'purpose': 'Exact weighted five-twist census of initial exceptional transition cores',
              'parameter_domain': 'Some open chamber in a,b,c>0, tested by exact rational polygon clipping',
              'patch_scope': 'Connected component-side patch, initially no boundary-boundary edges; optional adjacent outer chords fixed by face balance',
              'face_scope': 'All planar rotation systems of all connected cofacial patches passing the complete initial-core face-cycle bound',
              'not_included': ['Disconnected insertions', 'Boundary diagonals or general internal boundary-edge allocation', 'Chains through new graph states'],
              'signed_exterior_and_completion': args.signed_exterior,
              'patch_chord_requirement': '0<lambda<2r with signed exterior residual' if args.signed_exterior else '0<lambda<=available boundary exponent',
              'case': []}
    for case_args in ((31, 3, 35, 1), (35, 1, 31, 3)):
        case = census(*case_args, signed_exterior=signed)
        output['case'].append(case)
        print(json.dumps({k: case[k] for k in ('core', 'count', 'unique_result_count')}), flush=True)
    output['elapsed_seconds'] = time.monotonic()-started
    suffix = '-signed' if signed else ''
    with gzip.open(WORK/f'weighted-five-patch{suffix}.json.gz', 'wt') as stream:
        json.dump(output, stream, separators=(',', ':'))
    print(json.dumps({'elapsed_seconds': output['elapsed_seconds']}), flush=True)


if __name__ == '__main__':
    main()
