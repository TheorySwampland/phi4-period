"""Exact Cech incidence ranks for the coordinate boundary of projective 5-space.

Run with ``uv run research/phi4-motivic-coaction/work/weight_four_incidence.py``.
The matrices are rational restriction matrices in each even cohomology row.
"""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def rank(matrix):
    if not matrix:
        return 0
    rows = [[Fraction(entry) for entry in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next(
            (i for i in range(pivot_row, len(rows)) if rows[i][column]), None
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [entry / scale for entry in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            factor = rows[i][column]
            if factor:
                rows[i] = [
                    a - factor * b for a, b in zip(rows[i], rows[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def incidence(source, target):
    index = {face: i for i, face in enumerate(source)}
    matrix = [[0] * len(source) for _ in target]
    for row, face in enumerate(target):
        for i in range(len(face)):
            matrix[row][index[face[:i] + face[i + 1 :]]] = (-1) ** i
    return matrix


def compose_is_zero(left, right):
    if not left or not right:
        return True
    return all(
        sum(left[i][j] * right[j][k] for j in range(len(right))) == 0
        for i in range(len(left))
        for k in range(len(right[0]))
    )


def row_data(tate_index):
    # A k-fold coordinate intersection is P^(5-k), with H^(2r)=Q(-r)
    # precisely when k <= 5-r. Cech degree is p=k-1.
    face_sets = [
        list(combinations(range(6), k)) for k in range(1, 6 - tate_index)
    ]
    matrices = [incidence(a, b) for a, b in zip(face_sets, face_sets[1:])]
    ranks = [rank(matrix) for matrix in matrices]
    dimensions = [len(faces) for faces in face_sets]
    cohomology = [
        dimensions[p]
        - (ranks[p - 1] if p else 0)
        - (ranks[p] if p < len(ranks) else 0)
        for p in range(len(dimensions))
    ]
    chain_condition = all(
        compose_is_zero(matrices[i + 1], matrices[i])
        for i in range(len(matrices) - 1)
    )
    return {
        "q": 2 * tate_index,
        "tate_index": tate_index,
        "dimensions_by_cech_degree": dimensions,
        "differential_rank": ranks,
        "cohomology_dimension": cohomology,
        "d_squared_zero": chain_condition,
        "nonzero_total_degree": [
            {"degree": p + 2 * tate_index, "dimension": dimension}
            for p, dimension in enumerate(cohomology)
            if dimension
        ],
    }


rows = [row_data(r) for r in range(3)]
weight_four_matrix = incidence(
    list(combinations(range(6), 1)), list(combinations(range(6), 2))
)
diagonal_is_kernel = all(sum(row) == 0 for row in weight_four_matrix)
output = {
    "ambient": "P^5",
    "boundary": "union of six coordinate P^4 hyperplanes",
    "row": rows,
    "weight_four_diagonal": {
        "domain_dimension": 6,
        "rank": rank(weight_four_matrix),
        "kernel_dimension": 6 - rank(weight_four_matrix),
        "all_ones_is_kernel": diagonal_is_kernel,
        "interpretation": "restriction of the ambient hyperplane-square class",
    },
    "total_degree_four_graded": [
        {"weight": row["q"], "dimension": term["dimension"]}
        for row in rows
        for term in row["nonzero_total_degree"]
        if term["degree"] == 4
    ],
    "scope": (
        "Exact incidence calculation. Betti annihilation of the diagonal and "
        "the realization-category conclusion are proved in the companion note."
    ),
}
destination = Path(__file__).with_name("weight-four-incidence.json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output, indent=2))
