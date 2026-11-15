# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact D11-to-K3 differential and positive-fibre calculation.

Run with uv run research/phi4-motivic-coaction/work/modular_framing.py.
No original-simplex Betti transport or canonical orbit assertion is tested.
"""

import json
import sympy as s

x, y, u, z, a, b, c = s.symbols("x y u z a b c")
gamma = (z + 1) * u + z

# Brown--Schnetz 1006.4064v5, equation labelled detequations.
determinant = (-y * z) * (y * (gamma + x + u * x)) - (
    x * (gamma + y) * (gamma + x * y + x + u * x + z * y + u * y)
)
F = -determinant  # Choose the positive polynomial on the positive orthant.
r0 = (1 + x) * (x * (1 + y) + z * y * (x + y + x * y))
r1 = x * (1 + (z + 1) * y) * (x + y + x * y)
R = r1 * u + r0
P = s.expand((z + 1) * r0 - z * r1)

J = s.expand(b * (a + c) * (a * c + b) - a * (b + c) * (c + 1))
substitution = {x: b - 1, y: (a - 1) / (c + 1), z: c}
jacobian = s.det(s.Matrix([
    [s.diff(expr, var) for var in (a, b, c)]
    for expr in (b - 1, (a - 1) / (c + 1), c)
]))
t = r0 * gamma / (z * R)
L = (z + 1) * r0 / (z * r1)
D = a * c * (b - 1) * (b * (a + c) - c - 1)

A = a + c
B = a * (a * c + c**2 - c - 1)
C = -a * c * (c + 1)
discriminant = s.expand(B**2 - 4 * A * C)

residual = {
    "rescaled_denominator": s.factor(
        F.subs({x: gamma * x, y: gamma * y}, simultaneous=True) - gamma**3 * R),
    "residue_resultant": s.factor(s.resultant(gamma, R, u) - P),
    "Kummer_derivative": s.factor(s.diff(t, u) / t - P / (gamma * R)),
    "quartic_substitution": s.factor((c + 1) * P.subs(substitution) - J),
    "top_form_Jacobian": s.factor(jacobian / P.subs(substitution) + 1 / J),
    "logarithm_argument": s.factor(L.subs(substitution) - (1 + J / D)),
    "quadratic_model": s.factor(J - (A * b**2 + B * b + C)),
    "discriminant": s.factor(s.discriminant(J, b) - discriminant),
    "root_endpoint": s.factor(J.subs(b, 1) - c * (a - 1)**2),
}
if any(value != 0 for value in residual.values()):
    raise ValueError({key: str(value) for key, value in residual.items() if value != 0})

result = {
    "scope": "Exact reduced-form and positive-u fibre identities, not original graph Betti transport",
    "ordered_G8_edge": [[3, 4], [1, 4], [1, 3], [1, 2], [2, 7], [2, 5],
                        [5, 8], [7, 8], [8, 9], [5, 9], [4, 9], [4, 7],
                        [3, 5], [3, 6], [6, 7], [6, 9]],
    "gamma": str(gamma), "r0": str(r0), "r1": str(r1), "P": str(P),
    "J": str(J), "D": str(D), "discriminant": str(discriminant),
    "Kummer_endpoint_at_u0": str(s.factor(t.subs(u, 0))),
    "Kummer_endpoint_at_infinity": str(s.factor(s.limit(t, u, s.oo))),
    "J_at_b0": str(s.factor(J.subs(b, 0))),
    "J_at_b1": str(s.factor(J.subs(b, 1))),
    "gamma_pole": str(-z / (z + 1)),
    "source_formula_note": "Brown--Doryn printed P lacks x*y**2*z**2; use the complete Brown--Schnetz polynomial and y -> y/(z+1).",
    "identity_residual": {key: str(value) for key, value in residual.items()},
}
print(json.dumps(result, indent=2))
