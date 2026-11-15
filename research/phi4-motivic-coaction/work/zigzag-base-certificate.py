"""Exact algebra for the canonical graphical triangle base."""

import json
from pathlib import Path

import sympy as sp


def main():
    alpha, beta, z, q, eps = sp.symbols("alpha beta z q eps")
    U = z * q
    V = (1 - z) * (1 - q)
    result = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        if residual != 0:
            residual = sp.simplify(residual)
        result[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    delta = (beta + U) * (1 + beta) - beta * V
    check("resultant", delta - (beta + z) * (beta + q))
    y = ((beta + U) * alpha + beta * V) / (
        (beta + U) * (alpha + 1 + beta)
    )
    check(
        "mobius_log_path",
        sp.diff(y, alpha) / y
        - delta / ((alpha + 1 + beta) * ((beta + U) * alpha + beta * V)),
    )
    k = 1 / (beta + q) - 1 / (beta + z)
    check("antisymmetric_kernel", k - (z - q) / delta)
    log_R = sp.log(1 + beta) + sp.log(beta + U) - sp.log(beta) - sp.log(V)
    P = (
        sp.log(1 + beta) / (z - 1)
        - sp.log(beta + U) / (z * (z - 1))
        - sp.log(beta) / z
        - log_R / (beta + z)
    )
    check("stokes_primitive", sp.diff(k * log_R, z) - sp.diff(P, beta))
    rational_part = (
        (1 / (beta + 1) + 1 / (beta + U) - 1 / beta) / (beta + z)
        + k * (q / (beta + U) + 1 / (1 - z))
    )
    check(
        "rational_partial_fraction",
        rational_part
        - 1 / ((beta + 1) * (z - 1))
        + 1 / (z * (beta + U) * (z - 1))
        + 1 / (beta * z),
    )
    check(
        "zero_endpoint_log_coefficient",
        -1 / z + 1 / (beta + z) + beta / (z * (beta + z)),
    )
    check(
        "infinity_log_coefficient",
        1 / (z - 1) - 1 / (z * (z - 1)) - 1 / z,
    )
    log_z, log_q, log_1z, log_1q = sp.symbols("log_z log_q log_1z log_1q")
    target_dz = (
        -2 * log_1z / z
        + (log_1z - log_1q) / z
        - (log_z + log_q) / (1 - z)
    )
    check(
        "target_dilog_differential",
        target_dz - (log_z + log_q) / (z - 1) + (log_1z + log_1q) / z,
    )
    rho, B, Z, Q = sp.symbols("rho B Z Q")
    ratio = (1 + beta) * (beta + U) / (beta * V)
    corner_ratio = ratio.subs({beta: rho * B, z: rho * Z, q: rho * Q})
    check(
        "joint_corner_positive_order",
        corner_ratio - 1
        - rho * (B + Z) * (B + Q) / (B * (1 - rho * Z) * (1 - rho * Q)),
    )
    summary = {
        "scope": "Algebraic identities for zigzag-base-route.md, not a categorical proof checker.",
        "checks": result,
        "check_count": len(result),
        "all_passed": all(item["passed"] for item in result.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({"all_passed": summary["all_passed"], "checks": len(result)}))


if __name__ == "__main__":
    main()
