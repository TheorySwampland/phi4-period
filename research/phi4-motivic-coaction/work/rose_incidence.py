"""Weight-four partial-boundary maps in the rose toric face system."""

from itertools import combinations
import json
from pathlib import Path

import sympy as sp


def subsets(size):
    return [tuple(face) for k in range(1, size) for face in combinations(range(size), k)]


def ray(face, size):
    return sp.Matrix([int(i in face) - int(size - 1 in face) for i in range(size - 1)])


def ray_quotient(vector):
    dimension = vector.rows
    pivot = next(i for i in range(dimension) if vector[i])
    free = [i for i in range(dimension) if i != pivot]
    projection = sp.zeros(dimension - 1, dimension)
    for row, index in enumerate(free):
        projection[row, index] = 1
        projection[row, pivot] = -vector[index] / vector[pivot]
    section = sp.Matrix.hstack(*(sp.eye(dimension)[:, index] for index in free))
    assert projection * vector == sp.zeros(dimension - 1, 1)
    assert projection * section == sp.eye(dimension - 1)
    return projection, section


def wedge(left, right):
    return sp.Matrix([
        left[i] * right[j] - left[j] * right[i]
        for i, j in combinations(range(left.rows), 2)
    ])


face4 = subsets(4)
matrix4 = sp.Matrix.hstack(*(ray(face, 4) for face in face4))
assert matrix4.rank() == 3

face5 = subsets(5)
vectors = {face: ray(face, 5) for face in face5}
quotients = {face: ray_quotient(vectors[face]) for face in face5}
index = {face: i for i, face in enumerate(face5)}
flags = [(first, second) for first in face5 for second in face5 if set(first) < set(second)]
assert len(flags) == 150

first_map = sp.zeros(3 * len(face5), len(flags))
for column, (first, second) in enumerate(flags):
    # Primitive complex orientation: the two normal-ray insertions have the
    # same sign; their successive exterior insertions anticommute.
    for target, other in ((first, second), (second, first)):
        projection, _ = quotients[target]
        first_map[3 * index[target]:3 * index[target] + 3, column] = projection * vectors[other]

second_map = sp.zeros(6, 3 * len(face5))
for face in face5:
    _, section = quotients[face]
    for column in range(3):
        second_map[:, 3 * index[face] + column] = wedge(vectors[face], section[:, column])

assert second_map * first_map == sp.zeros(6, 150)
first_rank = first_map.rank()
second_rank = second_map.rank()
assert first_rank == 84
assert second_rank == 6


def entries(matrix):
    return [[int(value) for value in row] for row in matrix.tolist()]


output = {
    "rose4": {
        "ray_index": [list(face) for face in face4],
        "matrix": entries(matrix4),
        "rank": matrix4.rank(),
        "kernel_dimension": 14 - matrix4.rank(),
        "source": "fourteen Q(-2) facet classes",
        "target": "H^5(relative rose4)=N_4 tensor Q(-2)",
    },
    "rose5": {
        "ray_index": [list(face) for face in face5],
        "flag_index": [[list(first), list(second)] for first, second in flags],
        "matrix_face_to_facet": entries(first_map),
        "matrix_facet_to_body": entries(second_map),
        "dimensions": [150, 90, 6],
        "ranks": [first_rank, second_rank],
        "composition_zero": True,
        "cohomology_dimension": [150 - first_rank, 90 - first_rank - second_rank, 6 - second_rank],
        "wedge_basis": [list(pair) for pair in combinations(range(4), 2)],
        "interpretation": (
            "The 66-dimensional left kernel is the weight-four toric absolute "
            "cohomology term. The final six-dimensional target is higher "
            "relative cohomology, not a middle-degree graph period space."
        ),
    },
    "scope": "Exact matrices for the partial-boundary exterior coefficient system; see companion proof.",
}
destination = Path(__file__).with_name("rose-incidence.json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({
    "rose4_rank": output["rose4"]["rank"],
    "rose4_kernel": output["rose4"]["kernel_dimension"],
    "rose5_dimensions": output["rose5"]["dimensions"],
    "rose5_ranks": output["rose5"]["ranks"],
    "rose5_cohomology": output["rose5"]["cohomology_dimension"],
    "composition_zero": True,
}, indent=2))
