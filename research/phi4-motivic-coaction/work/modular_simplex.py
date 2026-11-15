# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""First triangle block of the canonical G8 positive simplex.

Run with uv run research/phi4-motivic-coaction/work/modular_simplex.py.
Computes exact forest polynomials and rational first-block identities.
"""

from collections import Counter
from itertools import combinations
import json
import sympy as s

EDGES = [(3, 4), (1, 4), (1, 3), (1, 2), (2, 7), (2, 5),
         (5, 8), (7, 8), (8, 9), (5, 9), (4, 9), (4, 7),
         (3, 5), (3, 6), (6, 7), (6, 9)]
CORE = list(enumerate(EDGES[3:], 4))
VERTICES = tuple(range(1, 10))


def forest_partition(chosen):
    parent = {v: v for v in VERTICES}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for _, (v, w) in chosen:
        rv, rw = find(v), find(w)
        if rv == rw:
            return None
        parent[rv] = rw
    return {v: find(v) for v in VERTICES}


def encode(indices):
    # Two bits per exponent, enough for all products used below.
    return sum(1 << (2 * (i - 1)) for i in indices)


def multiply(left, right):
    result = Counter()
    for a, ca in left.items():
        for b, cb in right.items():
            result[a + b] += ca * cb
    return result


monomials = {name: [] for name in ("a", "p", "q", "r", "k")}
for size in (8, 7, 6):
    for chosen in combinations(CORE, size):
        partition = forest_partition(chosen)
        if partition is None:
            continue
        count = len(set(partition.values()))
        t1, t3, t4 = (partition[v] for v in (1, 3, 4))
        name = None
        if count == 1:
            name = "a"
        elif count == 2:
            if t1 != t3 == t4:
                name = "p"
            elif t3 != t1 == t4:
                name = "q"
            elif t4 != t1 == t3:
                name = "r"
        elif count == 3 and len({t1, t3, t4}) == 3:
            name = "k"
        if name is not None:
            chosen_indices = {i for i, _ in chosen}
            monomials[name].append([i for i, _ in CORE if i not in chosen_indices])

poly = {name: Counter(encode(term) for term in terms)
        for name, terms in monomials.items()}
leaf_coefficient = {
    name: Counter(encode(i for i in term if i != 4) for term in terms if 4 in term)
    for name, terms in monomials.items()
}
if any(leaf_coefficient[name] for name in ("a", "q", "r")):
    raise ValueError("Unexpected leaf dependence")
if leaf_coefficient["p"] != poly["a"] or leaf_coefficient["k"] != poly["q"] + poly["r"]:
    raise ValueError("Leaf coefficient identity failed")
ak = multiply(poly["a"], poly["k"])
forest_identity = (multiply(poly["p"], poly["q"])
                   + multiply(poly["p"], poly["r"])
                   + multiply(poly["q"], poly["r"]))
if ak != forest_identity:
    raise ValueError("Forest determinant identity failed")

psi_direct = Counter()
for chosen in combinations(list(enumerate(EDGES, 1)), 8):
    partition = forest_partition(chosen)
    if partition is not None and len(set(partition.values())) == 1:
        indices = {i for i, _ in chosen}
        psi_direct[encode(i for i in range(1, 17) if i not in indices)] += 1

psi_triangle = Counter()
for names, triangle_complement in [(("a",), (1, 2, 3)),
                                   (("p", "q"), (1, 2)),
                                   (("p", "r"), (1, 3)),
                                   (("q", "r"), (2, 3)),
                                   (("k",), (1,)), (("k",), (2,)), (("k",), (3,))]:
    for name in names:
        for monomial, coefficient in poly[name].items():
            psi_triangle[monomial + encode(triangle_complement)] += coefficient
if psi_direct != psi_triangle:
    raise ValueError("Triangle expansion differs from original Kirchhoff polynomial")

a, p, q, r, k, x, y, z, X, Y, Z = s.symbols("a p q r k x y z X Y Z")
det = p * q + p * r + q * r
psi = a * x * y * z + (p + q) * x * y + (p + r) * x * z + (q + r) * y * z + k * (x + y + z)
star = k * (X * Y + X * Z + Y * Z) + (q + r) * X + (p + r) * Y + (p + q) * Z + a
A, B, C, D = a * z + p + q, (p + r) * z + k, (q + r) * z + k, k * z
S = r * z + k
first_unit = (C * y + D) / psi
w = C * (A * y + B) / (A * (C * y + D))
residual = {
    "partial_Cremona": s.factor(X * Y * Z * psi.subs({x: 1 / X, y: 1 / Y, z: 1 / Z}) - star),
    "first_two_Dodgson": s.factor((B * C - A * D - S**2).subs(a, det / k)),
    "first_unit_jacobian": s.factor(-s.diff(first_unit, x) / ((A * y + B) * (C * y + D)) - 1 / psi**2),
    "Kummer_jacobian": s.factor((s.diff(w, y) / w + S**2 / ((A * y + B) * (C * y + D))).subs(a, det / k)),
    "shifted_star": s.factor((star - k * ((X + p / k) * (Y + q / k)
                                                      + (X + p / k) * (Z + r / k)
                                                      + (Y + q / k) * (Z + r / k))).subs(a, det / k)),
}
t4, v, p0, k0, eta4 = s.symbols("alpha4 v p0 k0 eta4")
m = q + r
D0 = m * p0 + q * r
t4_inverse = k0 * (1 - v) / (m * v)
p4 = a * t4 + p0
k4 = m * t4 + k0
residual.update({
    "fourth_edge_q_measure": s.factor(
        (-s.diff(t4_inverse, v) / (q * k4.subs(t4, t4_inverse)) - 1 / (q * m * v))),
    "fourth_edge_p_measure": s.factor(
        (-s.diff(t4_inverse, v) / (k4 * p4).subs(t4, t4_inverse)
         - 1 / (D0 - q * r * v)).subs(k0, D0 / a)),
    "fourth_edge_q_endpoint": s.factor(
        (1 + q**2 / (a * k4.subs(t4, t4_inverse)) - (1 + q**2 * v / D0)).subs(k0, D0 / a)),
    "fourth_edge_p_endpoint": s.factor(
        (1 + p4.subs(t4, t4_inverse)**2 / (a * k4.subs(t4, t4_inverse))
         - (D0 + q**2 * v) * (D0 + r**2 * v) / (m**2 * D0 * v)).subs(k0, D0 / a)),
    "q_fixed_square": s.factor(
        (q**2 / D0) / (q * m * (1 + q**2 * v * eta4 / D0))
        - q / (m * (D0 + q**2 * v * eta4))),
    "p_fixed_square": s.factor(
        ((D0 - q * r * v)**2 / (m**2 * D0 * v))
        / ((D0 - q * r * v) * (1 + (D0 - q * r * v)**2 * eta4 / (m**2 * D0 * v)))
        - (D0 - q * r * v) / (m**2 * D0 * v + (D0 - q * r * v)**2 * eta4)),
})
if any(value != 0 for value in residual.values()):
    raise ValueError({key: str(value) for key, value in residual.items() if value != 0})

values = {name: len(terms) for name, terms in monomials.items()}
av, pv, qv, rv, kv = (values[name] for name in ("a", "p", "q", "r", "k"))
result = {
    "scope": "Actual G8 simplex, first triangle block; no D11 chain identification",
    "source": "Brown--Schnetz arXiv:1006.4064v5, ordered edges of G8",
    "ordered_edge": EDGES,
    "gauge": "alpha16=1 (retained in symbolic homogeneous polynomials)",
    "forest_terminal": [1, 3, 4],
    "forest_polynomial_monomial": monomials,
    "polynomial_value_at_all_core_parameters_1": values,
    "original_spanning_tree_count": sum(psi_direct.values()),
    "original_triangle_polynomial_identity": psi_direct == psi_triangle,
    "forest_identity": ak == forest_identity,
    "first_two_coefficients_at_all_remaining_parameters_1": {
        "A": av + pv + qv, "B": pv + rv + kv,
        "C": qv + rv + kv, "D": kv, "S": rv + kv},
    "alpha4_term_count": {name: sum(4 in term for term in terms)
                          for name, terms in monomials.items()},
    "leaf_constant_at_all_other_core_parameters_1": {
        "p0": values["p"] - sum(leaf_coefficient["p"].values()),
        "k0": values["k"] - sum(leaf_coefficient["k"].values()),
    },
    "bare_denominator": {"D2": "(r*alpha3+k)^2", "D3": "r*k", "D4": "r*(q+r)"},
    "identity_residual": {key: str(value) for key, value in residual.items()},
}
print(json.dumps(result, indent=2))
