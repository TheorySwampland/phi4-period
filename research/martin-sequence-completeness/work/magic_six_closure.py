# /// script
# requires-python = ">=3.11"
# dependencies = ["networkx", "pymupdf", "shapely"]
# ///
"""Exact graph closure data for the six-loop magic identity, not period numerics.

Run with uv run magic_six_closure.py --notebook <nb> --archive <source-tar>.
The two author sources remain in a local reading cache, outside this output.
"""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import tarfile

import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher, categorical_edge_match
import pymupdf
from shapely.geometry import LineString, Point
from shapely.ops import polygonize


WORK = Path(__file__).resolve().parent
NOTEBOOK_URL = "https://arxiv.org/src/2308.07219v2/anc/Periods_6loop_Correlator.nb"
ARCHIVE_URL = "https://arxiv.org/src/2502.08871v2"
NOTEBOOK_SHA = "da466b91c2d4bf4d0f4e24243ef2bcef6fbd180285a490686bfb6e15263b11ba"
ARCHIVE_SHA = "c70dd027421412c43eb3e1b53bbc2567073f8efa7dd78286907d1b91e6008465"
FIGURE_INDEX = {61: 25, 62: 17, 63: 8, 64: 2, 65: 1, 66: 23, 67: 6, 68: 14}
RAW_COEFFICIENT = {25: -4, 17: -4, 8: 2, 2: 2, 1: 2, 23: 2, 6: -2, 14: 1}
EDGE_MATCH = categorical_edge_match("weight", 1)


def row(box):
    assert box[0] == "RowBox"
    return box[1][0]


def parse_first_box(text):
    start = text.index("RowBox[", text.index("Cell[BoxData["))
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[A-Za-z][A-Za-z0-9]*|\d+|[\[\]{},]', text[start:])
    position = 0

    def parse():
        nonlocal position
        token = tokens[position]
        position += 1
        if token == "{":
            result = []
            while tokens[position] != "}":
                result.append(parse())
                if tokens[position] == ",":
                    position += 1
            position += 1
            return result
        if token.startswith('"'):
            return json.loads(token)
        if tokens[position] == "[":
            position += 1
            args = []
            while tokens[position] != "]":
                args.append(parse())
                if tokens[position] == ",":
                    position += 1
            position += 1
            return token, args
        return token

    return parse()


def monomial_powers(box):
    """Return numerator-positive powers of q_ij=x_ij^2, without evaluating code."""
    if isinstance(box, str):
        assert box in ("1", " ", "(", ")"), box
        return Counter()
    head, args = box
    if head == "SubsuperscriptBox":
        assert args[0] == "x"
        first, comma, second = row(args[1])
        assert comma == ","
        exponent = int(args[2])
        assert exponent % 2 == 0
        return Counter({tuple(sorted((int(first), int(second)))): exponent // 2})
    if head == "FractionBox":
        result = monomial_powers(args[0])
        result.subtract(monomial_powers(args[1]))
        return result
    assert head == "RowBox", head
    result = Counter()
    sign = 1
    for part in args[0]:
        if part == "/":
            sign = -1
        else:
            for edge, exponent in monomial_powers(part).items():
                result[edge] += sign * exponent
    return result


def notebook_graphs(data):
    entries = row(row(parse_first_box(data.decode()))[1])
    assert all(separator == "," for separator in entries[1::2])
    graphs = {}
    for index, term in enumerate(entries[::2], 1):
        powers = monomial_powers(term)
        graph = nx.Graph()
        graph.add_nodes_from(range(1, 11))
        for edge, exponent in powers.items():
            if exponent:
                graph.add_edge(*edge, weight=-exponent)
        assert all(sum(d["weight"] for _, _, d in graph.edges(v, data=True)) == 4 for v in graph)
        graphs[index] = graph
    assert len(graphs) == 26
    return graphs


def figure_seed(pdf_bytes):
    """Read the fixed source vector diagram as a dual position graph."""
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    page = doc[0]
    solid, dashed = [], []
    for drawing in page.get_drawings():
        if drawing["type"] != "s":
            continue
        for item in drawing["items"]:
            if item[0] not in ("l", "c"):
                continue
            start = tuple(round(float(a), 3) for a in item[1])
            end = tuple(round(float(a), 3) for a in item[-1])
            if drawing["dashes"] != "[] 0":
                dashed.append((start, end))
            elif all(25.714 <= v <= 118.286 for point in (start, end) for v in point):
                assert item[0] == "l"
                solid.append((start, end))
    faces = sorted(polygonize([LineString(e) for e in solid]), key=lambda p: (p.centroid.y, p.centroid.x))
    assert len(faces) == 6
    labels = {i: chr(65 + i) for i in range(6)}

    def face_at(point):
        hits = [labels[i] for i, polygon in enumerate(faces) if polygon.contains(Point(point))]
        if hits:
            assert len(hits) == 1
            return hits[0]
        x, y = point
        if x < 25.714:
            return "1"
        if y < 25.714:
            return "2"
        if x > 118.286:
            return "3"
        if y > 118.286:
            return "4"
        raise ValueError(("Unassigned numerator endpoint", point))

    denominator = []
    for start, end in solid:
        middle = Point((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
        hits = [labels[i] for i, polygon in enumerate(faces) if polygon.boundary.distance(middle) < 0.001]
        if len(hits) == 1:
            if abs(middle.x - 25.715) < 0.01:
                hits.append("1")
            elif abs(middle.y - 25.715) < 0.01:
                hits.append("2")
            elif abs(middle.x - 118.285) < 0.01:
                hits.append("3")
            elif abs(middle.y - 118.285) < 0.01:
                hits.append("4")
        assert len(hits) == 2
        denominator.append(sorted(hits))
    numerator = [sorted((face_at(start), face_at(end))) for start, end in dashed]
    graph = nx.Graph()
    graph.add_nodes_from(list("1234ABCDEF"))
    for edge in denominator:
        graph.add_edge(*edge, weight=1)
    for edge in numerator:
        assert not graph.has_edge(*edge)
        graph.add_edge(*edge, weight=-1)
    net = {v: sum(d["weight"] for _, _, d in graph.edges(v, data=True)) for v in graph}
    assert all(net[v] == 4 for v in "ABCDEF")
    assert net["1"] == net["3"] and net["2"] == net["4"]
    return graph, {"denominator": sorted(denominator), "numerator": sorted(numerator), "net_degree": net}


def catalogue_graphs():
    source = WORK / "source" / "periods-1603.04289v2.txt"
    result = {}
    for line in source.read_text().splitlines():
        match = re.match(r"Period\[8,(\d+)\]:=", line)
        if match:
            edges = [tuple(map(int, e)) for e in re.findall(r"\{(\d+), (\d+)\}", line.split("],", 1)[0])]
            result[int(match[1])] = nx.Graph(edges)
    return result


def graph_edges(graph, sign):
    return [[u, v, d["weight"]] for u, v, d in graph.edges(data=True) if d["weight"] * sign > 0]


def min_nontrivial_cut(graph):
    values = []
    for size in range(2, len(graph) // 2 + 1):
        for vertices in combinations(graph, size):
            subset = set(vertices)
            values.append(sum((u in subset) != (v in subset) for u, v in graph.edges()))
    return min(values)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--notebook", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=WORK / "magic-six-closure.json")
    args = parser.parse_args()
    notebook = args.notebook.read_bytes()
    archive_data = args.archive.read_bytes()
    assert sha256(notebook).hexdigest() == NOTEBOOK_SHA
    assert sha256(archive_data).hexdigest() == ARCHIVE_SHA
    graphs = notebook_graphs(notebook)
    catalogue = catalogue_graphs()
    numerator_free = [i for i, g in graphs.items() if not graph_edges(g, -1)]
    report = {
        "purpose": "Exact signed-graph closure and admissibility; no numerical period inference",
        "source": [
            {"url": NOTEBOOK_URL, "sha256": NOTEBOOK_SHA},
            {"url": ARCHIVE_URL, "sha256": ARCHIVE_SHA},
        ],
        "catalogue_size": len(graphs),
        "numerator_free_fgraph": numerator_free,
        "numerator_free_match": {
            str(i): [j for j, g in catalogue.items() if nx.is_isomorphic(graphs[i], g)]
            for i in numerator_free
        },
        "standard_closure": [],
        "alternative_unit_closure": [],
        "target": {},
    }
    seeds = {}
    with tarfile.open(args.archive) as archive:
        for figure, expected_index in FIGURE_INDEX.items():
            member = f"graph/magic{figure}.pdf"
            pdf = archive.extractfile(member).read()
            seed, data = figure_seed(pdf)
            seeds[figure] = seed
            closed = seed.copy()
            for edge in ("12", "23", "34", "14"):
                closed.add_edge(*edge, weight=1)
            for edge, weight in [("13", 2 - data["net_degree"]["1"]), ("24", 2 - data["net_degree"]["2"])]:
                if weight:
                    closed.add_edge(*edge, weight=weight)
            matcher = GraphMatcher(closed, graphs[expected_index], edge_match=EDGE_MATCH)
            assert matcher.is_isomorphic(), (figure, expected_index)
            record = {
                "figure": figure, "fgraph_index": expected_index,
                "raw_period_coefficient": RAW_COEFFICIENT[expected_index],
                "figure_pdf_sha256": sha256(pdf).hexdigest(),
                "position_seed": data,
                "closure_isomorphism": matcher.mapping,
                "numerator": graph_edges(graphs[expected_index], -1),
                "denominator": graph_edges(graphs[expected_index], 1),
                "automorphism_order": sum(1 for _ in GraphMatcher(graphs[expected_index], graphs[expected_index], edge_match=EDGE_MATCH).isomorphisms_iter()),
            }
            assert record["numerator"]
            report["standard_closure"].append(record)
    for added in [[("1", "3"), ("1", "2"), ("3", "4")], [("1", "3"), ("1", "4"), ("2", "3")]]:
        graph = seeds[68].copy()
        graph.add_edges_from((u, v, {"weight": 1}) for u, v in added)
        assert all(degree == 4 for _, degree in graph.degree())
        cut = min_nontrivial_cut(graph)
        assert cut >= 6
        matches = []
        for label, candidate in catalogue.items():
            matcher = GraphMatcher(graph, candidate)
            if matcher.is_isomorphic():
                matches.append({"period_label": [8, label], "isomorphism": matcher.mapping})
        report["alternative_unit_closure"].append({
            "figure": 68, "added_edges": added, "minimum_nontrivial_cut": cut,
            "catalogue_match": matches,
        })
    for label in (31, 35):
        graph = catalogue[label]
        report["target"][str(label)] = {
            "planar": nx.check_planarity(graph)[0],
            "planar_decompletion": [
                vertex for vertex in graph
                if nx.check_planarity(graph.subgraph([v for v in graph if v != vertex]))[0]
            ],
        }
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "standard_closure_indices": list(FIGURE_INDEX.values()),
        "all_standard_closures_have_numerators": True,
        "numerator_free_fgraph": numerator_free,
        "numerator_free_match": report["numerator_free_match"],
        "alternative_unit_match": [
            [m["period_label"] for m in record["catalogue_match"]]
            for record in report["alternative_unit_closure"]
        ],
        "target": report["target"],
    }, indent=2))


if __name__ == "__main__":
    main()
