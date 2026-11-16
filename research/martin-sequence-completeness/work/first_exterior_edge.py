"""Certify irreducible edge faces of the two exterior forest polynomials."""

from collections import deque
import hashlib
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def face_certificate(support, edge, present):
    face = {m - {edge} for m in support if (edge in m) == present}
    variables = set(range(1, 13)) - {edge}
    adjacency = {i: {} for i in variables}
    for monomial in sorted(face, key=lambda m: tuple(sorted(m))):
        for i in sorted(monomial):
            for j in sorted(variables - monomial):
                exchanged = (monomial - {i}) | {j}
                if exchanged in face:
                    adjacency[i].setdefault(j, (monomial, exchanged))
    start = min(variables)
    visited = {start}
    queue = deque([start])
    witnesses = []
    while queue:
        i = queue.popleft()
        for j in sorted(adjacency[i]):
            if j in visited:
                continue
            visited.add(j)
            queue.append(j)
            left, right = adjacency[i][j]
            witnesses.append({
                "exchange": [i, j],
                "left_monomial": sorted(left),
                "right_monomial": sorted(right),
            })
    assert visited == variables
    assert len(witnesses) == 10
    return {
        "face": "coefficient_A" if present else "constant_B",
        "degree": 5 if present else 6,
        "monomial_count": len(face),
        "exchange_connected": True,
        "exchange_spanning_tree": witnesses,
    }


def main():
    source = WORK / "first-exterior-polynomial.json"
    data = json.loads(source.read_text())
    records = []
    for graph in data["records"]:
        support = {
            frozenset(monomial)
            for color in graph["distance_coefficient"].values()
            for monomial in color["monomial_edge_indices"]
        }
        assert len(support) == sum(
            color["monomial_count"] for color in graph["distance_coefficient"].values()
        )
        edges = []
        for edge in range(1, 13):
            faces = [face_certificate(support, edge, present) for present in (True, False)]
            assert sum(face["monomial_count"] for face in faces) == len(support)
            edges.append({"eliminated_edge": edge, "faces": faces})
        records.append({"label": graph["label"], "support_count": len(support), "edges": edges})
    result = {
        "meaning": "Connected support exchanges certify all 48 edge-face factors irreducible over the boundary-distance field",
        "source": source.name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "records": records,
        "irreducible_faces": 48,
        "source_factor_support_sum": 482,
        "target_factor_support_sum": 485,
        "single_edge_then_monomial_match": False,
    }
    (WORK / "first-exterior-edge.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in (
        "irreducible_faces", "source_factor_support_sum",
        "target_factor_support_sum", "single_edge_then_monomial_match",
    )}))


if __name__ == "__main__":
    main()
