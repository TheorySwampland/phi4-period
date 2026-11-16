"""Exact marked two-forest polynomials for the remaining first-core exteriors.

Run with:
    uv run --with sympy research/martin-sequence-completeness/work/first-exterior-polynomial.py

The output contains every squarefree monomial of each distance coefficient.
No Martin-sequence term, graph orbit, or numerical integral is computed.
"""

from hashlib import sha256
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

import sympy as sp


WORK = Path(__file__).resolve().parent
PAIRS = ((0, 1), (0, 2), (1, 2))
NAMES = ("01", "0z", "1z")


def exact_saddle(records):
    """Evaluate the already identified candidates in Q(sqrt(6)); no optimizer."""
    def add(a, b):
        return a[0] + b[0], a[1] + b[1]

    def neg(a):
        return -a[0], -a[1]

    def mul(a, b):
        return a[0] * b[0] + 6 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]

    def inv(a):
        norm = a[0] ** 2 - 6 * a[1] ** 2
        return a[0] / norm, -a[1] / norm

    def encode(a):
        return list(map(str, a))

    zero = Fraction(0), Fraction(0)
    one = Fraction(1), Fraction(0)
    two = Fraction(2), Fraction(0)
    half = Fraction(1, 2), Fraction(0)
    t = Fraction(0), Fraction(1, 3)
    p = Fraction(9, 10), Fraction(1, 10)
    candidates = {
        31: [one, t, one, t, p, one, inv(p), t, inv(p), inv(p), t, one],
        35: [one, t, t, one, one, one, one, inv(t), one, one, inv(t), one],
    }

    def product(values):
        result = one
        for value in values:
            result = mul(result, value)
        return result

    def determinant(matrix):
        matrix = [row[:] for row in matrix]
        result = one
        for i in range(len(matrix)):
            pivot = next(j for j in range(i, len(matrix)) if matrix[j][i] != zero)
            if pivot != i:
                matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
                result = neg(result)
            pivot_value = matrix[i][i]
            result = mul(result, pivot_value)
            for j in range(i + 1, len(matrix)):
                ratio = mul(matrix[j][i], inv(pivot_value))
                for k in range(i + 1, len(matrix)):
                    matrix[j][k] = add(matrix[j][k], neg(mul(ratio, matrix[i][k])))
                matrix[j][i] = zero
        return result

    output = []
    for record in records:
        scales = candidates[record["label"]]
        total, included = zero, [zero] * 12
        pair = [[zero for _ in range(11)] for _ in range(11)]
        colors = {}
        for name, coefficient in record["distance_coefficient"].items():
            value = zero
            for term in coefficient["monomial_edge_indices"]:
                monomial = product(scales[i - 1] for i in term)
                value = add(value, monomial)
                for i in term:
                    included[i - 1] = add(included[i - 1], monomial)
                    if i < 12:
                        for j in term:
                            if j < 12:
                                pair[i - 1][j - 1] = add(pair[i - 1][j - 1], monomial)
            colors[name] = value
            total = add(total, value)
        residual = [add(mul(two, value), neg(total)) for value in included]
        assert all(value == zero for value in residual)
        hessian = [
            [add(mul(two, mul(value, inv(total))), neg(half)) for value in row]
            for row in pair
        ]
        output.append({
            "label": record["label"],
            "edge_scale_in_Q_sqrt6": list(map(encode, scales)),
            "Phi_at_candidate_in_Q_sqrt6": encode(total),
            "stationarity_residual_2s_dPhi_minus_Phi": list(map(encode, residual)),
            "capacity_in_Q_sqrt6": encode(mul(mul(total, total), inv(product(scales)))),
            "hessian_gauge_log_s12_0_in_Q_sqrt6": [
                list(map(encode, row)) for row in hessian
            ],
            "hessian_determinant_in_Q_sqrt6": encode(determinant(hessian)),
            "distance_coefficient_at_candidate_in_Q_sqrt6": {
                name: encode(value) for name, value in colors.items()
            },
            "distance_coefficient_fraction_at_candidate_in_Q_sqrt6": {
                name: encode(mul(value, inv(total))) for name, value in colors.items()
            },
        })
    assert output[0]["capacity_in_Q_sqrt6"] == output[1]["capacity_in_Q_sqrt6"]
    assert output[0]["hessian_determinant_in_Q_sqrt6"] == output[1]["hessian_determinant_in_Q_sqrt6"]
    return {
        "meaning": "Exact stationary point and global minimum certificate by logarithmic convexity",
        "field_basis": ["1", "sqrt(6)"],
        "record": output,
        "equal_global_minimum": True,
        "hessian_determinant_target_over_source_in_Q_sqrt6": ["1", "0"],
    }


def two_forest_color(vertices, edges, selected, external):
    parent = {vertex: vertex for vertex in vertices}

    def root(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    for index in selected:
        left, right = map(root, edges[index])
        if left == right:
            return None
        parent[left] = right
    components = {}
    for vertex in vertices:
        components.setdefault(root(vertex), []).append(vertex)
    if len(components) != 2:
        return None
    marked = [
        tuple(i for i, terminal in enumerate(external) if terminal in component)
        for component in components.values()
    ]
    if sorted(map(len, marked)) != [1, 2]:
        return None
    return next(group for group in marked if len(group) == 2)


def analyze(record):
    edges = [tuple(edge) for edge in record["finite_nonconstant_edges"]]
    vertices = sorted({v for edge in edges for v in edge})
    external = record["ordered_boundary_zero_one_z_infinity"][:3]
    internal = sorted(set(vertices) - set(external))
    assert len(edges) == 12 and len(vertices) == 8 and len(internal) == 5
    variable = sp.symbols("s1:13")
    monomial = {pair: [] for pair in PAIRS}
    for selected in combinations(range(12), 6):
        color = two_forest_color(vertices, edges, selected, external)
        if color is not None:
            monomial[color].append(selected)
    polynomial = {
        pair: sum(sp.prod(variable[index] for index in term) for term in monomial[pair])
        for pair in PAIRS
    }

    position = {vertex: i for i, vertex in enumerate(vertices)}
    laplacian = sp.zeros(8)
    for edge, weight in zip(edges, variable):
        i, j = map(position.get, edge)
        laplacian[i, i] += weight
        laplacian[j, j] += weight
        laplacian[i, j] -= weight
        laplacian[j, i] -= weight
    ip = [position[v] for v in internal]
    ep = [position[v] for v in external]
    q = laplacian.extract(ip, ip)
    vectors = [
        -laplacian.extract(ip, [position[terminal]])
        for terminal in external
    ]
    assert all(laplacian[ep[i], ep[j]] == 0 for i, j in PAIRS)

    needed = set()
    for i, j in PAIRS:
        for a in range(5):
            for b in range(5):
                if vectors[i][a] != 0 and vectors[j][b] != 0:
                    needed.add((a, b))
    adjugate = {
        (a, b): (-1) ** (a + b) * q.minor_submatrix(b, a).det(method="berkowitz")
        for a, b in needed
    }
    output = {
        "label": record["label"],
        "external_zero_one_z": external,
        "internal_order": internal,
        "edge_variable": [
            {"variable": str(weight), "edge": edge}
            for edge, weight in zip(edges, variable)
        ],
        "internal_laplacian": [[str(q[i, j]) for j in range(5)] for i in range(5)],
        "coupling_vector": [[str(entry) for entry in vector] for vector in vectors],
        "distance_coefficient": {},
    }
    for name, pair in zip(NAMES, PAIRS):
        i, j = pair
        schur = sum(
            vectors[i][a] * adjugate[a, b] * vectors[j][b]
            for a, b in needed
            if vectors[i][a] != 0 and vectors[j][b] != 0
        )
        exact_check = sp.expand(schur - polynomial[pair]) == 0
        assert exact_check
        content, factors = sp.factor_list(polynomial[pair], *variable)
        output["distance_coefficient"][name] = {
            "degree": 6,
            "monomial_count": len(monomial[pair]),
            "monomial_edge_indices": [
                [index + 1 for index in term] for term in monomial[pair]
            ],
            "coefficient_of_each_monomial": 1,
            "variable_incidence_count": [
                sum(index in term for term in monomial[pair]) for index in range(12)
            ],
            "schur_complement_identity_exact": exact_check,
            "rational_factorization_content": str(content),
            "irreducible_factor_degree_and_multiplicity": [
                [int(sp.total_degree(factor)), multiplicity]
                for factor, multiplicity in factors
            ],
        }
    return output


def main():
    source_path = WORK / "first-core-exterior.json"
    source_bytes = source_path.read_bytes()
    source = json.loads(source_bytes)
    records = [analyze(record) for record in source["records"]]
    counts = [
        [record["distance_coefficient"][name]["monomial_count"] for name in NAMES]
        for record in records
    ]
    output = {
        "meaning": "Exact three-terminal two-forest polynomials; no period equality claimed",
        "source": source_path.name,
        "source_sha256": sha256(source_bytes).hexdigest(),
        "sympy_version": sp.__version__,
        "normalization": "Phi=Phi_01+U*Phi_0z+V*Phi_1z",
        "variables": "s1,...,s12 in each record's ordered edge list",
        "monomial_convention": "Product of included forest edges, not their complements",
        "records": records,
        "distance_color_monomial_count": counts,
        "edge_permutation_equivalence_possible": sorted(counts[0]) == sorted(counts[1]),
    }
    output["equilateral_saddle_exact_certificate"] = exact_saddle(records)
    target = WORK / "first-exterior-polynomial.json"
    if target.exists():
        previous = json.loads(target.read_text())
        if "equilateral_saddle_experiment" in previous:
            output["equilateral_saddle_experiment"] = previous["equilateral_saddle_experiment"]
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "monomial_counts": counts,
        "all_schur_checks_exact": all(
            coefficient["schur_complement_identity_exact"]
            for record in records
            for coefficient in record["distance_coefficient"].values()
        ),
        "edge_permutation_equivalence_possible": output["edge_permutation_equivalence_possible"],
        "factor_degrees": [
            {
                name: record["distance_coefficient"][name]["irreducible_factor_degree_and_multiplicity"]
                for name in NAMES
            }
            for record in records
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
