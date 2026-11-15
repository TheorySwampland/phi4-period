"""Exact adjacent-face incidence calculations for the five-edge theta."""

import json
from pathlib import Path

import sympy as sp


H, X, Y, Z = (sp.eye(4)[:, i] for i in range(4))


def quotient(relations):
    rows = sp.Matrix.vstack(*(relation.T for relation in relations))
    reduced, pivots = rows.rref()
    free = [i for i in range(4) if i not in pivots]
    projection = sp.zeros(len(free), 4)
    for row, index in enumerate(free):
        projection[row, index] = 1
        for pivot_row, pivot in enumerate(pivots):
            projection[row, pivot] = -reduced[pivot_row, index]
    section = sp.Matrix.hstack(*(sp.eye(4)[:, i] for i in free))
    return projection, section


q = 2 * H - X - Y - Z
component = {
    1: quotient([q]),
    2: quotient([q]),
    3: quotient([Y, X - H, Z - H]),
    4: quotient([Z, X - H, Y - H]),
}
edge = {
    (1, 2): sp.Matrix([[1, 0, 1, 1]]),
    (1, 3): sp.Matrix([[1, 1, 0, 1]]),
    (1, 4): sp.Matrix([[1, 1, 1, 0]]),
    (2, 3): sp.Matrix([[1, 1, 0, 1]]),
    (2, 4): sp.Matrix([[1, 1, 1, 0]]),
}
offset, position = {}, 0
for label, (projection, section) in component.items():
    offset[label] = position
    position += projection.rows
theta_matrix = sp.zeros(5, position)
for row, ((i, j), restriction) in enumerate(edge.items()):
    for label, sign in ((i, -1), (j, 1)):
        projection, section = component[label]
        block = restriction * section
        assert block * projection == restriction
        theta_matrix[row, offset[label]:offset[label] + block.cols] = sign * block
_, ambient_section = quotient([q])
ambient_map = sp.Matrix.vstack(*(
    projection * ambient_section for projection, _ in component.values()
))
assert theta_matrix * ambient_map == sp.zeros(5, 3)
assert theta_matrix.rank() == 5
assert ambient_map.rank() == 3

# The figure-eight boundary's nonzero H^2 restrictions form the four-cycle K_2,2.
square_edges = [(1, 3), (1, 4), (2, 3), (2, 4)]
square = sp.zeros(4, 4)
for row, (i, j) in enumerate(square_edges):
    square[row, i - 1] = -1
    square[row, j - 1] = 1
assert square.rank() == 3
cycle = sp.Matrix([[1, -1, -1, 1]])
assert cycle * square == sp.zeros(1, 4)
assert all(entry != 0 for entry in cycle)


def entries(matrix):
    return [[str(value) for value in row] for row in matrix.tolist()]


output = {
    "theta4": {
        "path_lengths": [2, 1, 1],
        "picard_basis": ["H", "E_long_path", "E_first_direct", "E_second_direct"],
        "q2_complex_dimension": [8, 5],
        "differential_rank": theta_matrix.rank(),
        "cohomology_dimension": [3, 0],
        "ambient_image_rank": ambient_map.rank(),
        "restriction_matrix": entries(theta_matrix),
        "ambient_matrix": entries(ambient_map),
        "relative_result": "H^3=Q(0), other degrees zero",
    },
    "figure_eight": {
        "cycle_lengths": [2, 2],
        "edge_order": square_edges,
        "q2_complex_dimension": [4, 4],
        "differential_rank": square.rank(),
        "cohomology_dimension": [1, 1],
        "restriction_matrix": entries(square),
        "cokernel_functional": entries(cycle),
        "relative_result": "H^3=Q(0), H^4=Q(-1), other degrees zero",
    },
    "bubble_tadpole": {
        "absolute_to_boundary_H2": [[1], [1]],
        "relative_result": "H^2=Q(0), H^3=Q(-1), other degrees zero",
    },
    "scope": "The companion note supplies geometric and Betti-framing arguments.",
}
destination = Path(__file__).with_name("theta-face.json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({
    "theta4_rank": theta_matrix.rank(),
    "theta4_ambient_rank": ambient_map.rank(),
    "figure_eight_rank": square.rank(),
    "figure_eight_cycle": entries(cycle),
}, indent=2))
