"""Exact facet certificate for the surviving first-core convergence cones."""

from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path

from exceptional_pair import first_reduction, load_graphs, SOURCE


WORK = Path(__file__).resolve().parent
FACETS = ((0, 1, 1), (2, 1, 2), (2, 2, 1))


def coordinates(form):
    # form = x*(r-a) + y*(2r-b) + z*(2r-c).
    a, b, c = map(Fraction, form)
    y = (a / 2 + c - b) / 2
    z = a / 2 - y
    x = b - y - 2 * z
    result = (x, y, z)
    assert all(sum(result[j] * FACETS[j][i] for j in range(3)) == form[i] for i in range(3))
    assert min(result) >= 0 and max(result) > 0
    return [str(value) for value in result]


def main():
    records = []
    for label, removed in ((31, 3), (35, 1)):
        core = first_reduction(load_graphs()[label], removed)
        vertices = sorted(core)
        forms = defaultdict(list)
        for mask in range(1 << (len(vertices) - 1)):
            shore = {vertices[-1]} | {
                vertices[i] for i in range(len(vertices) - 1) if (mask >> i) & 1
            }
            if not 2 <= len(shore) <= len(vertices) - 2:
                continue
            form = tuple(sum(
                data["weight"][i] for u, v, data in core.edges(data=True)
                if (u in shore) != (v in shore)
            ) - 4 for i in range(3))
            divisor = gcd(*form)
            assert divisor > 0
            primitive = tuple(value // divisor for value in form)
            forms[primitive].append({"shore": sorted(shore), "positive_scale": divisor})
        assert all(facet in forms for facet in FACETS)
        records.append({
            "label": label,
            "removed_vertex": removed,
            "cut_count_mod_complement": sum(map(len, forms.values())),
            "primitive_cut_forms": [{
                "form": form,
                "nonnegative_facet_coordinates": coordinates(form),
                "cuts": cuts,
            } for form, cuts in sorted(forms.items())],
            "facet_witnesses": [{"form": facet, **forms[facet][0]} for facet in FACETS],
        })
    output = {
        "meaning": "Exact maximal strict completed-cut cone, allowing signed edges",
        "facets_positive": FACETS,
        "normalized_vertices": [[-3, 2, 2], [1, -2, 2], [1, 2, -2]],
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "records": records,
    }
    (WORK / "first-core-domain.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"common_domain": "a<r, b<2r, c<2r; r=a+b+c",
                      "cut_counts": [row["cut_count_mod_complement"] for row in records]}))


if __name__ == "__main__":
    main()
