"""Recover the weight-11 part of P8,16 from Panzer--Schnetz's coaction table.

This computes in the tabulated motivic MZV model. It does not identify that
model with Brown's canonical framed graph amplitudes.
Run with: uv run python research/phi4-motivic-coaction/work/period-weight-split.py
"""

from fractions import Fraction as Q
import json


def solve(matrix, target):
    rows = [[Q(value) for value in row] + [Q(value)]
            for row, value in zip(matrix, target, strict=True)]
    size = len(rows)
    for col in range(size):
        pivot = next(row for row in range(col, size) if rows[row][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [entry / divisor for entry in rows[col]]
        for row in range(size):
            if row != col:
                factor = rows[row][col]
                rows[row] = [a - factor * b
                             for a, b in zip(rows[row], rows[col], strict=True)]
    return [row[-1] for row in rows]


# Column order: P7,1, P7,2, P3*P6,3, P3^2*P4.
# Row order: coefficient of P6,3 in delta3; coefficient of P3*P4 in
# delta3; coefficient of P3^2 in delta5; coefficient of 1 in delta11.
matrix = [
    [0, 0, 6, 0],
    [0, Q(7, 12), Q(63, 5), 12],
    [0, Q(-5, 18), -30, 20],
    [Q(33759, 64), Q(-195379, 192), 0, 0],
]
target = [Q(-40), Q(48), Q(-256), Q(-3670083, 5)]
coefficient = solve(matrix, target)
residual = [sum(Q(a) * b for a, b in zip(row, coefficient, strict=True)) - t
            for row, t in zip(matrix, target, strict=True)]
if any(residual):
    raise ValueError("Nonzero reconstruction residual")

# The P8,17 delta3 row contains exactly +A11/16 - P8,16/16.
p817_weight11_part = [Q(-200399, 9207), Q(169, 5), Q(-5, 12), Q(-43, 45)]
if p817_weight11_part != [x / 16 for x in coefficient]:
    raise ValueError("P8,17 weight-11 cancellation failed")

result = {
    "scope": "Tabulated motivic MZV model; no canonical graph-lift assertion",
    "A11": dict(zip(
        ["P7,1", "P7,2", "P3*P6,3", "P3^2*P4"],
        [str(x) for x in coefficient], strict=True)),
    "B10": "P8,16 - A11",
    "derivative_residual": [str(x) for x in residual],
    "delta3_P8,17": {"B10": "-1/16", "P4^2": "-21/20", "P3*P5": "758/441"},
    "delta_B10": {
        "3": {"P5": "3200/49"},
        "5": {"P4": "-864"},
        "7": {"P3": "2856"}},
}
print(json.dumps(result, indent=2))
