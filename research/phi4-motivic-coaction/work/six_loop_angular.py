"""Exact angular-log current for the explicit pi-squared cut sector.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
This checks a word-model current, not the canonical graph-to-word comparison.
"""

import json
from pathlib import Path

import sympy as s


def main():
    x, q = s.symbols("x q", positive=True)
    z2, z3, z4 = s.symbols("zeta2 zeta3 zeta4")
    u, t = s.log(x), s.log(q)
    b, ell = u + t, u - t
    K = 1 - x * q
    r = x * q / K**2
    R = -K / ((1 - x) * (1 - q))
    W = s.log(1 - x) - s.log(1 - q)
    A = 2 * (s.polylog(2, x) + s.polylog(2, q) - 2 * z2) + u * t + ell * W
    reduce_li1 = {s.polylog(1, x): -s.log(1 - x), s.polylog(1, q): -s.log(1 - q)}

    def dl(f):
        return ((x * s.diff(f, x) - q * s.diff(f, q)) / 2).subs(reduce_li1)

    current = r * (2 * b**3 * ell * A - b**5 * (2 * W - ell))
    target = r * (2 * b**3 * A + b**3 * (ell**2 - b**2) * R)
    density_xq = 4 * b**3 * A / K**2 + 8 * u * t * b**3 / (K * (1 - x) * (1 - q))
    checks = {
        "triangle_l_derivative": s.simplify(dl(A) - ell * R / 2) == 0,
        "angular_log_l_derivative": s.factor(dl(W) - (R + 1) / 2) == 0,
        "r_is_l_constant": s.factor(dl(r)) == 0,
        "current_derivative": s.factor(dl(current) - target) == 0,
        "half_rectangle_jacobian": s.factor(2 * target / (x * q) - density_xq) == 0,
        "endpoint_log_factor": s.expand(ell**2 - b**2 + 4 * u * t) == 0,
    }
    B = A - ell * W
    regular_rewrite = r * (2 * b**3 * ell * B + 2 * b**3 * (ell**2 - b**2) * W + b**5 * ell)
    checks["regular_endpoint_rewrite"] = s.expand(current - regular_rewrite) == 0
    endpoint = -4 * t**4 * (s.polylog(2, q) - z2) - t**6
    endpoint_computed = (2 * b**3 * ell * B + b**5 * ell).subs(x, 1).subs(s.polylog(2, 1), z2)
    # Replace the known canonical Li_2(1) value before simplification.
    endpoint_computed = endpoint_computed.subs(s.pi**2, 6 * z2)
    checks["finite_top_boundary"] = s.expand(endpoint_computed - endpoint) == 0
    Dendpoint = -(q * s.diff(endpoint, q)).subs(reduce_li1)
    expected = 16 * t**3 * (s.polylog(2, q) - z2) + 4 * t**4 * (-s.log(1 - q)) + 6 * t**5
    checks["boundary_IBP"] = s.expand(Dendpoint - expected) == 0
    C = 6 * s.polylog(4, q) - 3 * t * s.polylog(3, q) + t**2 * s.polylog(2, q) / 2 + 3 * t * z3 - z2 * t**2 / 2 - 6 * z4
    DC = (q * s.diff(C, q)).subs(reduce_li1)
    arc_expected = 12 * t * s.polylog(4, q) - 3 * t**2 * s.polylog(3, q) - t**3 * s.polylog(2, q) - t**4 * s.log(1 - q) / 2 + 9 * z3 * t**2 - 2 * z2 * t**3 - 12 * z4 * t
    checks["arc_IBP_numerator"] = s.expand(DC * t**2 + 2 * t * C - arc_expected) == 0
    result = {
        "scope": "Exact word-model angular-log current and endpoint algebra; presentation-dependent explicit pi-squared sector only",
        "check": checks,
        "orientation": "dell wedge db = 2 dx wedge dq/(x*q), q<x<1",
        "boundary_J": "integral_0^1 [-4 log(q)^4 (Li2(q)-zeta2)-log(q)^6]/(1-q)^2 dq",
        "arc_Epi": "-1/3 integral_0^1 C(q) log(q)^2/(1-q)^2 dq",
        "MZV_certificate": "six-loop-angular-mzv.json",
    }
    assert all(checks.values()), checks
    Path(__file__).with_name("six-loop-angular.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
