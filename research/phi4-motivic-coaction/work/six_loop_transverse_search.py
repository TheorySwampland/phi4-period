"""Exact two-direction current in the six-loop cut-word coefficient system.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
The output is a finite-cutoff current identity, not a global period evaluation.
"""

import json
from pathlib import Path

import sympy as s


def main():
    A, C, H, Y, W, D, S0, b, ell, U, R, Z = variables = s.symbols("A C H Y W D2 S0 b ell U R Z")
    db = [-Y + ell * Z, H, 3 * A / 4 - ell**2 * R / 8, R / 2, Z,
          -W / 2, (1 - U) / 2, s.Integer(1), s.Integer(0),
          (U**2 - 1) / 2, -(U * R + R**2) / 2, -R * Z / 2]
    dl = [ell * R / 2, -ell * A / 4, ell * Y / 4 - ell**2 * Z / 4, Z, (R + 1) / 2,
          -Y / 2 - b / 4, s.Integer(0), s.Integer(0), s.Integer(1),
          s.Integer(0), -R * Z, -(U * R + R**2) / 4]
    Db = lambda f: s.expand(sum(s.diff(f, variable) * derivative for variable, derivative in zip(variables, db)))
    Dl = lambda f: s.expand(sum(s.diff(f, variable) * derivative for variable, derivative in zip(variables, dl)))
    r = (U**2 - 1) / 4
    T = Y + b / 2
    F = A * T - ell * R * D
    P = 32 * r * b * C * F
    Q = 64 * r * b * A * H * D
    a_b = -Y + ell * Z
    error = (
        32 * (1 + b * U) * C * F
        + 32 * b * C * a_b * T
        + 16 * b * A * C
        + 16 * b * ell * R * (U + R) * C * D
        + 16 * b * ell * R * C * W
        - 16 * b * ell * A * a_b * D
    )
    raw_bulk = -2 * A**3 + 16 * R * A * C - (ell**2 - b**2) * R * A**2
    target = r * b * raw_bulk
    residual = r * (-2 * b * A**3 - b * (ell**2 - b**2) * R * A**2 - error)
    tau = b * (U - 1) / 2 + S0
    parity = {ell: -ell, Z: -Z, W: -W, D: -D}
    checks = {
        "two_current_exact_residual": s.expand(Db(P) + Dl(Q) + residual - target) == 0,
        "mixed_ladder_H_cancels": s.diff(Db(P) + Dl(Q), H) == 0,
        "dilog_coefficient_integrable": s.expand(Db(dl[5]) - Dl(db[5])) == 0,
        "radial_kummer_prefactor_primitive": s.expand(Db(tau) - r * b) == 0,
        "radial_kummer_transverse_derivative": Dl(tau) == 0,
        "b_current_symmetric": s.expand(P.subs(parity, simultaneous=True) - P) == 0,
        "l_current_antisymmetric": s.expand(Q.subs(parity, simultaneous=True) + Q) == 0,
        "diagonal_l_current_zero": Q.subs({ell: 0, D: 0, W: 0, Z: 0}) == 0,
        "alternate_prefactor_residual": s.expand(Db(tau * raw_bulk) - tau * Db(raw_bulk) - target) == 0,
    }
    assert all(checks.values()), checks
    output = {
        "scope": "Exact enlarged-coefficient two-current identity at finite cutoff; full residual and boundary cancellation remain open",
        "sympy": s.__version__,
        "new_coefficient": {"D2": "Li2(x)-Li2(q)", "S0": "log(1-x*q)"},
        "check": checks,
        "P_over_r": str(s.factor(P / r)),
        "Q_over_r": str(s.factor(Q / r)),
        "error_E": str(error),
        "remaining_density_over_r": str(s.expand(residual / r)),
        "prefactor_primitive": str(tau),
    }
    Path(__file__).with_name("six-loop-transverse-search.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
