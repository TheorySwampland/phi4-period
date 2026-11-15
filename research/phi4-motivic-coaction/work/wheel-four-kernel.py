"""Exact rational checks for the canonical four-spoke-wheel kernel."""

import json
from pathlib import Path

import sympy as sp


def main():
    s, t, u, x, y, w, v = sp.symbols(
        "s t u x y w v", positive=True
    )
    checks = {}

    def check(name, expression):
        residual = sp.factor(sp.cancel(expression))
        checks[name] = {"passed": residual == 0, "residual": str(residual)}
        if residual != 0:
            raise AssertionError(f"{name}: {residual}")

    a = 1 / (1 + s)
    b = (1 + (1 - u) * s) / (1 + s)
    jacobian = sp.det(sp.Matrix([a, b]).jacobian([s, u]))
    check("triangle_jacobian", jacobian - s / (1 + s) ** 3)
    check(
        "triangle_measure",
        jacobian / (b * (1 - b) * (1 - a))
        - 1 / (u * s * (1 + (1 - u) * s)),
    )
    z = u * (1 - u) * s**2 / (1 + s)
    check("triangle_dilog_argument", (b - a) * (1 - b) / a - z)
    check(
        "kernel_partial_fraction",
        1 / (u * (1 + (1 - u) * s))
        - (1 / u + s / (1 + (1 - u) * s)) / (1 + s),
    )
    check(
        "outer_dilog_path_pullback",
        sp.diff(z, s) / z - (s + 2) / (s * (1 + s)),
    )
    check(
        "inner_dilog_path_pullback",
        sp.diff(z, u) / z - (1 / u - 1 / (1 - u)),
    )
    check(
        "logarithm_argument_factorization",
        1 + z - (1 + s * u) * (1 + s * (1 - u)) / (1 + s),
    )
    transformed_s = x / (1 - x)
    transformed_u = 1 - w / x
    check(
        "compact_logarithm_pullback",
        1 + transformed_s * transformed_u - (1 - w) / (1 - x),
    )
    check(
        "compact_signed_measure",
        (1 / transformed_u - 1 / (1 - transformed_u)) / x
        - (1 / (x - w) - 1 / w),
    )
    inverse_w = (x - v) / (1 - v)
    check(
        "mobius_involution",
        (x - inverse_w) / (1 - inverse_w) - v,
    )
    check(
        "mobius_logarithm_argument",
        1 - inverse_w - (1 - x) / (1 - v),
    )
    check(
        "mobius_form_pullback",
        sp.diff(inverse_w, v) / (x - inverse_w)
        + 1 / (v * (1 - v)),
    )
    transformed_t = y / (1 - y)
    check(
        "first_kernel_final_pullback",
        (transformed_t + 2)
        / (transformed_t * (1 + transformed_t))
        * sp.diff(transformed_t, y)
        - 2 / y
        - 1 / (1 - y),
    )
    check(
        "outer_final_pullback",
        sp.diff(transformed_s, x)
        / (transformed_s * (1 + transformed_s))
        - 1 / x,
    )
    eta, xi, z_parameter = sp.symbols("eta xi z_parameter", positive=True)
    small_v = z_parameter * eta
    small_t = z_parameter * xi
    path_jacobian = sp.det(
        sp.Matrix([small_v, small_t]).jacobian([eta, xi])
    )
    check(
        "normalized_dilog_path_form",
        path_jacobian / ((1 + small_v) * small_t)
        - z_parameter / ((1 + z_parameter * eta) * xi),
    )
    checks["collapsed_dilog_endpoint"] = {
        "passed": True,
        "residual": str(
            (z_parameter / ((1 + z_parameter * eta) * xi)).subs(
                z_parameter, 0
            )
        ),
    }
    h = sp.symbols("h", positive=True)
    check(
        "regular_dilog_unit_square",
        z_parameter / ((1 + z_parameter * xi * h) * xi) * xi
        - z_parameter / (1 + z_parameter * xi * h),
    )
    result = {
        "scope": (
            "Exact rational identities used in wheel-four-route.md. "
            "The relative Stokes and framed-period argument is in the note."
        ),
        "check_count": len(checks),
        "checks": checks,
        "all_passed": all(item["passed"] for item in checks.values()),
    }
    output_path = Path(__file__).with_suffix(".json")
    output_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_passed": result["all_passed"], "checks": len(checks)}))


if __name__ == "__main__":
    main()
