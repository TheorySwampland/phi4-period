"""Picard restriction complex for the original five-edge theta graph boundary.

Run: uv run --no-project --with sympy==1.14.0 python <this file>
The geometric identification of these matrices is proved in the companion note.
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as sp


H, P, X, Y = (sp.eye(4)[:, i] for i in range(4))
quadric = 2 * H - P - X - Y
relations_5 = [P, X - H, Y - H]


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
    assert projection * section == sp.eye(len(free))
    assert projection * rows.T == sp.zeros(len(free), len(relations))
    return {"projection": projection, "section": section, "free": free}


single = {
    (i,): quotient([quadric] if i < 5 else relations_5) for i in range(1, 6)
}
pair = {}
for face in combinations(range(1, 6), 2):
    if face == (1, 2):
        relations = [X, Y - H, P - H]
    elif face == (3, 4):
        relations = [Y, X - H, P - H]
    elif 5 in face:
        relations = relations_5
    else:
        relations = [quadric]
    pair[face] = quotient(relations)

triple = {}
for face in combinations(range(1, 6), 3):
    if face in ((1, 2, 5), (3, 4, 5)):
        continue
    remaining = set(range(1, 6)) - set(face)
    projection = sp.Matrix(
        [[1, int(5 in remaining), int(bool(remaining & {1, 2})),
          int(bool(remaining & {3, 4}))]]
    )
    triple[face] = {"projection": projection, "section": H, "free": [0]}


def block_offsets(faces):
    offset = 0
    result = {}
    for face, data in faces.items():
        result[face] = offset
        offset += data["projection"].rows
    return result, offset


def differential(source, target):
    source_offset, source_dimension = block_offsets(source)
    target_offset, target_dimension = block_offsets(target)
    matrix = sp.zeros(target_dimension, source_dimension)
    for face, data in target.items():
        for i in range(len(face)):
            subface = face[:i] + face[i + 1:]
            if subface not in source:
                continue
            source_data = source[subface]
            block = data["projection"] * source_data["section"]
            assert (
                data["projection"]
                == block * source_data["projection"]
            ), (subface, face)
            row, column = target_offset[face], source_offset[subface]
            matrix[row:row + block.rows, column:column + block.cols] = (-1) ** i * block
    return matrix


d0 = differential(single, pair)
d1 = differential(pair, triple)
assert d1 * d0 == sp.zeros(d1.rows, d0.cols)
ambient = quotient([quadric])
ambient_map = sp.Matrix.vstack(*(
    data["projection"] * ambient["section"] for data in single.values()
))
assert d0 * ambient_map == sp.zeros(d0.rows, ambient_map.cols)
assert ambient_map.rank() == 3
assert d0.rank() == 10
assert d1.rank() == 8


def matrix_list(matrix):
    return [[str(entry) for entry in row] for row in matrix.tolist()]


def face_output(faces):
    return [
        {
            "face": list(face),
            "dimension": data["projection"].rows,
            "projection_from_H_EP_EX_EY": matrix_list(data["projection"]),
            "free_basis_index": data["free"],
        }
        for face, data in faces.items()
    ]


output = {
    "graph": "theta with path lengths 2,2,1",
    "ambient_picard_basis": ["H", "E_P", "E_X", "E_Y"],
    "q_2_complex_dimensions": [d0.cols, d0.rows, d1.rows],
    "differential_rank": [d0.rank(), d1.rank()],
    "cohomology_dimension": [
        d0.cols - d0.rank(),
        d0.rows - d0.rank() - d1.rank(),
        d1.rows - d1.rank(),
    ],
    "ambient_image_rank": ambient_map.rank(),
    "ambient_image_equals_degree_zero_kernel": (
        ambient_map.rank() == d0.cols - d0.rank()
    ),
    "single": face_output(single),
    "pair": face_output(pair),
    "triple": face_output(triple),
    "matrix_d0": matrix_list(d0),
    "matrix_d1": matrix_list(d1),
    "matrix_ambient_restriction": matrix_list(ambient_map),
    "d_squared_zero": True,
    "scope": (
        "Exact Picard restriction calculation. The companion note supplies the "
        "graph-model geometry, other cohomology rows, and simplex framing."
    ),
}
destination = Path(__file__).with_name("theta-boundary.json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({key: output[key] for key in (
    "q_2_complex_dimensions", "differential_rank", "cohomology_dimension",
    "ambient_image_rank", "ambient_image_equals_degree_zero_kernel", "d_squared_zero"
)}, indent=2))
