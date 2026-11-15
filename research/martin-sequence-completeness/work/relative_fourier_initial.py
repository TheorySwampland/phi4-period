"""One static relative-Fourier scan on K31,3 and K35,1.

Run with uv run --with networkx <this-file>. No graph orbit is generated.
All continuous positive boundary allocations are retained symbolically.
"""

from collections import Counter
import gzip
from itertools import combinations, product
import json
from pathlib import Path
import time

import networkx as nx

from exceptional_pair import first_reduction, load_graphs


WORK = Path(__file__).resolve().parent
ZERO = (0,) * 6
R = (1, 1, 1, 0, 0, 0)
H = (2, 2, 2, 0, 0, 0)


def add(*forms):
    return tuple(map(sum, zip(*forms))) if forms else ZERO


def scale(n, form):
    return tuple(n * value for value in form)


def weight(graph, u, v):
    return graph.get_edge_data(u, v, {}).get('weight', ZERO)


def add_edge(graph, u, v, form):
    total = add(weight(graph, u, v), form)
    if any(total):
        graph.add_edge(u, v, weight=total)
    elif graph.has_edge(u, v):
        graph.remove_edge(u, v)


def reduced_form(form, support):
    """Eliminate the last allocation using sum ell = a+b+c."""
    last = form[3 + support[-1]]
    return tuple(form[j] + last for j in range(3)) + tuple(
        form[3 + index] - last for index in support[:-1]
    )


def corners(support):
    """Vertices of Delta_2 x Delta_(q-1), with r normalized to 1."""
    for old, allocation in product(range(3), range(len(support))):
        yield tuple(int(old == j) for j in range(3)) + tuple(
            int(allocation == j) for j in range(len(support) - 1)
        )


def evaluate(form, point):
    return sum(x * y for x, y in zip(form, point))


def positive(form, domain_corners):
    values = [evaluate(form, point) for point in domain_corners]
    return min(values) >= 0 and max(values) > 0


def serialize(graph):
    return [[u, v, data['weight']] for u, v, data in sorted(graph.edges(data=True))]


def dual_singleton(graph, center, infinity, boundary, support):
    """Closed rooted-dual formula for a uniform star plus boundary chords."""
    output = nx.Graph()
    output.add_nodes_from(v for v in graph if v != center)
    for u, v, data in graph.edges(data=True):
        if center not in (u, v):
            output.add_edge(u, v, weight=tuple(data['weight']) + (0, 0, 0))
    dual_vertex = list(boundary)
    counter = Counter()
    next_vertex = max(graph) + 1
    for j in support:
        ell = tuple(int(k == 3 + j) for k in range(6))
        dual_vertex[j] = next_vertex
        next_vertex += 1
        add_edge(output, boundary[j], dual_vertex[j], add(H, scale(-1, ell)))
        add_edge(output, infinity, dual_vertex[j], ell)
        opposite = [boundary[k] for k in range(3) if k != j]
        add_edge(output, *opposite, scale(-1, ell))
        counter[reduced_form(ell, support)] += 1
        counter[reduced_form(add(H, scale(-1, ell)), support)] -= 1
    for u, v in combinations(dual_vertex, 2):
        add_edge(output, u, v, R)
    result = nx.Graph()
    result.add_nodes_from(output)
    for u, v, data in output.edges(data=True):
        form = reduced_form(data['weight'], support)
        if any(form):
            result.add_edge(u, v, weight=form)
    return result, sorted((form, power) for form, power in counter.items() if power)


def certify_family(graph, center, infinity, boundary, support):
    output, gamma = dual_singleton(graph, center, infinity, boundary, support)
    q = len(support)
    points = list(corners(support))
    full = (4, 4, 4) + (0,) * (q - 1)
    for v in output:
        assert tuple(map(sum, zip(*(data['weight'] for data in output[v].values())))) == full

    # One representative per complementary pair. Both shores have >=2 vertices.
    vertices = sorted(output)
    cut_form = Counter()
    cut_witness = {}
    for mask in range(1, 1 << (len(vertices) - 1)):
        side = {vertices[0]} | {
            vertices[j + 1] for j in range(len(vertices) - 1) if mask >> j & 1
        }
        if not 2 <= len(side) <= len(vertices) - 2:
            continue
        crossing = [data['weight'] for u, v, data in output.edges(data=True)
                    if (u in side) != (v in side)]
        margin = tuple(x - y for x, y in zip(tuple(map(sum, zip(*crossing))), full))
        assert positive(margin, points), (center, infinity, boundary, support, side, margin)
        cut_form[margin] += 1
        cut_witness.setdefault(margin, sorted(side))

    zero = (0,) * (q + 2)
    half = (2, 2, 2) + (0,) * (q - 1)
    whole_triangles = []
    for triangle in combinations(output, 3):
        forms = [output.get_edge_data(u, v, {}).get('weight', zero)
                 for u, v in combinations(triangle, 2)]
        if tuple(map(sum, zip(*forms))) == half and all(positive(form, points) for form in forms):
            whole_triangles.append(triangle)

    if q == 1:
        renamed = nx.relabel_nodes(output, {max(graph) + 1: center})
        assert set(renamed) == set(graph)
        assert {frozenset((u, v)): data['weight'] for u, v, data in renamed.edges(data=True)} == {
            frozenset((u, v)): data['weight'] for u, v, data in graph.edges(data=True)
        }
        assert not gamma

    source_h_forms = [reduced_form(R, support)] * 3 + [
        reduced_form(tuple(int(k == 3 + j) for k in range(6)), support) for j in support
    ]
    assert tuple(map(sum, zip(*source_h_forms))) == full
    assert all(positive(form, points) and positive(tuple(x-y for x,y in zip(half, form)), points)
               for form in source_h_forms)

    return {
        'center': center, 'infinity': infinity, 'boundary': boundary,
        'positive_allocation_index': support,
        'parameter_basis': ['a', 'b', 'c'] + [f'ell_{boundary[j]}' for j in support[:-1]],
        'eliminated_allocation': f'ell_{boundary[support[-1]]}=a+b+c-sum(free ell)',
        'domain': 'a,b,c>0; every supported ell>0; sum supported ell=a+b+c',
        'domain_normalized_vertices': points,
        'source_h_exponents': source_h_forms,
        'gamma_new_over_old': gamma,
        'output_edges': serialize(output), 'output_vertex_count': len(output),
        'unchanged_up_to_center_relabel': q == 1,
        'regular_degree': full,
        'completed_cut_count': sum(cut_form.values()),
        'completed_cut_margin': [
            {'form': form, 'multiplicity': count, 'witness': cut_witness[form]}
            for form, count in sorted(cut_form.items())
        ],
        'all_completed_cuts_strict_on_entire_domain': True,
        'degree_three_vertices': [v for v in output if output.degree(v) == 3],
        'eligible_whole_triangles': whole_triangles,
    }


def scan(graph):
    eligibility = Counter()
    candidates = []
    separators = set()
    for boundary4 in combinations(sorted(graph), 4):
        outside = set(graph) - set(boundary4)
        components = list(nx.connected_components(graph.subgraph(outside)))
        if len(components) > 1:
            separators.add(boundary4)
        for mask in range(1, 1 << len(components)):
            inside = set().union(*(components[j] for j in range(len(components)) if mask >> j & 1))
            kind = 'proper' if inside != outside else 'whole'
            for infinity in boundary4:
                boundary = tuple(v for v in boundary4 if v != infinity)
                natural = graph.subgraph(inside | set(boundary)).copy()
                natural.remove_edges_from(combinations(boundary, 2))
                # Adding an outer apex is equivalent to these terminals being
                # cofacial. Merely adding K3 would allow a separating triangle.
                test = natural.copy()
                test.add_node('outer')
                test.add_edges_from(('outer', v) for v in boundary)
                planar = nx.check_planarity(test)[0]
                eligibility[(kind, len(inside), planar)] += 1
                if not planar:
                    continue
                assert len(inside) == 1
                center = next(iter(inside))
                assert set(graph[center]) == set(boundary4)
                assert all(data['weight'] == (1, 1, 1) for data in graph[center].values())
                for q in (1, 2, 3):
                    for support in combinations(range(3), q):
                        candidates.append(certify_family(graph, center, infinity, boundary, support))
    return {
        'four_separator_count': len(separators),
        'eligibility': [
            {'side': kind, 'interior_size': size, 'cofacial': planar, 'count': count}
            for (kind, size, planar), count in sorted(eligibility.items())
        ],
        'family_count': len(candidates),
        'output_count_by_vertex_count': dict(Counter(row['output_vertex_count'] for row in candidates)),
        'nontrivial_output_at_most_nine_vertices': sum(
            row['output_vertex_count'] <= 9 and not row['unchanged_up_to_center_relabel'] for row in candidates),
        'degree_three_activation_count': sum(bool(row['degree_three_vertices']) for row in candidates),
        'output_with_eligible_whole_triangle_count': sum(bool(row['eligible_whole_triangles']) for row in candidates),
        'family': candidates,
    }


def main():
    start = time.monotonic()
    source = load_graphs()
    report = {
        'scope': 'One static scan; initial K31,3 and K35,1 only; no orbit',
        'cut_criterion': 'For each 2<=|A|<=|V|-2: cut(A)-4r>0',
        'allocation_completeness': 'All nonempty supports and all positive real allocations summing to r',
        'gamma_orientation': 'P_output=(product Gamma(form)^power) P_input',
        'graph': {},
    }
    for label, deleted in ((31, 3), (35, 1)):
        report['graph'][f'K{label},{deleted}'] = scan(first_reduction(source[label], deleted))
    report['seconds'] = time.monotonic() - start
    assert report['seconds'] < 60, 'Bounded initial scan exceeded its 60-second budget'
    destination = WORK / 'relative-fourier-initial.json.gz'
    with gzip.open(destination, 'wt') as stream:
        json.dump(report, stream, separators=(',', ':'))
    brief = {name: {key: value for key, value in row.items() if key != 'family'}
             for name, row in report['graph'].items()}
    print(json.dumps({'seconds': report['seconds'], 'graph': brief}, indent=2))


if __name__ == '__main__':
    main()
