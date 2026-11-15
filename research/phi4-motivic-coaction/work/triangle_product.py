"""Completed triangle gluing and explicit third power of the six-loop graph.

The general cut proof and canonical framing are in triangle-product-route.md.
Run with uv run --no-project python <script>.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).parent
SOURCE = ROOT / 'marked-product-source.json'

def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))

def vertices(edges):
    return sorted({v for e in edges for v in e})

def triangle_edges(triangle):
    return {edge(a, b) for a, b in combinations(triangle, 2)}

def triangles(edges):
    return [t for t in combinations(vertices(edges), 3)
            if triangle_edges(t) <= edges]

def degree(edges, v):
    return sum(v in e for e in edges)

def remove_vertex(edges, v):
    return {e for e in edges if v not in e}

def glue(left, right, left_triangle, right_triangle, unused_left, unused_right):
    """Labeled gluing, with a bijection in the supplied port order."""
    mapping = dict(zip(right_triangle, left_triangle))
    fresh = max(vertices(left)) + 1
    for v in vertices(right):
        if v not in mapping:
            mapping[v] = fresh
            fresh += 1
    mapped_right = {edge(mapping[a], mapping[b]) for a, b in right}
    selected = triangle_edges(left_triangle)
    assert selected <= left and selected <= mapped_right
    output = (left - selected) | (mapped_right - selected)
    remaining_right = tuple(mapping[v] for v in unused_right)
    marks = (tuple(unused_left), remaining_right)
    assert triangle_edges(marks[0]) <= output
    assert triangle_edges(marks[1]) <= output
    assert not triangle_edges(marks[0]) & triangle_edges(marks[1])
    assert len(output) == len(left) + len(right) - 6
    assert len(vertices(output)) == len(vertices(left)) + len(vertices(right)) - 3
    assert all(degree(output, v) == 4 for v in vertices(output))
    anchor, a, b = left_triangle
    h1 = remove_vertex(left, anchor)
    h2 = remove_vertex(mapped_right, anchor)
    mark = edge(a, b)
    assert mark in h1 and mark in h2
    assert all(degree(h, v) == 3 for h in (h1, h2) for v in (a, b))
    assert remove_vertex(output, anchor) == (h1 - {mark}) | (h2 - {mark})
    return output, marks, {
        'gluing_triangle': list(left_triangle),
        'right_vertex_map': mapping,
        'deleted_port_for_two_sum': anchor,
        'eligible_two_sum_edge': list(mark),
        'two_sum_equality': True,
    }

def cuts(edges):
    """Inspect each unordered nontrivial vertex cut once."""
    vv = vertices(edges)
    n = len(vv)
    index = {v: i for i, v in enumerate(vv)}
    masks = [0] * n
    for a, b in edges:
        masks[index[a]] |= 1 << index[b]
        masks[index[b]] |= 1 << index[a]
    all_bits = (1 << n) - 1
    histogram = Counter()
    minimum = n * 4
    minimizer = None
    # Every unordered cut has one side containing the first vertex.
    for rest in range(1 << (n - 1)):
        subset = (rest << 1) | 1
        size = subset.bit_count()
        if not (2 <= size <= n - 2):
            continue
        complement = all_bits ^ subset
        active = subset
        boundary = 0
        while active:
            bit = active & -active
            i = bit.bit_length() - 1
            boundary += (masks[i] & complement).bit_count()
            active ^= bit
        histogram[boundary] += 1
        if boundary < minimum:
            minimum = boundary
            minimizer = [vv[i] for i in range(n) if subset & (1 << i)]
    assert minimum >= 6
    return {
        'checked_nontrivial_unordered_cuts': sum(histogram.values()),
        'minimum': minimum,
        'minimum_witness': minimizer,
        'histogram': dict(sorted(histogram.items())),
    }

def main():
    data = json.loads(SOURCE.read_text())
    base = {edge(*e) for e in data['completed_graph']['P6,3']}
    all_triangles = triangles(base)
    assert all_triangles == [(1, 2, 3), (1, 2, 4), (5, 7, 8), (6, 7, 8)]
    first, second = (1, 2, 3), (5, 7, 8)
    graph = base
    marks = (first, second)
    output = []
    for power in (2, 3):
        graph, marks, construction = glue(graph, base, marks[0], first, marks[1], second)
        completed_count = len(vertices(graph))
        loop = completed_count - 2
        assert loop == 5 * power + 1
        cut_record = cuts(graph)
        output.append({
            'power_of_J': power,
            'completed_vertex_count': completed_count,
            'completed_edge_count': len(graph),
            'decompletion_loop_order': loop,
            'retained_triangle_marks': [list(t) for t in marks],
            'completed_edges': [list(e) for e in sorted(graph)],
            'construction': construction,
            'cut_certificate': cut_record,
        })
    result = {
        'scope': 'Exact completed triangle product construction and new J^2/J^3 graph certificates; no numerical amplitude evaluation',
        'source_file': SOURCE.name,
        'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'C63_triangles': [list(t) for t in all_triangles],
        'initial_disjoint_marks': [list(first), list(second)],
        'product': output,
        'general_graph_formula': 'h(product of factors)=1+sum_i(h_i-1)',
        'canonical_result': 'Completion plus the canonical eligible two-sum gives A_Z[J] contained in V, with arbitrary finite powers of J',
        'proof_status': 'General cut, mark and relative-framing arguments recorded in triangle-product-route.md; awaiting review',
    }
    (ROOT / 'triangle-product.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({
        'C63_triangles': result['C63_triangles'],
        'product': [{
            'power': p['power_of_J'],
            'loops': p['decompletion_loop_order'],
            'vertices': p['completed_vertex_count'],
            'minimum_nontrivial_cut': p['cut_certificate']['minimum'],
            'cut_count': p['cut_certificate']['checked_nontrivial_unordered_cuts'],
            'retained_marks': p['retained_triangle_marks'],
        } for p in output],
    }, indent=2))

if __name__ == '__main__':
    main()
