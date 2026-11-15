"""Exact new identities for the second-append infinity charts."""

import json
from pathlib import Path

import sympy as sp


def main():
    tau, u, v, s, r, sigma, Z, Xi = sp.symbols(
        "tau u v s r sigma Z Xi"
    )
    checks = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    A = (u - tau * v) * (1 / u - tau / v)
    N = (u - tau / v) * (1 / u - tau * v)
    C = (v - 1 / v) * (1 / u - u)
    check("inner_cross_ratio_difference", N - A - tau * C)
    check(
        "relative_scale_inversion",
        N / A - N.subs(tau, 1 / tau) / A.subs(tau, 1 / tau),
    )
    inner_end = {u: -1 / u, v: -1 / v}
    check("real_endpoint_involution_A", A.xreplace(inner_end) - A)
    check("real_endpoint_involution_N", N.xreplace(inner_end) - N)

    z = v / s
    zz = 1 / (s * v)
    BZ = (1 - s * Z / v) * (1 - s * Xi * v)
    CZ = (Z - Xi) * (1 / v - v)
    check(
        "outer_fixed_point_cross_ratio",
        (z - Xi) * (zz - Z) / ((z - Z) * (zz - Xi))
        - 1 - s * CZ / BZ,
    )

    jac_one = sp.det(sp.Matrix([s * tau, u, s, v]).jacobian([tau, u, s, v]))
    check("first_scale_chart", jac_one / (s * tau * s) * (tau * s) - 1)
    jac_two = sp.det(sp.Matrix([r, u, r * sigma, v]).jacobian([r, u, sigma, v]))
    check(
        "second_scale_chart",
        jac_two / (r * r * sigma) * (sigma * r * sigma) - sigma,
    )

    t = sp.symbols("t")
    eta = (1 + sp.I * t) / (1 - sp.I * t)
    check(
        "interior_moving_diagonal",
        (eta - tau) * (1 / eta - tau)
        - ((1 - tau) ** 2 + (1 + tau) ** 2 * t**2) / (1 + t**2),
    )

    p, q = sp.symbols("p q")
    us = (1 + sp.I * p) / (1 - sp.I * p)
    vs = (1 + sp.I * q) / (1 - sp.I * q)
    factor = (1 + p**2) * (1 + q**2)
    check(
        "real_diagonal_denominator",
        A.subs({u: us, v: vs}) * factor
        - (1 - tau) ** 2 * (1 + p * q) ** 2
        - (1 + tau) ** 2 * (p - q) ** 2,
    )
    check(
        "real_diagonal_numerator",
        N.subs({u: us, v: vs}) * factor
        - (1 - tau) ** 2 * (1 - p * q) ** 2
        - (1 + tau) ** 2 * (p + q) ** 2,
    )
    rho, D, P, Q = sp.symbols("rho D P Q")
    check(
        "exceptional_numerator_unit",
        D**2 + (P + Q) ** 2 - (D**2 + P**2 + Q**2 + 2 * P * Q),
    )
    summary = {
        "scope": "New rational chart identities for zigzag-double-infinity.md; not a categorical proof checker.",
        "checks": checks,
        "check_count": len(checks),
        "all_passed": all(item["passed"] for item in checks.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"all_passed": summary["all_passed"], "checks": len(checks)}))


if __name__ == "__main__":
    main()
