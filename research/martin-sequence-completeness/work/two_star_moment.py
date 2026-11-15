"""Exact coefficient witnesses for two adjacent cleared four-star moments.

Run with uv run --with sympy research/martin-sequence-completeness/work/two_star_moment.py.
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as s


WORK = Path(__file__).resolve().parent
labels = ("a", "b", "c", "d", "x", "y")
distance = {
    tuple(sorted(pair)): s.Symbol("q_" + "".join(sorted(pair)))
    for pair in combinations(labels, 2)
}


def q(u, v):
    return s.Integer(0) if u == v else distance[tuple(sorted((u, v)))]


def gram(base, vertices):
    return s.Matrix([
        [(q(u, base) + q(v, base) - q(u, v)) / 2 for v in vertices]
        for u in vertices
    ])


def cleared_moment(center, neighbors):
    reference = neighbors[-1]
    other = neighbors[:-1]
    g = gram(reference, other)
    determinant = s.expand(g.det())
    radial = s.Matrix([q(u, reference) for u in other])
    difference = s.Matrix([q(center, u) - q(center, reference) for u in other])
    value = determinant * q(center, reference)
    value += (difference.T * g.adjugate() * (radial - difference))[0] / 2
    return s.expand(value)


def main():
    triangle_gram = s.expand(gram("a", ("b", "c")).det())
    px = cleared_moment("x", ("y", "b", "c", "a"))
    py = cleared_moment("y", ("x", "b", "c", "a"))
    central = [q("x", "y")] + [
        q(center, boundary)
        for center in ("x", "y")
        for boundary in ("a", "b", "c")
    ]
    difference = s.Poly(s.expand(px - py), *central)
    target = q("x", "a")**2 * q("y", "b")
    private_coefficient = s.factor(difference.coeff_monomial(target))
    center_square_x = s.factor(s.Poly(px, q("x", "y")).coeff_monomial(q("x", "y")**2))
    center_square_y = s.factor(s.Poly(py, q("x", "y")).coeff_monomial(q("x", "y")**2))

    py_private = cleared_moment("y", ("x", "b", "d", "a"))
    coefficient_px = s.factor(s.Poly(px, q("x", "c")).coeff_monomial(q("x", "c")**2))
    gram_leading = -s.expand(gram("a", ("b", "d", "y")).det()) / 4
    midpoint = {
        q("a", "y"): q("a", "d") / 4,
        q("b", "y"): (q("a", "b") + q("b", "d")) / 2 - q("a", "d") / 4,
        q("c", "y"): (q("a", "c") + q("c", "d")) / 2 - q("a", "d") / 4,
        q("d", "y"): q("a", "d") / 4,
    }
    midpoint_coefficient = s.factor(coefficient_px.subs(midpoint))
    midpoint_expected = -gram("a", ("b", "d")).det() / 8
    coords = {
        "a": s.Matrix([0, 0, 0, 0]),
        "b": s.Matrix([1, 0, 0, 0]),
        "c": s.Matrix([0, 1, 0, 0]),
        "d": s.Matrix([0, 0, 1, 0]),
        "y": s.Matrix([0, 0, s.Rational(1, 2), 0]),
    }
    specialization = {}
    for u, v in combinations(coords, 2):
        vector = coords[u] - coords[v]
        specialization[q(u, v)] = (vector.T * vector)[0]

    result = {
        "purpose": "Exact coefficient obstruction, not a numerical period test",
        "shared_three": {
            "external_triangle_gram": str(s.factor(triangle_gram)),
            "central_square_coefficient_px": str(center_square_x),
            "central_square_coefficient_py": str(center_square_y),
            "both_equal_minus_half_triangle_gram": (
                s.simplify(center_square_x + triangle_gram / 2) == 0
                and s.simplify(center_square_y + triangle_gram / 2) == 0
            ),
            "difference_center_variable_degree": difference.total_degree(),
            "coefficient_monomial": str(target),
            "coefficient_in_px_minus_py": str(private_coefficient),
            "coefficient_equals_minus_qbc_over_8": s.simplify(private_coefficient + q("b", "c") / 8) == 0,
        },
        "shared_two": {
            "private_square_variable": str(q("x", "c")),
            "coefficient_in_px": str(coefficient_px),
            "py_independent_of_private_variable": not py_private.has(q("x", "c")),
            "six_point_gram_leading_coefficient": str(s.factor(gram_leading)),
            "generic_midpoint_private_square_coefficient": str(midpoint_coefficient),
            "generic_midpoint_equals_minus_triangle_abd_over_8": (
                s.simplify(midpoint_coefficient - midpoint_expected) == 0
            ),
            "specialization": {
                "a": [0, 0, 0, 0],
                "b": [1, 0, 0, 0],
                "c": [0, 1, 0, 0],
                "d": [0, 0, 1, 0],
                "y": ["0", "0", "1/2", "0"],
                "gram_leading_value": str(s.simplify(gram_leading.subs(specialization))),
                "px_private_square_value": str(s.simplify(coefficient_px.subs(specialization))),
            },
        },
    }
    target_file = WORK / "two-star-moment.json"
    target_file.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
