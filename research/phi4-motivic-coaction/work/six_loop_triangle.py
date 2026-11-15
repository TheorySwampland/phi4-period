"""Exact kernel and differential algebra for the six-loop triangle route.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
"""

import json
from pathlib import Path

import sympy as s


def main():
    a, b, v, A, B = s.symbols("a b v A B")
    Q = (1 + b) * (A + b) - b * B
    substitution = (1 + b) * v / (1 - v)
    original = 1 / ((1 + a + b) * ((A + b) * a + b * B))
    check = {
        "triangle_mobius": s.factor(original.subs(a, substitution) * s.diff(substitution, v) - 1 / (b * B + v * Q)) == 0,
    }
    u0, N = s.symbols("u0 N")
    lam = b + v
    center = b * (1 - v) / lam
    mass = b * v * (1 + b)**2 / lam**2
    denominator = b * (N - 2 * u0 + 1) + v * (N + 2 * b * u0 + b**2)
    check["massive_triangle_completion"] = s.factor(denominator - lam * (N - 2 * center * u0 + center**2 + mass)) == 0
    z, w = s.symbols("z w")
    ell = s.log(z) + s.log(w)
    L = {n: s.polylog(n, z) - s.polylog(n, w) for n in range(1, 5)}
    phi0 = (z - w) / ((1 - z) * (1 - w))
    phi1 = 2 * L[2] - ell * L[1]
    phi2 = 6 * L[4] - 3 * ell * L[3] + ell**2 * L[2] / 2
    replacements = {s.polylog(0, z): z / (1 - z), s.polylog(0, w): w / (1 - w)}
    euler = lambda f: z * s.diff(f, z) + w * s.diff(f, w)
    check["phi1_euler"] = s.simplify((euler(phi1) + ell * phi0).subs(replacements)) == 0
    check["phi2_euler"] = s.simplify(euler(phi2) + ell * phi1 / 2) == 0
    check["phi2_mixed_derivative"] = s.simplify(z * w * s.diff(phi2, z, w) + phi1) == 0
    check["triangle_quadratic_factor"] = s.factor(Q.subs({A: z * w, B: (1 - z) * (1 - w)}) - (b + z) * (b + w)) == 0
    assert all(check.values()), check
    result = {
        "scope": "Kernel and formal differential algebra; not a proof of the signed six-loop graph identity",
        "sympy": s.__version__,
        "check": check,
        "positive_triangle_kernel": "integral b>0,0<v<1 of 1/[b B+v((1+b)(A+b)-bB)]",
        "massive_triangle": {"lambda": str(lam), "center": str(center), "mass_squared": str(mass)},
    }
    Path(__file__).with_name("six-loop-triangle.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
