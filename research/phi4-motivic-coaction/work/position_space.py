"""Exact algebra for the canonical position-space comparison.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
The geometric boundary and realization argument is in position-space-route.md.
"""

import json
from pathlib import Path

import sympy as sp


def norm(vector):
    return sum(value**2 for value in vector)


def left_matrix(vector):
    a, b, c, d = vector
    return sp.Matrix([[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]])


def main():
    u = sp.Matrix(sp.symbols("u0:4"))
    v = sp.Matrix(sp.symbols("v0:4"))
    conjugation = sp.diag(1, -1, -1, -1)
    inversion = conjugation * u / norm(u)
    checks = {
        "quaternion_left_determinant": sp.factor(left_matrix(u).det() - norm(u)**2) == 0,
        "quaternion_norm_multiplication": sp.expand(norm(left_matrix(u) * v) - norm(u) * norm(v)) == 0,
        "quaternion_inverse": sp.simplify(left_matrix(u) * inversion - sp.Matrix([1, 0, 0, 0])) == sp.zeros(4, 1),
        "inversion_jacobian": sp.factor(inversion.jacobian(u).det() - norm(u)**-4) == 0,
        "inversion_distance": sp.factor(norm(inversion - conjugation * v / norm(v)) * norm(u) * norm(v) - norm(u - v)) == 0,
    }
    a1, a2, q1, q2, q3 = sp.symbols("a1 a2 q1 q2 q3")
    a3 = 1 - a1 - a2
    S = a1 * q1 + a2 * q2 + a3 * q3
    beta = sp.Matrix([a1 * q1 / S, a2 * q2 / S])
    checks["simplex_jacobian_N3"] = sp.factor(beta.jacobian([a1, a2]).det() - q1 * q2 * q3 / S**3) == 0
    B = sum([beta[0] / q1, beta[1] / q2, (1 - beta[0] - beta[1]) / q3])
    checks["simplex_inverse_N3"] = sp.factor(beta[0] / q1 / B - a1) == 0 and sp.factor(beta[1] / q2 / B - a2) == 0
    a, b, c, r1, r2 = sp.symbols("a b c r1 r2")
    M = sp.Matrix([[a, b], [b, c]])
    lower = sp.Matrix([[1, 0], [b / a, 1]])
    diagonal = sp.diag(a, c - b**2 / a)
    congruence = sp.diag(r1, r2) * lower.T
    checks["LDL_identity_h2"] = sp.simplify(lower * diagonal * lower.T - M) == sp.zeros(2)
    checks["four_copy_congruence_determinant_h2"] = sp.factor((congruence.det()**4).subs({r1**2: a, r2**2: c - b**2 / a}) - M.det()**2) == 0
    # Use an explicit expression to avoid attributing a geometric claim to these checks.
    result = {
        "scope": "Finite symbolic identities only; no independent boundary or realization verification",
        "sympy": sp.__version__,
        "check": checks,
        "normalization": "T=-L^2/4; J_projective=T^h I_parametric=T P_position",
    }
    assert all(checks.values()), checks
    Path(__file__).with_name("position-space.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
