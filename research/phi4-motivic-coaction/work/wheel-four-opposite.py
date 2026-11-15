"""Exact rational checks for the opposite-rim reduction of the four-spoke wheel.

Run with:
    uv run --with sympy python research/phi4-motivic-coaction/work/wheel-four-opposite.py
"""

from pathlib import Path
import json

import sympy as sp


def main():
    a, b, c, d, x, y, z, w = sp.symbols("a b c d x y z w", positive=True)
    matrix = sp.Matrix(
        [
            [a + x + y, -y, 0, -x],
            [-y, b + y + z, -z, 0],
            [0, -z, c + z + w, -w],
            [-x, 0, -w, d + w + x],
        ]
    )
    S, T = b + y + z, d + x + w
    R = y * z / S + x * w / T
    A = b * y / S + d * x / T
    B = b * z / S + d * w / T
    schur = S * T * ((a + R + A) * (c + R + B) - R**2)

    ell, m, eta, xi, u, v = sp.symbols(
        "ell m eta xi u v", positive=True
    )
    substitutions = {
        b: ell * (1 + eta) / eta,
        y: ell * (1 + eta) * u,
        z: ell * (1 + eta) * (1 - u),
        d: m * (1 + xi) / xi,
        x: m * (1 + xi) * v,
        w: m * (1 + xi) * (1 - v),
    }
    left_jacobian = sp.Matrix(
        [substitutions[b], substitutions[y], substitutions[z]]
    ).jacobian([ell, eta, u]).det()
    right_jacobian = sp.Matrix(
        [substitutions[d], substitutions[x], substitutions[w]]
    ).jacobian([m, xi, v]).det()

    r, rho, k = sp.symbols("r rho k", positive=True)
    alpha, beta = r * u * (1 - u), (1 - r) * v * (1 - v)
    eta_split = rho * k / alpha
    xi_split = rho * (1 - k) / beta
    split_jacobian = sp.Matrix([eta_split, xi_split]).jacobian([rho, k]).det()

    q, X, Y, t, s = sp.symbols("q X Y t s", positive=True)
    row = q * X + (1 - q) * Y
    u_column = q * X / row
    v_column = q * (1 - X) / (1 - row)
    column_jacobian = sp.Matrix([row, u_column, v_column]).jacobian([q, X, Y]).det()
    base = X * (1 - X) * Y * (1 - Y)
    e0 = q * X * (1 - X) + (1 - q) * Y * (1 - Y)
    e = e0 + t * row * (1 - row)
    kernel = base + s * e0 + s * t * row * (1 - row)
    disc = sp.factor(sp.discriminant(kernel, q))

    x0, z0, r0, k0 = sp.symbols("x0 z0 r0 k0", positive=True)
    old_x = (1 - x0) / x0
    old_y = z0 * (1 - x0) / (1 - z0)
    old_t = old_x * old_y + old_x + old_y
    jp_jacobian = sp.Matrix([old_x, old_y]).jacobian([x0, z0]).det()
    w_path = (1 - r0) / (1 - x0 * r0)
    mobius = k0 / (1 - x0 * r0 - (1 - r0) * k0)
    rr, ss, uu, lam = sp.symbols("rr ss uu lam", positive=True)
    qq, zz = rr * ss, 1 - (1 - rr) * uu
    cube_jacobian = sp.Matrix([qq, rr, zz]).jacobian([rr, ss, uu]).det()
    old_cube_form = (rr - qq) / (
        rr * (1 - rr) * (1 - qq) * (qq + lam * (rr - qq) * (1 - zz))
    )
    new_cube_form = (1 - ss) / (
        (1 - rr * ss) * (ss + lam * uu * (1 - ss) * (1 - rr))
    )

    checks = {
        "schur_determinant": sp.factor(matrix.det() - schur) == 0,
        "left_measure": sp.factor(
            -left_jacobian / S.subs(substitutions) ** 2 - 1 / (1 + eta)
        ) == 0,
        "right_measure": sp.factor(
            -right_jacobian / T.subs(substitutions) ** 2 - 1 / (1 + xi)
        ) == 0,
        "R_transform": sp.factor(
            R.subs(substitutions)
            - ell * eta * u * (1 - u)
            - m * xi * v * (1 - v)
        ) == 0,
        "A_transform": sp.factor(A.subs(substitutions) - ell * u - m * v) == 0,
        "B_transform": sp.factor(
            B.subs(substitutions) - ell * (1 - u) - m * (1 - v)
        ) == 0,
        "rho_split_measure": sp.factor(
            -split_jacobian / ((1 + eta_split) * (1 + xi_split) * rho**2)
            - 1 / (rho * (alpha + rho * k) * (beta + rho * (1 - k)))
        ) == 0,
        "column_jacobian": sp.factor(
            -column_jacobian - q * (1 - q) / (row * (1 - row))
        ) == 0,
        "column_E": sp.factor(
            (1 - row) * X * Y
            + row * (1 - X) * (1 - Y)
            - e0
        ) == 0,
        "column_log_factor": sp.factor(
            (X * Y + row * t)
            * ((1 - X) * (1 - Y) + (1 - row) * t)
            - base
            - t * e
        ) == 0,
        "endpoint_discriminant_square": sp.factor(
            disc.subs(s, t)
            - t**2 * (X - Y)**2 * (t + 2 * X * Y - X - Y + 1) ** 2
        ) == 0,
        "Jp_rectangle_measure": sp.factor(
            -jp_jacobian / (old_x * old_t) - 1 / ((1 - x0) * (1 - z0))
        ) == 0,
        "Jp_log_argument": sp.factor(
            1 + old_x**2 / old_t - (1 - z0 + x0 * z0) / x0
        ) == 0,
        "F_rectangle_path": sp.factor(
            -sp.diff(w_path, r0) / (w_path * (1 - k0 * w_path))
            - (1 - x0) / ((1 - r0) * (1 - x0 * r0 - (1 - r0) * k0))
        ) == 0,
        "F_mobius_log_form": sp.factor(
            sp.diff(mobius, k0) / mobius
            - (1 - x0 * r0) / (k0 * (1 - x0 * r0 - (1 - r0) * k0))
        ) == 0,
        "F_mobius_endpoint_ratio": sp.factor(
            mobius.subs(k0, 1) / mobius.subs(k0, x0) - 1 / (x0 * r0)
        ) == 0,
        "Jp_cube_jacobian": sp.factor(cube_jacobian - rr * (1 - rr)) == 0,
        "Jp_cube_form": sp.factor(cube_jacobian * old_cube_form - new_cube_form) == 0,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    result = {
        "status": "all exact rational checks passed",
        "check": checks,
        "kirchhoff_polynomial": str(sp.expand(matrix.det())),
        "column_kernel": str(sp.expand(kernel)),
        "column_discriminant": str(disc),
        "scope": "Rational reduction only; no evaluation to 20 zeta(5) asserted.",
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(path), "check_count": len(checks), "passed": True}))


if __name__ == "__main__":
    main()
