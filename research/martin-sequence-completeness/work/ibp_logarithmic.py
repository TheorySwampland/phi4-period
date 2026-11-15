"""Exact generic-rank certificate for low-degree local IBP fields.

Run with uv run --with sympy research/martin-sequence-completeness/work/ibp_logarithmic.py.
The nonzero three-dimensional minor proves a generic statement: its entries
are polynomial functions of the four centers, and its specialization is nonzero.
"""

from itertools import product
import json
from pathlib import Path

import sympy as sp


def exponents(dimension, degree):
    return [
        exponent
        for exponent in product(range(degree + 1), repeat=dimension)
        if sum(exponent) <= degree
    ]


def logarithmic_matrix(dimension, degree):
    x = sp.symbols(f"x0:{dimension}")
    centers = [tuple(0 for _ in x)]
    centers += [
        tuple(int(j == i) for j in range(dimension))
        for i in range(3)
    ]
    q = [
        sum((x[j] - center[j]) ** 2 for j in range(dimension))
        for center in centers
    ]
    ew = exponents(dimension, degree)
    el = exponents(dimension, degree - 1)
    er = exponents(dimension, degree + 1)
    mw = [sp.prod(x[j] ** e[j] for j in range(dimension)) for e in ew]
    ml = [sp.prod(x[j] ** e[j] for j in range(dimension)) for e in el]
    row_index = {e: i for i, e in enumerate(er)}
    matrix = sp.zeros(4 * len(er), dimension * len(ew) + 4 * len(el))

    for j in range(dimension):
        for k, monomial in enumerate(mw):
            for i in range(4):
                polynomial = sp.Poly(monomial * (x[j] - centers[i][j]), x)
                for exponent, coefficient in polynomial.terms():
                    matrix[i * len(er) + row_index[exponent], j * len(ew) + k] = coefficient

    for i in range(4):
        for k, monomial in enumerate(ml):
            for exponent, coefficient in sp.Poly(-monomial * q[i], x).terms():
                column = dimension * len(ew) + i * len(el) + k
                matrix[i * len(er) + row_index[exponent], column] = coefficient

    return matrix, {
        "dimension": dimension,
        "field_degree": degree,
        "center": centers,
        "field_exponent": ew,
        "quotient_exponent": el,
        "equation_exponent": er,
        "matrix_shape": matrix.shape,
    }


def main():
    matrix, certificate = logarithmic_matrix(3, 3)
    _, pivot_rows = matrix.T.rref()
    if len(pivot_rows) != matrix.cols:
        raise AssertionError("The specialized matrix does not have full column rank.")
    square = matrix.extract(pivot_rows, range(matrix.cols))
    determinant = square.det(method="domain-ge")
    if determinant == 0:
        raise AssertionError("The selected maximal minor vanishes.")
    certificate.update(
        {
            "generic_conclusion": "No nonzero degree-at-most-three field tangent to all four generic three-dimensional point quadrics.",
            "pivot_row": list(pivot_rows),
            "minor_determinant": str(determinant),
            "rank": len(pivot_rows),
            "nullity": 0,
        }
    )

    samples = []
    for degree in (2, 3):
        test_matrix, info = logarithmic_matrix(4, degree)
        rank = test_matrix.rank()
        samples.append(
            {
                "dimension": 4,
                "field_degree": degree,
                "matrix_shape": test_matrix.shape,
                "rank": rank,
                "nullity": test_matrix.cols - rank,
            }
        )
    result = {
        "purpose": "Exact polynomial-minor certificate and illustrative four-dimensional dimensions; no graph-period numerical screen.",
        "three_dimensional_generic_certificate": certificate,
        "four_dimensional_sample": samples,
    }
    target = Path(__file__).with_name("ibp-logarithmic.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "three_dimensional_rank": certificate["rank"],
        "minor_determinant": certificate["minor_determinant"],
        "four_dimensional_sample": samples,
    }, indent=2))


if __name__ == "__main__":
    main()
