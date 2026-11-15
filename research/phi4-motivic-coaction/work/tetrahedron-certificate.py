"""Check the rational identities used in tetrahedron-integral.md.

Run with: uv run --with sympy python <path-to-this-file>
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as sp


a, b, c, x, y, z = sp.symbols("a b c x y z")
u, s, q, t, v = sp.symbols("u s q t v")
labels = [a, b, c, x, y, z]
edges = [(2, 3), (1, 3), (1, 2), (0, 3), (0, 1), (0, 2)]

psi = 0
tree_count = 0
for tree in combinations(range(6), 3):
    parent = list(range(4))

    def root(vertex):
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    for edge in tree:
        left, right = (root(vertex) for vertex in edges[edge])
        parent[left] = right
    if len({root(vertex) for vertex in range(4)}) == 1:
        tree_count += 1
        psi += sp.prod(labels[index] for index in range(6) if index not in tree)

Q = x * y + x * z + y * z
expected_psi = (
    a * b * c
    + a * b * (y + z)
    + a * c * (x + y)
    + b * c * (x + z)
    + (a + b + c) * Q
)
U = 1 + y + z
V = x + y + Q
W = x + z + Q
Z = Q
rho = x * (1 + y + z) + y * z
p = u * (1 - u)
substitution = {x: s * (q - s * p) / (1 + s), y: s * u, z: s * (1 - u)}
jacobian = sp.Matrix([substitution[x], substitution[y], substitution[z]]).jacobian(
    [q, s, u]
)
R = (1 + u * s) * (1 + (1 - u) * s) / (1 + s)
f_integrand = s / (1 + s) * (
    1 / (1 + u * s) + 1 / (1 + (1 - u) * s)
)
b_substitution = V * v / (U * (1 - v))

identities = {
    "kirchhoff_polynomial": psi - expected_psi,
    "linear_in_a": psi.subs(c, 1) - (a * (U * b + V) + W * b + Z),
    "dodgson_square": V * W - U * Z - rho**2,
    "b_interval_pullback": (
        sp.diff(b_substitution, v)
        / ((U * b_substitution + V) * (W * b_substitution + Z))
        - 1 / (U * Z + rho**2 * v)
    ),
    "coordinate_jacobian_orientation": jacobian.det() + s**2 / (1 + s),
    "coordinate_ratio": (
        (V * W / (U * Z)).subs(substitution)
        - (q + u) * (q + 1 - u) / (q + p)
    ),
    "coordinate_denominator": rho.subs(substitution) - s * q,
    "q_rescaling_ratio": (
        ((q + u) * (q + 1 - u) / (q + p)).subs(q, p * t)
        - (1 + u * t) * (1 + (1 - u) * t) / (1 + t)
    ),
    "logarithm_path_pullback": sp.diff(R, s) / (p * R) - f_integrand,
}

checks = {name: sp.factor(value) == 0 for name, value in identities.items()}
result = {
    "status": "passed" if all(checks.values()) else "failed",
    "spanning_tree_count": tree_count,
    "checks": checks,
    "scope": (
        "Exact rational identities and Jacobian only; does not independently "
        "verify the realization-category interpretation."
    ),
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
if not all(checks.values()):
    raise SystemExit(1)
