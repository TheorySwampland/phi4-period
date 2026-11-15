"""Finite graded word evaluation of the symmetrized square endpoint.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
Earlier certificate modules are imported for algebra helpers only.
"""

from collections import defaultdict
from itertools import product
import json
from pathlib import Path

import sympy as s

import six_loop_stokes as a
import six_loop_angular_mzv as angular


def relation_system(weight):
    slots, matrix, labels = angular.relation_system(weight)
    convergent_rank = len(matrix.rref()[1])
    if weight in (6, 7):
        extra_rows, extra_labels = [], []
        for right in a.admissible(weight - 1):
            sh = a.shuffle((1,), a.word(right))
            st = {a.word(index): coefficient for index, coefficient in a.stuffle((1,), right).items()}
            difference = a.add(sh, a.scale(st, -1))
            assert all(w[0] == 0 and w[-1] == 1 for w in difference)
            extra_rows.append(a.vector({a.index(w): coefficient for w, coefficient in difference.items()}, slots))
            extra_labels.append({"kind": "single_zeta1_double_shuffle_cancellation", "right": list(right), "cancelled_divergent_index": [1] + list(right)})
        matrix = s.Matrix.vstack(matrix, *extra_rows)
        labels += extra_labels
    return slots, matrix, labels, convergent_rank


def main():
    q, L, f1, f2, f3, f4, z2, z3, z4 = s.symbols("q L f1 f2 f3 f4 z2 z3 z4")
    C_symbolic = 6 * f4 - 3 * L * f3 + L**2 * f2 / 2 + 3 * L * z3 - z2 * L**2 / 2 - 6 * z4
    B_symbolic = 2 * (f2 - z2) - L * f1
    derivatives = {q: q, L: 1, f1: q / (1 - q), f2: f1, f3: f2, f4: f3}
    D = lambda expression: sum(s.diff(expression, variable) * derivative for variable, derivative in derivatives.items())
    DC_symbolic = D(C_symbolic)
    P_symbolic = (
        DC_symbolic * B_symbolic**2 + 2 * C_symbolic * B_symbolic * f1 + 2 * C_symbolic * B_symbolic * L
        + 2 * DC_symbolic * B_symbolic * L + 2 * C_symbolic * f1 * L + 2 * C_symbolic * B_symbolic + 2 * C_symbolic * L**2
        + 2 * DC_symbolic * L**2 + 4 * C_symbolic * L
    )
    primitive = q * C_symbolic * (B_symbolic**2 + 2 * B_symbolic * L + 2 * L**2) / (1 - q)
    stokes_residual = s.factor(D(primitive) / q - C_symbolic * B_symbolic**2 / (1 - q)**2 - P_symbolic / (1 - q))
    assert stokes_residual == 0

    log = {((0,), ()): s.Integer(1)}
    log2 = a.multiply(log, log)
    Li1 = a.function(1)
    C = a.add(a.scale(a.function(4), 6), a.scale(a.multiply(log, a.function(3)), -3), a.scale(a.multiply(log2, a.function(2)), s.Rational(1, 2)), a.scale(a.multiply(log, a.constant(3)), 3), a.scale(a.multiply(log2, a.constant(2)), s.Rational(-1, 2)), a.scale(a.constant(4), -6))
    DC = a.add(a.scale(a.function(3), 3), a.scale(a.multiply(log, a.function(2)), -2), a.scale(a.multiply(log2, Li1), s.Rational(1, 2)), a.scale(a.constant(3), 3), a.scale(a.multiply(a.constant(2), log), -1))
    B = a.add(a.scale(a.function(2), 2), a.scale(a.constant(2), -2), a.scale(a.multiply(log, Li1), -1))
    P8 = a.add(a.multiply(DC, a.multiply(B, B)), a.scale(a.multiply(a.multiply(C, B), Li1), 2), a.scale(a.multiply(a.multiply(C, B), log), 2))
    P7 = a.scale(a.add(a.multiply(a.multiply(DC, B), log), a.multiply(a.multiply(C, Li1), log), a.multiply(C, B), a.multiply(C, log2)), 2)
    P6 = a.add(a.scale(a.multiply(DC, log2), 2), a.scale(a.multiply(C, log), 4))
    words_by_weight = {weight: a.integrate_endpoint(poly) for weight, poly in [(6, P6), (7, P7), (8, P8)]}
    basis_by_weight = {
        6: (["zeta(6)", "zeta(3)^2"], [{(6,): 1}, angular.zeta_product((3,), (3,))]),
        7: (["zeta(7)", "zeta(2)*zeta(5)", "zeta(3)*zeta(4)"], [{(7,): 1}, angular.zeta_product((2,), (5,)), angular.zeta_product((3,), (4,))]),
        8: (["zeta(5,3)", "zeta(8)", "zeta(3)*zeta(5)", "zeta(2)*zeta(3)^2"], [{(5, 3): 1}, {(8,): 1}, angular.zeta_product((3,), (5,)), angular.zeta_product((2,), (3,), (3,))]),
    }
    result = {
        "scope": "Standalone symmetrized endpoint path period; no graph-lift or full contour identity assertion",
        "stokes_primitive": "q*C*(B^2+2*B*L+2*L^2)/(1-q)",
        "exact_stokes_residual": "0",
        "grade": {},
    }
    for weight, words in words_by_weight.items():
        assert all(sum(index) == weight for index in words)
        slots, matrix, labels, convergent_rank = relation_system(weight)
        reduced, pivots = matrix.rref()
        def normal(row):
            row = row.copy()
            for i, pivot in enumerate(pivots):
                row -= row[pivot] * reduced[i, :]
            return row
        names, basis = basis_by_weight[weight]
        vectors = [a.vector(poly, slots) for poly in basis]
        free = [i for i in range(len(slots)) if i not in pivots]
        normal_basis = s.Matrix([[normal(row)[i] for row in vectors] for i in free])
        target = a.vector(words, slots)
        normal_target = s.Matrix([normal(target)[i] for i in free])
        coefficients = tuple(next(iter(s.linsolve((normal_basis, normal_target)))))
        assert all(coefficient.is_Rational for coefficient in coefficients)
        relation = words.copy()
        for coefficient, poly in zip(coefficients, basis):
            relation = a.add(relation, a.scale(poly, -coefficient))
        result["grade"][str(weight)] = {
            "basis_coefficient": dict(zip(names, map(str, coefficients))),
            "convergent_word_vector": angular.serialize(words),
            "admissible_count": len(slots),
            "convergent_relation_rank": convergent_rank,
            "total_relation_rank": len(pivots),
            "relation_witness": angular.witness(relation, slots, matrix, labels),
            "exact_witness_residual": "0",
        }
    Path(__file__).with_name("six-loop-square-endpoint.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"exact_stokes_residual": "0", "grade": {weight: data["basis_coefficient"] for weight, data in result["grade"].items()}}, indent=2))


if __name__ == "__main__":
    main()
