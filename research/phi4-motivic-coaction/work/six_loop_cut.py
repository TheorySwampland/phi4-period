"""Algebraic checks for the six-loop cut kernel and endpoint subtraction.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
No canonical period identification or contour-limit theorem is tested here.
"""

import json
from pathlib import Path

import sympy as s


def main():
    x, y = s.symbols("x y", positive=True)
    l = s.log(x) + s.log(y)
    phi1 = 2 * (s.polylog(2, x) - s.polylog(2, y)) - l * (s.polylog(1, x) - s.polylog(1, y))
    phi2 = 6 * (s.polylog(4, x) - s.polylog(4, y)) - 3 * l * (s.polylog(3, x) - s.polylog(3, y)) + l**2 / 2 * (s.polylog(2, x) - s.polylog(2, y))
    du = lambda expr: x * s.diff(expr, x)
    dv = lambda expr: y * s.diff(expr, y)
    checks = {
        "mixed_ladder_derivative": s.simplify(du(dv(phi2)) + phi1) == 0,
        "triangle_derivative": s.simplify(du(dv(phi1)) + (x - y) / ((1 - x) * (1 - y))) == 0,
        "radial_triangle_identity": s.simplify(du(phi1) + dv(phi1) - l * du(dv(phi1))) == 0,
        "radial_ladder_identity": s.simplify(du(phi2) + dv(phi2) + l * phi1 / 2) == 0,
    }
    A, C, u, v, p, ell, theta = s.symbols("A C u v p ell theta", real=True)
    b = u - v
    b2 = -u * v * b / 2
    plus1, minus1 = A + s.I * p * b, A - s.I * p * b
    plus2, minus2 = C + s.I * p * b2, C - s.I * p * b2
    checks["quartic_jump"] = s.expand(plus1**4 - minus1**4 - 8 * s.I * p * b * A * (A**2 - p**2 * b**2)) == 0
    mixed_jump = 2 * s.I * p * (b2 * (A**2 - p**2 * b**2) + 2 * A * C * b)
    checks["mixed_jump"] = s.expand(plus1**2 * plus2 - minus1**2 * minus2 - mixed_jump) == 0
    checks["ladder_monodromy"] = s.expand(-v**3 + s.Rational(3, 2) * (u + v) * v**2 - (u + v)**2 * v / 2 - b2) == 0
    average = s.integrate((ell + s.I * theta)**2, (theta, -p, p)) / (2 * p)
    checks["small_arc_log_square"] = s.simplify(average - (ell**2 - p**2 / 3)) == 0
    assert all(checks.values()), checks
    result = {
        "scope": "Formal differential, monodromy and local arc algebra; no global contour or canonical-lift proof",
        "check": checks,
        "endpoint_arc_constant": "C0/(y-1)^2 * (4*(Li2(1/y)-zeta(2))^2 - pi^2*log(y)^2/3)",
    }
    Path(__file__).with_name("six-loop-cut.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
