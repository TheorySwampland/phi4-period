"""Compute only CT(Phi(q)^2 / product(s)) from saved exact forest supports."""

import json
from collections import Counter
from pathlib import Path


def main():
    base = Path(__file__).resolve().parent
    data = json.loads((base / "first-exterior-polynomial.json").read_text())
    result = {}
    for record in data["records"]:
        support = {}
        for color, polynomial in record["distance_coefficient"].items():
            for monomial in polynomial["monomial_edge_indices"]:
                key = tuple(monomial)
                assert key not in support
                assert len(key) == 6 and len(set(key)) == 6
                support[key] = color
        coefficient = Counter()
        for monomial, color in support.items():
            complement = tuple(e for e in range(1, 13) if e not in monomial)
            if complement in support:
                key = "*".join(sorted((color, support[complement])))
                coefficient[key] += 1
        result[record["label"]] = dict(sorted(coefficient.items()))
    output = {
        "meaning": "CT Phi(q)^2/product(s), ordered complementary forest-pair lookup; only degree-two auxiliary polynomial, no Martin prefix",
        "source_record": "first-exterior-polynomial.json",
        "result": result,
        "equal": result["31"] == result["35"],
    }
    (base / "first-exterior-residue.json").write_text(
        json.dumps(output, indent=2) + "\n"
    )
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
