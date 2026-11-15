"""Exact local identities for the first-append finite boundary model."""

import json
from pathlib import Path

import sympy as sp


def main():
    rho, u, x, y, s, t, lam, w, q = sp.symbols(
        "rho u x y s t lam w q"
    )
    checks = {}

    def check(name, value):
        residual = sp.factor(sp.cancel(value))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    a, b, B = rho * u, rho / u, rho * x
    V = (1 - a) * (1 - b)
    D = (B + a) * (B + b)
    check(
        "anchor_zero_divided_log_form",
        (a - b) * rho / (B * V + s * D)
        - rho * (u - 1 / u)
        / (x * V + rho * s * (x + u) * (x + 1 / u)),
    )
    small_kernel = rho / (
        x * V + rho * s * (x + u) * (x + 1 / u)
    )
    check(
        "large_to_small_chart",
        small_kernel.subs(x, 1 / y) / y**2
        - rho / (
            y * V + rho * s * (1 + (u + 1 / u) * y + y**2)
        ),
    )
    a, b, B = 1 + rho * u, 1 + rho / u, t / (1 - t)
    D_t = (1 + rho * u * (1 - t)) * (1 + rho / u * (1 - t))
    check(
        "anchor_one_measure",
        sp.diff(B, t) / ((B + a) * (B + b)) - 1 / D_t,
    )
    check(
        "anchor_one_log_ratio",
        1 + (B + a) * (B + b) / (B * rho**2)
        - (D_t + rho**2 * t * (1 - t)) / (rho**2 * t * (1 - t)),
    )
    check(
        "anchor_one_regular_log_argument",
        D_t + rho**2 * t * (1 - t)
        - 1 - rho * (u + 1 / u) * (1 - t) - rho**2 * (1 - t),
    )
    a_lam = sp.Rational(1, 2) + lam * (w - sp.Rational(1, 2))
    b_lam = sp.Rational(1, 2) + lam * (q - sp.Rational(1, 2))
    check("cylinder_antisymmetric_factor", a_lam - b_lam - lam * (w - q))
    report = {
        "scope": "Rational identities; the boundary-chain argument is in zigzag-finite-corner.md.",
        "check_count": len(checks),
        "checks": checks,
        "all_passed": all(c["passed"] for c in checks.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"checks": len(checks), "all_passed": report["all_passed"]}))


if __name__ == "__main__":
    main()
