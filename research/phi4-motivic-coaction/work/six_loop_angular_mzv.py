"""Finite word certificate for the angular monodromy-sector endpoints.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
This imports only algebra helpers from six_loop_stokes; it does not rerun that
module's previous endpoint or radial-current calculation.
"""

from collections import defaultdict
from itertools import product
import json
from pathlib import Path

import sympy as s

import six_loop_stokes as a


def power(poly, exponent):
    result = {((), ()): s.Integer(1)}
    for _ in range(exponent):
        result = a.multiply(result, poly)
    return result


def zeta_product(*indices):
    current = {(): s.Integer(1)}
    for idx in indices:
        combined = defaultdict(lambda: s.Integer(0))
        for previous, coefficient in current.items():
            for target, factor in a.shuffle(previous, a.word(idx)).items():
                combined[target] += coefficient * factor
        current = dict(combined)
    return a.reg_words(current)


def relation_system(weight, include_depth_two_sum=False):
    slots = a.admissible(weight)
    rows = []
    labels = []
    for left_weight in range(2, weight - 1):
        for left, right in product(a.admissible(left_weight), a.admissible(weight - left_weight)):
            sh = a.reg_words(a.shuffle(a.word(left), a.word(right)))
            st = a.reg_words({a.word(index): coefficient for index, coefficient in a.stuffle(left, right).items()})
            rows.append(a.vector(a.add(sh, a.scale(st, -1)), slots))
            labels.append({"kind": "convergent_double_shuffle", "left": list(left), "right": list(right)})
    for index in slots:
        dual = a.index(tuple(1 - letter for letter in reversed(a.word(index))))
        rows.append(a.vector(a.add({index: s.Integer(1)}, {dual: s.Integer(-1)}), slots))
        labels.append({"kind": "duality", "index": list(index), "dual": list(dual)})
    if include_depth_two_sum:
        # Only one zeta(1) occurs. The same nonconvergent zeta(1,weight-1)
        # word cancels before the row is admitted to the finite system.
        sh = a.shuffle(a.word((1,)), a.word((weight - 1,)))
        st = {a.word(index): coefficient for index, coefficient in a.stuffle((1,), (weight - 1,)).items()}
        difference = a.add(sh, a.scale(st, -1))
        assert all(w[0] == 0 and w[-1] == 1 for w in difference)
        rows.append(a.vector({a.index(w): coefficient for w, coefficient in difference.items()}, slots))
        labels.append({"kind": "single_zeta1_double_shuffle_cancellation", "left": [1], "right": [weight - 1], "cancelled_divergent_index": [1, weight - 1]})
    matrix = s.Matrix.vstack(*rows)
    return slots, matrix, labels


def witness(expression, slots, matrix, labels):
    target = a.vector(expression, slots).T
    solution, parameters = matrix.T.gauss_jordan_solve(target)
    solution = solution.subs({parameter: 0 for parameter in parameters})
    assert matrix.T * solution == target
    return [dict(label, coefficient=str(coefficient)) for label, coefficient in zip(labels, solution) if coefficient]


def serialize(poly):
    return {",".join(map(str, index)): str(coefficient) for index, coefficient in sorted(poly.items()) if coefficient}


def main():
    log = {((0,), ()): s.Integer(1)}
    log2, log3, log4, log5 = (power(log, k) for k in (2, 3, 4, 5))
    difference = a.add(a.function(2), a.scale(a.constant(2), -1))

    # J = integral F/(1-q)^2, F=-4 L^4(Li_2-zeta_2)-L^6.
    # Rational IBP with q/(1-q) gives J=-integral (D F)/(1-q).
    DJ = a.add(
        a.scale(a.multiply(log3, difference), -16),
        a.scale(a.multiply(log4, a.function(1)), -4),
        a.scale(log5, -6),
    )
    J = a.integrate_endpoint(DJ)

    C = a.add(
        a.scale(a.function(4), 6),
        a.scale(a.multiply(log, a.function(3)), -3),
        a.scale(a.multiply(log2, a.function(2)), s.Rational(1, 2)),
        a.scale(a.multiply(log, a.constant(3)), 3),
        a.scale(a.multiply(log2, a.constant(2)), s.Rational(-1, 2)),
        a.scale(a.constant(4), -6),
    )
    DC = a.add(
        a.scale(a.function(3), 3),
        a.scale(a.multiply(log, a.function(2)), -2),
        a.scale(a.multiply(log2, a.function(1)), s.Rational(1, 2)),
        a.scale(a.constant(3), 3),
        a.scale(a.multiply(a.constant(2), log), -1),
    )
    DE = a.scale(a.add(a.multiply(DC, log2), a.scale(a.multiply(C, log), 2)), s.Rational(-1, 3))
    E = a.integrate_endpoint(DE)

    z6 = {(6,): s.Integer(1)}
    z33 = zeta_product((3,), (3,))
    z24_product = zeta_product((2,), (4,))
    J_intermediate = a.add({(2, 4): s.Integer(96), (5, 1): s.Integer(96), (6,): s.Integer(-624)})
    E_intermediate = a.add(
        {(2, 4): s.Integer(-4), (3, 3): s.Integer(-2), (4, 2): s.Integer(2), (5, 1): s.Integer(4)},
        a.scale(z33, 6), a.scale(z24_product, 8),
    )
    J_reduced = a.add(a.scale(z6, -352), a.scale(z33, -144))
    E_reduced = a.add(a.scale(z6, 7), a.scale(z33, 9))
    combined = a.add(J, a.scale(E, 16))

    _, convergent6, _ = relation_system(6)
    slots6, matrix6, labels6 = relation_system(6, include_depth_two_sum=True)
    identities = {
        "J_to_intermediate": a.add(J, a.scale(J_intermediate, -1)),
        "J_to_reduced": a.add(J, a.scale(J_reduced, -1)),
        "Epi_to_intermediate": a.add(E, a.scale(E_intermediate, -1)),
        "Epi_to_reduced": a.add(E, a.scale(E_reduced, -1)),
        "J_plus_16Epi": a.add(combined, a.scale(z6, 240)),
    }
    witnesses = {}
    for name, value in identities.items():
        try:
            witnesses[name] = witness(value, slots6, matrix6, labels6)
        except ValueError as error:
            raise ValueError(f"No finite word witness for {name}; difference={serialize(value)}") from error

    slots8, matrix8, labels8 = relation_system(8)
    z26_product = zeta_product((2,), (6,))
    multiplication_identity = a.add(z26_product, {(8,): s.Rational(-5, 3)})
    witnesses["zeta2_zeta6_to_zeta8"] = witness(multiplication_identity, slots8, matrix8, labels8)

    result = {
        "scope": "Exact finite iterated-integral endpoints for the presentation-dependent explicit pi^2 sector; no graph-lift or full six-loop signed relation asserted",
        "sympy": s.__version__,
        "J_weight6_word_vector": serialize(J),
        "Epi_weight6_word_vector": serialize(E),
        "J_reduction": {"zeta(6)": "-352", "zeta(3)^2": "-144"},
        "Epi_reduction": {"zeta(6)": "7", "zeta(3)^2": "9"},
        "combination": "J + 16 Epi = -240 zeta(6)",
        "with_outer_Tate_factor": "6 zeta(2) * (J + 16 Epi) = -2400 zeta(8)",
        "weight6_admissible_count": len(slots6),
        "weight6_convergent_relation_rank": len(convergent6.rref()[1]),
        "weight6_relation_rank_with_explicit_cancellation": len(matrix6.rref()[1]),
        "weight8_admissible_count": len(slots8),
        "weight8_relation_rank": len(matrix8.rref()[1]),
        "relation_witness": witnesses,
        "exact_witness_residual": {name: "0" for name in witnesses},
    }
    destination = Path(__file__).with_name("six-loop-angular-mzv.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key not in {"relation_witness", "J_weight6_word_vector", "Epi_weight6_word_vector"}}, indent=2))


if __name__ == "__main__":
    main()
