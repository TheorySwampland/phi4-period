# /// script
# dependencies = ["networkx"]
# ///
"""Classify the version-locked He--Jiang fmap catalogue exactly.

Run:
    uv run research/martin-sequence-completeness/work/binary-admissibility.py \
        --fmap /tmp/binary-admissibility-2506/anc/fmap.m

The source contains repeated assignments; the final fint and f2b associations
are used, matching Wolfram evaluation order without executing downloaded code.
This checks the supplied mapped catalogue, not all graphs or all binary words.
"""

import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re

import networkx as nx


WORK = Path(__file__).resolve().parent


def split_top_level(text):
    depth = 0
    quoted = False
    start = 0
    result = []
    for index, char in enumerate(text):
        if char == '"':
            quoted = not quoted
        if quoted:
            continue
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        elif char == "," and depth == 0:
            result.append(text[start:index].strip())
            start = index + 1
    result.append(text[start:].strip())
    return result


def last_association(text, name, loop):
    pattern = rf"(?m)^{name}\[{loop}\]\s*=\s*<\|"
    start = list(re.finditer(pattern, text))[-1].end()
    return text[start:text.index("|>", start)]


def monomial(text):
    result = Counter()
    pattern = r"x\[\s*(\d+)\s*,\s*(\d+)\s*\](?:\s*\^\s*(\d+))?"
    for a, b, power in re.findall(pattern, text):
        result[tuple(sorted((int(a), int(b))))] += int(power or 1)
    remainder = re.sub(pattern, "", text)
    if not re.fullmatch(r"[\s()*1]*", remainder):
        raise ValueError(f"Unsupported monomial: {text}")
    return result


def primitive_cut_obstruction(graph):
    vertices = sorted(graph.nodes)
    for size in range(2, len(vertices) // 2 + 1):
        for side in combinations(vertices, size):
            subset = set(side)
            cut_size = sum((a in subset) != (b in subset) for a, b in graph.edges)
            if cut_size < 6:
                return {"side": list(side), "cut_size": cut_size}
    return None


def factor_at_three_cut(graph):
    for cut in combinations(sorted(graph.nodes), 3):
        remainder = graph.copy()
        remainder.remove_nodes_from(cut)
        components = list(nx.connected_components(remainder))
        if len(components) <= 1:
            continue
        assert len(components) == 2
        children = []
        for component in components:
            assert all(sum(w in component for w in graph.neighbors(v)) == 2 for v in cut)
            child = graph.subgraph(component | set(cut)).copy()
            child.add_edges_from(combinations(cut, 2))
            children.append(factor_at_three_cut(child))
        return {"cut": list(cut), "child": children}
    return {"vertices": sorted(graph.nodes), "edges": sorted(map(sorted, graph.edges))}


def leaves(tree):
    if "child" in tree:
        return [leaf for child in tree["child"] for leaf in leaves(child)]
    return [tree]


def triangle_signature(graph):
    return tuple(sorted(nx.triangles(graph).values()))


def attach_census_matches(tree, catalogue):
    for leaf in leaves(tree):
        graph = nx.Graph(leaf["edges"])
        loop = len(graph) - 2
        key = (loop, triangle_signature(graph))
        matches = []
        for label, candidate in catalogue[key]:
            matcher = nx.isomorphism.GraphMatcher(graph, candidate)
            if matcher.is_isomorphic():
                matches.append((label, dict(matcher.mapping)))
        assert len(matches) == 1, (loop, matches)
        leaf["census"], leaf["isomorphism_to_census"] = matches[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fmap", type=Path, required=True)
    parser.add_argument("--census", type=Path, default=WORK / "source/periods-1603.04289v2.txt")
    parser.add_argument("--martin", type=Path, default=WORK / "source/martin4-2304.05299v2.txt.gz")
    parser.add_argument("--output", type=Path, default=WORK / "binary-admissibility.json")
    args = parser.parse_args()
    source = args.fmap.read_bytes()
    text = source.decode()
    summary = []
    admissible = []
    for loop in range(4, 10):
        period = {}
        for rule in split_top_level(last_association(text, "f2b", loop)):
            label, value = rule.split("->", 1)
            period[int(label)] = value.strip()
        numerator_histogram = Counter()
        count = 0
        unit_labels = []
        for rule in split_top_level(last_association(text, "fint", loop)):
            label, value = rule.split("->", 1)
            label = int(label)
            numerator, denominator = value.split("/")
            powers = monomial(denominator)
            for edge, power in monomial(numerator).items():
                powers[edge] -= power
            degree = Counter()
            for (a, b), power in powers.items():
                degree[a] += power
                degree[b] += power
            assert len(degree) == loop + 4 and all(value == 4 for value in degree.values())
            negative_count = -sum(value for value in powers.values() if value < 0)
            numerator_histogram[negative_count] += 1
            count += 1
            if negative_count or any(value not in (0, 1) for value in powers.values()):
                continue
            graph = nx.Graph(edge for edge, value in powers.items() if value)
            obstruction = primitive_cut_obstruction(graph)
            assert obstruction is None, (loop, label, obstruction)
            unit_labels.append(label)
            admissible.append({
                "source_loop": loop,
                "fgraph": label,
                "vertices": loop + 4,
                "phi4_loop": loop + 2,
                "period_data_literal": period[label],
                "edges": sorted(map(sorted, graph.edges)),
                "primitive": True,
                "factorization": factor_at_three_cut(graph),
            })
        summary.append({
            "source_loop": loop,
            "record_count": count,
            "numerator_multiplicity_histogram": dict(sorted(numerator_histogram.items())),
            "unit_primitive_index": unit_labels,
        })
    wanted_loops = {
        len(leaf["vertices"]) - 2
        for record in admissible
        for leaf in leaves(record["factorization"])
    }
    census_source = args.census.read_bytes()
    catalogue = defaultdict(list)
    for match in re.finditer(r"Period\[(\d+),(\d+)\]:=\[\[(.*?)\]", census_source.decode()):
        loop, index = map(int, match.group(1, 2))
        if loop not in wanted_loops:
            continue
        edges = [tuple(map(int, edge)) for edge in re.findall(r"\{(\d+),\s*(\d+)\}", match.group(3))]
        graph = nx.Graph(edges)
        catalogue[(loop, triangle_signature(graph))].append((f"P{loop},{index}", graph))
    for record in admissible:
        attach_census_matches(record["factorization"], catalogue)
        record["factor_label"] = sorted(leaf["census"] for leaf in leaves(record["factorization"]))

    by_label = {(row["source_loop"], row["fgraph"]): row for row in admissible}
    source_graph = nx.Graph(by_label[8, 1976]["edges"])
    target_graph = nx.Graph(by_label[8, 2528]["edges"])
    side = {1, 6, 7, 10, 12}
    permutation = {3: 5, 5: 3, 9: 11, 11: 9}
    twisted_edges = []
    for a, b in source_graph.edges:
        if a in side and b in permutation:
            b = permutation[b]
        elif b in side and a in permutation:
            a = permutation[a]
        twisted_edges.append((a, b))
    twisted = nx.Graph(twisted_edges)
    mapping = {1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 6, 7: 8, 8: 7, 9: 11, 10: 10, 11: 9, 12: 12}
    assert set(map(frozenset, nx.relabel_nodes(twisted, mapping).edges)) == set(map(frozenset, target_graph.edges))
    assert all(degree == 4 for _, degree in twisted.degree)
    product_first = by_label[8, 2442]
    product_second = by_label[8, 2544]
    assert product_first["factor_label"] == product_second["factor_label"] == ["P4,1"] * 3
    assert not nx.is_isomorphic(nx.Graph(product_first["edges"]), nx.Graph(product_second["edges"]))
    output = {
        "scope": "The final version-locked fmap associations for mapped f-graphs at source loops 4 through 9; not all graphs or all binary words.",
        "source_url": "https://arxiv.org/src/2506.20095v3/anc/fmap.m",
        "source_sha256": sha256(source).hexdigest(),
        "assignment_rule": "Use the last fint[L] and f2b[L] assignments; preceding blocks include superseded index maps.",
        "census_sha256": sha256(census_source).hexdigest(),
        "summary": summary,
        "admissible": admissible,
        "equal_pair_certificate": [
            {
                "pair": [[8, 2442], [8, 2544]],
                "mechanism": "Three-vertex-cut product",
                "factor_label": ["P4,1"] * 3,
                "first_Martin_term": 2744,
                "all_index_identity": "M(G^[r]) = M(P4,1^[r])^3 for both graphs and every r>=1.",
            },
            {
                "pair": [[8, 1976], [8, 2528]],
                "census_pair": ["P10,33", "P10,19"],
                "mechanism": "Ordinary double-transposition twist",
                "cut": [3, 5, 9, 11],
                "side": sorted(side),
                "double_transposition": [[3, 5], [9, 11]],
                "isomorphism_after_twist": mapping,
                "all_index_identity": "Equal Martin sequences by the established twist identity.",
            },
        ],
    }
    if args.martin.exists():
        martin_source = args.martin.read_bytes()
        martin_text = gzip.decompress(martin_source).decode()
        prefix = {}
        for index in (19, 33):
            prefix[f"P10,{index}"] = {}
            for term in (1, 2):
                pattern = rf"(?m)^Martin{term}\[10,{index}\]:=(.*?);$"
                prefix[f"P10,{index}"][f"M{term}"] = re.search(pattern, martin_text).group(1)
        assert prefix["P10,19"] == prefix["P10,33"]
        output["published_Martin_prefix"] = {
            "source_reference": "Panzer--Yeats arXiv:2304.05299v2 supplementary Martin data",
            "source_file": args.martin.name,
            "source_sha256": sha256(martin_source).hexdigest(),
            "value_literal": prefix,
            "role": "Published finite evidence; the twist certificate proves equality for every index.",
        }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"summary": summary, "admissible_count": len(admissible), "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
