"""Exact generic-rank certificate for linear missing-cross-spoke multipliers.

Run with uv run --with sympy research/martin-sequence-completeness/work/cross_star_linear.py.
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as s

from two_star_moment import cleared_moment, q


WORK = Path(__file__).resolve().parent


def main():
    external = {
        "a": s.Matrix([0, 0, 0]),
        "b": s.Matrix([1, 0, 0]),
        "c": s.Matrix([0, 1, 0]),
        "d": s.Matrix([0, 0, 1]),
    }
    fixed = {
        q(u, v): sum((external[u][j] - external[v][j])**2 for j in range(3))
        for u, v in combinations(external, 2)
    }
    px = s.expand(cleared_moment("x", ("y", "b", "c", "a")).subs(fixed))
    py = s.expand(cleared_moment("y", ("x", "b", "d", "a")).subs(fixed))
    xdist = [q("x", vertex) for vertex in ("a", "b", "c", "d")]
    ydist = [q("y", vertex) for vertex in ("a", "b", "c", "d")]
    joined = q("x", "y")
    xproj = [(xdist[0] + 1 - xdist[i]) / 2 for i in (1, 2, 3)]
    yproj = [(ydist[0] + 1 - ydist[i]) / 2 for i in (1, 2, 3)]
    normal_x = xdist[0] - sum(value**2 for value in xproj)
    normal_y = ydist[0] - sum(value**2 for value in yproj)
    t = xdist[0] + ydist[0] - 2 * sum(u * v for u, v in zip(xproj, yproj))
    relation = s.expand((joined - t)**2 - 4 * normal_x * normal_y)

    generators = [
        s.expand(q("x", "d") * yproj[1] * px),
        s.expand(q("y", "c") * xproj[2] * py),
    ]
    remainders = [s.expand(s.rem(value, relation, joined)) for value in generators]
    variables = [joined] + xdist + ydist
    polynomials = [s.Poly(value, *variables) for value in remainders]
    witnesses = [q("y", "c")**3, q("x", "d")**3]
    witness_matrix = s.Matrix([
        [poly.coeff_monomial(monomial) for poly in polynomials]
        for monomial in witnesses
    ])
    monomials = set().union(*(set(poly.monoms()) for poly in polynomials))
    bad_monomials = [monomial for monomial in monomials if max(monomial) > 1]
    bad_matrix = s.Matrix([
        [poly.coeff_monomial(monomial) for poly in polynomials]
        for monomial in bad_monomials
    ])
    result = {
        "purpose": "Exact nonzero minor proving generic obstruction after full six-point Gram reduction",
        "external_frame": {
            "a": [0, 0, 0, 0],
            "b": [1, 0, 0, 0],
            "c": [0, 1, 0, 0],
            "d": [0, 0, 1, 0],
        },
        "variable_order": [str(variable) for variable in variables],
        "barycentric_c_of_y": str(yproj[1]),
        "barycentric_d_of_x": str(xproj[2]),
        "gram_relation_degree_in_joined": int(s.degree(relation, joined)),
        "gram_relation_leading_coefficient": str(s.Poly(relation, joined).LC()),
        "remainder_degree_in_joined": [int(s.degree(value, joined)) for value in remainders],
        "remainder_total_degree": [int(poly.total_degree()) for poly in polynomials],
        "remainder_monomial_count": [len(poly.monoms()) for poly in polynomials],
        "bad_monomial_count": len(bad_monomials),
        "bad_coefficient_rank": int(bad_matrix.rank()),
        "witness_monomial": [str(monomial) for monomial in witnesses],
        "witness_matrix": [
            [str(value) for value in row]
            for row in witness_matrix.tolist()
        ],
        "witness_determinant": str(witness_matrix.det()),
        "candidate_kernel": [
            [str(value) for value in vector]
            for vector in bad_matrix.nullspace()
        ],
    }
    output = WORK / "cross-star-linear.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
