"""Compute the exact parametric star-triangle transformation in four dimensions.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
"""

import json
from pathlib import Path

import sympy as sp


def main() -> None:
    b = sp.symbols("b1 b2 b3", positive=True)
    x = sp.symbols("x1 x2 x3", positive=True)
    A, p, q, r, C = sp.symbols("A p q r C")
    T = sum(b)
    S = x[0] * x[1] + x[0] * x[2] + x[1] * x[2]
    substitution = [b[1] * b[2] / T, b[0] * b[2] / T, b[0] * b[1] / T]
    reverse = [S / value for value in x]
    psi_star = A * S + (q + r) * x[0] + (p + r) * x[1] + (p + q) * x[2] + C
    psi_triangle = (
        A * sp.prod(b)
        + (q + r) * b[1] * b[2]
        + (p + r) * b[0] * b[2]
        + (p + q) * b[0] * b[1]
        + C * T
    )
    jacobian = sp.factor(sp.Matrix(substitution).jacobian(b).det())
    pullback = dict(zip(x, substitution))
    inverse_residual = [sp.factor(value.subs(pullback, simultaneous=True) - target) for value, target in zip(reverse, b)]
    polynomial_residual = sp.factor(T * psi_star.subs(pullback, simultaneous=True) - psi_triangle)
    measure_residual = sp.factor(jacobian * T**2 - sp.prod(b) / T)
    result = {
        "scope": "Exact rational transformation; no coaction closure assertion",
        "sympy": sp.__version__,
        "star_parameter": list(map(str, substitution)),
        "inverse_parameter": list(map(str, reverse)),
        "jacobian": str(jacobian),
        "triangle_polynomial": str(psi_triangle),
        "four_dimensional_numerator": str(sp.prod(b) / T),
        "inverse_residual": list(map(str, inverse_residual)),
        "polynomial_residual": str(polynomial_residual),
        "measure_residual": str(measure_residual),
        "triangle_polynomial_on_T_zero": str(sp.factor(psi_triangle.subs(b[2], -b[0] - b[1]))),
    }
    assert inverse_residual == [0, 0, 0]
    assert polynomial_residual == measure_residual == 0
    destination = Path(__file__).with_name("star-triangle.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
