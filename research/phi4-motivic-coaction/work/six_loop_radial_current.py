"""Exact obstruction for a specified logarithmic radial current class.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
"""

import json
from pathlib import Path

import sympy as sp


def main():
    ell, f1, f2, f3, w = sp.symbols("ell f1 f2 f3 w")

    def divergence(h):
        return sp.expand(
            4 * h + 2 * sp.diff(h, ell)
            - f1 * sp.diff(h, f1) - f2 * sp.diff(h, f2) - f3 * sp.diff(h, f3)
            - ell * (w * sp.diff(h, f1) + f1 * sp.diff(h, f2) / 2 + f2 * sp.diff(h, f3) / 3)
        )

    forced = -sp.Rational(16, 3) * f1**3 * f2 / ell
    target = f1**4 + 16 * w * f1**2 * f2
    residual = sp.factor(divergence(forced) - target)
    expected = sp.Rational(5, 3) * f1**4 + sp.Rational(32, 3) * f1**3 * f2 / ell**2
    k = sp.Function("K")(ell, f2, f3)
    free_divergence = divergence(k)
    almost = -2 * f1**3 * f2 / ell
    check = {
        "forced_w_coefficient": sp.expand(divergence(forced)).coeff(w) == 16 * f1**2 * f2,
        "forced_residual": sp.expand(residual - expected) == 0,
        "free_term_max_f1_degree": sp.Poly(free_divergence, f1).degree() <= 1,
        "coefficient_six_remainder": sp.expand(divergence(almost) - f1**4 - 6*w*f1**2*f2 - 4*f1**3*f2/ell**2) == 0,
    }
    assert all(check.values()), check
    result = {
        "scope": "Formal radial-current ansatz only; no obstruction to the actual six-loop period identity",
        "current_class": "J=z H(ell,F1,F2,F3), H in Q(ell)[F1,F2,F3], no explicit F0 or position-dependent coefficient",
        "forced_term": str(forced),
        "forced_residual": str(sp.expand(residual)),
        "free_term": "K(ell,F2,F3)",
        "free_divergence_max_F1_degree": int(sp.Poly(free_divergence, f1).degree()),
        "check": check,
    }
    Path(__file__).with_name("six-loop-radial-current.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
