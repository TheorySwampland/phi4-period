"""Exact rational identities for the first-append infinity corner."""

import json
from pathlib import Path

import sympy as sp


def main():
    a, b, B, r, u, c, eps, x, y, eta, v = sp.symbols(
        "a b B r u c eps x y eta v"
    )
    L1, LU, LB, LV = sp.symbols("L1 LU LB LV")
    h = sp.Rational(1, 2)
    checks = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    U = a * b
    V = (1 - a) * (1 - b)
    D = (B + a) * (B + b)
    LR = L1 + LU - LB - LV
    Pa = L1 / (a - 1) - LU / (a * (a - 1)) - LB / a - LR / (B + a)
    Pb = L1 / (b - 1) - LU / (b * (b - 1)) - LB / b - LR / (B + b)
    C = (LU - LB) / U + (LU - L1) / V - (2 * B + 1) * LR / D
    check(
        "combined_cylinder_coefficient",
        (a - h) * Pa - (b - h) * Pb - (a - b) * C / 2,
    )

    w = u / r
    q = 1 / (r * u)
    jacobian = sp.det(sp.Matrix([w, q]).jacobian([r, u]))
    check(
        "outer_radial_measure",
        jacobian / ((w - c) * (q - c))
        - 2 / (r * u * (1 - c * r * (u + 1 / u) + c**2 * r**2)),
    )

    aa = u / eps + h
    bb = 1 / (u * eps) + h
    BB = x / eps
    Ve = (u - h * eps) * (1 / u - h * eps)
    De = (x + u + h * eps) * (x + 1 / u + h * eps)
    scaled = (aa - bb) / (BB * (1 - aa) * (1 - bb) + eta * (BB + aa) * (BB + bb)) / eps
    check(
        "rescaled_divided_log_tail",
        scaled - eps * (u - 1 / u) / (x * Ve + eps * eta * De),
    )

    kernel = eps / (x * Ve + eps * eta * De)
    check(
        "inner_flag",
        kernel.subs(x, eps * y) * eps
        - eps / (y * Ve + eta * De.subs(x, eps * y)),
    )
    check(
        "outer_flag",
        kernel.subs(eps, x * v)
        - v / (Ve.subs(eps, x * v) + v * eta * De.subs(eps, x * v)),
    )
    Dhat = (
        1 + (u + 1 / u + 2 * h * eps) * y
        + (u + h * eps) * (1 / u + h * eps) * y**2
    )
    check(
        "large_flag",
        kernel.subs(x, 1 / y) / y**2
        - eps / (y * Ve + eps * eta * Dhat),
    )

    summary = {
        "scope": "Exact rational identities for zigzag-infinity-corner.md; not a categorical proof checker.",
        "checks": checks,
        "check_count": len(checks),
        "all_passed": all(item["passed"] for item in checks.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"all_passed": summary["all_passed"], "checks": len(checks)}))


if __name__ == "__main__":
    main()
