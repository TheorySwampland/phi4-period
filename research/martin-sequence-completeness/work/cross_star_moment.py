"""Exact midpoint certificate for the first missing-cross-spoke ansatz.

Run with uv run --with sympy research/martin-sequence-completeness/work/cross_star_moment.py.
"""

import json
from pathlib import Path

import sympy as s

from two_star_moment import cleared_moment, gram, q


WORK = Path(__file__).resolve().parent


def midpoint_substitution(center, first, second, other):
    result = {
        q(center, first): q(first, second) / 4,
        q(center, second): q(first, second) / 4,
    }
    for boundary in ("a", "b", "c", "d"):
        if boundary not in (first, second):
            result[q(center, boundary)] = (
                (q(first, boundary) + q(second, boundary)) / 2
                - q(first, second) / 4
            )
    result[q(center, other)] = (
        (q(first, other) + q(second, other)) / 2
        - q(first, second) / 4
    )
    return result


def main():
    alpha, beta = s.symbols("alpha beta")
    px = cleared_moment("x", ("y", "b", "c", "a"))
    py = cleared_moment("y", ("x", "b", "d", "a"))
    numerator = s.expand(alpha * q("x", "d") * px + beta * q("y", "c") * py)

    y_midpoint = midpoint_substitution("y", "a", "d", "x")
    x_midpoint = midpoint_substitution("x", "a", "c", "y")
    restricted_y = s.expand(numerator.subs(y_midpoint, simultaneous=True))
    restricted_x = s.expand(numerator.subs(x_midpoint, simultaneous=True))

    x_variables = [q("x", boundary) for boundary in ("a", "b", "c", "d")]
    y_variables = [q("y", boundary) for boundary in ("a", "b", "c", "d")]
    x_monomial = q("x", "c")**2 * q("x", "d")
    y_monomial = q("y", "d")**2 * q("y", "c")
    coefficient_x = s.factor(s.Poly(restricted_y, *x_variables).coeff_monomial(x_monomial))
    coefficient_y = s.factor(s.Poly(restricted_x, *y_variables).coeff_monomial(y_monomial))
    delta_abd = s.factor(gram("a", ("b", "d")).det())
    delta_abc = s.factor(gram("a", ("b", "c")).det())
    coefficient_matrix = s.Matrix([
        [s.diff(coefficient_x, alpha), s.diff(coefficient_x, beta)],
        [s.diff(coefficient_y, alpha), s.diff(coefficient_y, beta)],
    ])

    result = {
        "purpose": "Exact algebraic obstruction for the specified cross-dependent ansatz",
        "ansatz": "alpha*q_xd*P_x + beta*q_yc*P_y",
        "coefficient_domain": "external-only; a,b,c,d affinely independent",
        "y_midpoint": {
            "position": "(a+d)/2",
            "restricted_shared_distance": str(y_midpoint[q("x", "y")]),
            "selected_monomial": str(x_monomial),
            "coefficient": str(coefficient_x),
            "equals_minus_alpha_delta_abd_over_8": s.simplify(coefficient_x + alpha * delta_abd / 8) == 0,
        },
        "x_midpoint": {
            "position": "(a+c)/2",
            "restricted_shared_distance": str(x_midpoint[q("x", "y")]),
            "selected_monomial": str(y_monomial),
            "coefficient": str(coefficient_y),
            "equals_minus_beta_delta_abc_over_8": s.simplify(coefficient_y + beta * delta_abc / 8) == 0,
        },
        "separating_functional_matrix": [
            [str(s.factor(entry)) for entry in row]
            for row in coefficient_matrix.tolist()
        ],
        "determinant": str(s.factor(coefficient_matrix.det())),
        "determinant_equals_delta_product_over_64": (
            s.simplify(coefficient_matrix.det() - delta_abc * delta_abd / 64) == 0
        ),
    }
    output = WORK / "cross-star-moment.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
