"""Exact new identities in the first-append Dirichlet comparison."""

import json
from pathlib import Path

import sympy as sp


def main():
    w, q, z, zz, beta, lam = sp.symbols("w q z zz beta lam")
    r, u, rho, c, tau = sp.symbols("r u rho c tau")
    h = sp.Rational(1, 2)
    a = h + lam * (w - h)
    b = h + lam * (q - h)
    da, db = w - h, q - h
    delta = w - q
    U, V = a * b, (1 - a) * (1 - b)
    D = (beta + a) * (beta + b)
    checks = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    check("coupled_log_beta_plus_one", da / (a - 1) - db / (b - 1)
          + h * delta / V)
    check("coupled_log_beta_plus_U",
          -da / (a * (a - 1)) + db / (b * (b - 1))
          - h * delta * (1 / V + 1 / U))
    check("coupled_log_beta", -da / a + db / b + h * delta / U)
    check("coupled_log_R", -da / (beta + a) + db / (beta + b)
          + (beta + h) * delta / D)
    check("base_divided_log", (1 + beta) * (beta + U) - beta * V - D)
    Nz = (w - z) * (q - zz)
    Nref = (w - zz) * (q - z)
    check("Dirichlet_difference", Nref - Nz - (z - zz) * (q - w))
    winf, qinf = u / r, 1 / (u * r)
    radial_jacobian = sp.det(sp.Matrix([winf, qinf]).jacobian([r, u]))
    check("infinity_outer_area", radial_jacobian - 2 / (u * r**3))
    scaled_Nz = (1 - r * z / u) * (1 - r * zz * u)
    check("infinity_norm", Nz.subs({w: winf, q: qinf}) * r**2 - scaled_Nz)
    check("infinity_Dirichlet_positive_order",
          ((z - zz) * (q - w)).subs({w: winf, q: qinf}) * r**2
          - r * (z - zz) * (1 / u - u))
    check("infinity_outer_denominator",
          ((w - c) * (q - c)).subs({w: winf, q: qinf}) * r**2
          - (1 - c * r / u) * (1 - c * r * u))
    wanchor, qanchor = c + rho * u, c + rho / u
    check("anchor_Dirichlet_positive_order",
          ((z - zz) * (q - w)).subs({w: wanchor, q: qanchor})
          - rho * (z - zz) * (1 / u - u))
    A, B, t, sigma = sp.symbols("A B t sigma")
    Vab = (1 - A) * (1 - B)
    old_x = beta / t
    old_denominator = old_x * Vab + sigma * (old_x + A) * (old_x + B)
    check("fixed_square_tail",
          (beta / t**2) / old_denominator
          - beta / (beta * Vab * t + sigma * (beta + A * t) * (beta + B * t)))
    result = {
        "scope": (
            "Coupled base-cylinder coefficients and exact Dirichlet normal "
            "factors. The relative homotopy and corner argument are in the note."
        ),
        "check_count": len(checks),
        "checks": checks,
        "all_passed": all(value["passed"] for value in checks.values()),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_passed": result["all_passed"], "checks": len(checks)}))


if __name__ == "__main__":
    main()
