"""Exact residue and torus-restriction matrices for the five-edge theta hypersurface.

Run: uv run --no-project --with sympy==1.14.0 python <script>
This computes the torus hypersurface and bare relative pair, not Brown's graph motive.
"""

from itertools import combinations, product
import json
from math import comb
from pathlib import Path

import sympy as sp


def wedge(left, right, factor_restriction=False):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            joined = a + b
            if len(set(joined)) != len(joined):
                continue
            if factor_restriction and len({i // 2 for i in joined}) != len(joined):
                continue
            sign = (-1) ** sum(i > j for i in a for j in b)
            key = tuple(sorted(joined))
            result[key] = result.get(key, 0) + sign * ca * cb
    return {key: value for key, value in result.items() if value}


def expand(form, linear, factor_restriction=False):
    result = {(): 1}
    for index in form:
        result = wedge(result, linear[index], factor_restriction)
    return result


def open_basis(degree):
    return [
        tuple(2 * factor + bit for factor, bit in zip(factors, bits))
        for factors in combinations(range(3), degree)
        for bits in product(range(2), repeat=degree)
    ]


def matrix_record(matrix):
    return {"shape": list(matrix.shape), "entry": matrix.tolist(), "rank": matrix.rank()}


def main():
    # Near delta=0: e0=N; e1=0; e2=e3=S-N; e4=e5=T-N.
    specialization = [
        {(0,): 1}, {}, {(0,): -1, (1,): 1}, {(0,): -1, (1,): 1},
        {(0,): -1, (2,): 1}, {(0,): -1, (2,): 1},
    ]
    # The restrictions of dlog(alpha1),...,dlog(alpha4).
    torus_one_forms = [
        {(0,): 1, (2,): 1}, {(0,): 1, (3,): 1},
        {(0,): 1, (1,): -1, (4,): 1}, {(0,): 1, (1,): -1, (5,): 1},
    ]
    residue_matrix = {}
    restriction_matrix = {}
    row = []
    y_dimension = {0: 1, 4: 0}
    for degree in range(1, 4):
        basis = open_basis(degree)
        residue_basis = list(combinations((1, 2), degree - 1))
        residue = sp.zeros(len(residue_basis), len(basis))
        for column, word in enumerate(basis):
            form = expand(word, specialization)
            for index, target in enumerate(residue_basis):
                residue[index, column] = form.get((0,) + target, 0)
        assert residue.rank() == len(residue_basis)
        y_dimension[degree] = len(basis) - residue.rank()
        residue_matrix[degree] = residue
    for degree in range(5):
        basis = open_basis(degree)
        torus_basis = list(combinations(range(4), degree))
        restriction = sp.zeros(len(basis), len(torus_basis))
        for column, word in enumerate(torus_basis):
            form = expand(word, torus_one_forms, factor_restriction=True)
            for index, target in enumerate(basis):
                restriction[index, column] = form.get(target, 0)
        restriction_matrix[degree] = restriction
        if degree in residue_matrix:
            assert residue_matrix[degree] * restriction == sp.zeros(residue_matrix[degree].rows, restriction.cols)
        row.append({
            "degree": degree,
            "open_basis": basis,
            "open_dimension": len(basis),
            "hypersurface_dimension": y_dimension[degree],
            "residue": matrix_record(residue_matrix[degree]) if degree in residue_matrix else None,
            "torus_restriction": matrix_record(restriction),
        })
    relative = []
    for degree in range(1, 6):
        prev = degree - 1
        coker = y_dimension.get(prev, 0) - (restriction_matrix[prev].rank() if prev in restriction_matrix else 0)
        kernel = (comb(4, degree) if degree <= 4 else 0) - (restriction_matrix[degree].rank() if degree in restriction_matrix else 0)
        relative.append({
            "degree": degree,
            "graded_piece": [piece for piece in [
                {"weight": 2 * prev, "dimension": int(coker)},
                {"weight": 2 * degree, "dimension": int(kernel)},
            ] if piece["dimension"]],
        })
    output = {
        "scope": "Torus hypersurface Y and H*(Gm^4,Y); no identification with the graph motive without boundary corrections",
        "sympy": sp.__version__,
        "one_form_basis": ["dlog(delta)", "dlog(1+delta)", "dlog(u)", "dlog(1-u)", "dlog(v)", "dlog(1-v)"],
        "row": row,
        "bare_relative_graded": relative,
    }
    destination = Path(__file__).with_name("theta-cohomology.json")
    destination.write_text(json.dumps(output, indent=2, default=int) + "\n")
    print("Hypersurface dimensions:", y_dimension)
    print("Residue ranks:", {degree: matrix.rank() for degree, matrix in residue_matrix.items()})
    print("Torus restriction ranks:", {degree: matrix.rank() for degree, matrix in restriction_matrix.items()})
    print("Bare relative graded:", relative)
    print("Wrote", destination)


if __name__ == "__main__":
    main()
