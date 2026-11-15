"""Exact cochain and moving-circle identities for Green contraction."""

import json
from pathlib import Path

import sympy as sp


def main():
    w, q, z, s, rho, u, scale = sp.symbols("w q z s rho u scale")
    g = sp.Function("g")(w, q)
    K = sp.Function("K")(w, q, z, s)
    A = 1 / (w - s) - 1 / (w - z)
    checks = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    # Eta_w=g*A, eta_q=K*g_q. Its wq exterior differential is
    # d_w eta_q - d_q eta_w, with d_w K=A.
    check(
        "coefficient_primitive",
        sp.diff(K * sp.diff(g, q), w).subs(sp.diff(K, w), A)
        - sp.diff(g * A, q)
        - K * sp.diff(g, w, q),
    )
    ratio = (w - s) / (w - z)
    check("total_dlog_w", sp.diff(ratio, w) / ratio - A)
    check("total_dlog_z", sp.diff(ratio, z) / ratio - 1 / (w - z))
    check("total_dlog_s", sp.diff(ratio, s) / ratio + 1 / (w - s))

    wc, qc = z + rho * u, s + rho / u
    check("central_dq", sp.diff(qc, u) + rho / u**2)
    central_log_ratio = (wc - s) / (wc - z)
    check(
        "central_logarithmic_circle",
        sp.diff(central_log_ratio, u) / central_log_ratio
        - (rho / (z - s + rho * u) - 1 / u),
    )
    check(
        "central_remainder_positive_order",
        sp.diff(central_log_ratio, u) / central_log_ratio
        + 1 / u - rho / (z - s + rho * u),
    )
    cross_ratio = (w - s) * (q - z) / ((w - z) * (q - s))
    check(
        "common_collision_homogeneity",
        cross_ratio.subs(
            {w: scale * w, q: scale * q, z: scale * z, s: scale * s},
            simultaneous=True,
        ) - cross_ratio,
    )
    inversion = {w: -1 / w, q: -1 / q, z: -1 / z, s: -1 / s}
    check(
        "Dirichlet_inversion",
        cross_ratio.subs(inversion, simultaneous=True) - cross_ratio,
    )
    check(
        "primitive_inversion_target_factor",
        ratio.subs(inversion, simultaneous=True) - (z / s) * ratio,
    )
    result = {
        "scope": (
            "Exact local cochain identities. The finite relative-chain "
            "contraction and cluster degree proof are in zigzag-moving-green.md."
        ),
        "check_count": len(checks),
        "checks": checks,
        "all_passed": all(item["passed"] for item in checks.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_passed": result["all_passed"], "checks": len(checks)}))


if __name__ == "__main__":
    main()
