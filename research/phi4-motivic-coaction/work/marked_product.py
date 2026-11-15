"""Construct marked graph products from version-locked author edge data.

Run with uv run python research/phi4-motivic-coaction/work/marked_product.py.
This checks the graph construction; it does not evaluate graph amplitudes.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def profile(edges):
    degree = Counter(v for edge in edges for v in edge)
    mark = [edge for edge in edges if all(degree[v] == 3 for v in edge)]
    double_mark = [[a, b] for a, b in combinations(mark, 2) if not set(a) & set(b)]
    return {
        "vertex_count": len(degree),
        "edge_count": len(edges),
        "loop_count_connected": len(edges) - len(degree) + 1,
        "degree": dict(sorted(degree.items())),
        "trivalent": sorted(v for v in degree if degree[v] == 3),
        "eligible_edge": mark,
        "matching_number": 2 if double_mark else int(bool(mark)),
        "disjoint_pair": double_mark,
    }


def two_sum(left, left_mark, right, right_mark):
    mapping = dict(zip(right_mark, left_mark, strict=True))
    next_vertex = max(v for edge in left for v in edge) + 1
    for vertex in sorted({v for edge in right for v in edge} - set(right_mark)):
        mapping[vertex] = next_vertex
        next_vertex += 1
    combined = [list(edge) for edge in left if set(edge) != set(left_mark)]
    combined += [sorted(mapping[v] for v in edge)
                 for edge in right if set(edge) != set(right_mark)]
    return sorted(combined)


source_path = Path(__file__).with_name("marked-product-source.json")
source = json.loads(source_path.read_text())
result = {"source_file": source_path.name, "decompletion": {}, "product": {}}
for name, completed in source["completed_graph"].items():
    result["decompletion"][name] = {
        str(vertex): profile([edge for edge in completed if vertex not in edge])
        for vertex in sorted({v for edge in completed for v in edge})
    }

tetrahedron = [list(edge) for edge in combinations(range(1, 5), 2)]
ladder = [edge for edge in source["completed_graph"]["P6,3"] if 1 not in edge]
products = {
    "K4_times_P6,3_delete1": two_sum(ladder, [2, 3], tetrahedron, [1, 2]),
    "P6,3_delete1_squared": two_sum(ladder, [2, 3], ladder, [2, 3]),
}
for name, edge in products.items():
    result["product"][name] = {"edge": edge, **profile(edge)}

if result["product"]["K4_times_P6,3_delete1"]["loop_count_connected"] != 8:
    raise ValueError("Unexpected product loop order")
if result["product"]["P6,3_delete1_squared"]["loop_count_connected"] != 11:
    raise ValueError("Unexpected square loop order")
if any(max(item["degree"].values()) > 4 for item in result["product"].values()):
    raise ValueError("Product is outside the phi4 degree bound")
print(json.dumps(result, indent=2))
