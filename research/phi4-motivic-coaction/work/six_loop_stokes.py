"""Exact radial-current obstruction and MZV endpoint reduction.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
All reductions use finite shuffle, stuffle and duality identities.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

import sympy as s


@lru_cache(None)
def shuffle(a, b):
    if not a:
        return {b: s.Integer(1)}
    if not b:
        return {a: s.Integer(1)}
    out = defaultdict(lambda: s.Integer(0))
    for word, coefficient in shuffle(a[1:], b).items():
        out[(a[0],) + word] += coefficient
    for word, coefficient in shuffle(a, b[1:]).items():
        out[(b[0],) + word] += coefficient
    return dict(out)


def word(index):
    return tuple(letter for n in index for letter in (0,) * (n - 1) + (1,))


def index(word_value):
    result = []
    current = 1
    for letter in word_value:
        if letter == 0:
            current += 1
        else:
            result.append(current)
            current = 1
    assert current == 1
    return tuple(result)


@lru_cache(None)
def regularize(w):
    if not w:
        return {(): s.Integer(1)}
    if len(set(w)) == 1:
        return {}
    if w[0] == 0 and w[-1] == 1:
        return {w: s.Integer(1)}
    products = shuffle(w[:-1], (0,)) if w[-1] == 0 else shuffle((1,), w[1:])
    multiplicity = products[w]
    out = defaultdict(lambda: s.Integer(0))
    for other, coefficient in products.items():
        if other == w:
            continue
        for reduced, weight in regularize(other).items():
            out[reduced] -= coefficient * weight / multiplicity
    return {k: s.expand(v) for k, v in out.items() if v}


@lru_cache(None)
def stuffle(a, b):
    if not a:
        return {b: s.Integer(1)}
    if not b:
        return {a: s.Integer(1)}
    out = defaultdict(lambda: s.Integer(0))
    for tail, coefficient in stuffle(a[1:], b).items():
        out[(a[0],) + tail] += coefficient
    for tail, coefficient in stuffle(a, b[1:]).items():
        out[(b[0],) + tail] += coefficient
    for tail, coefficient in stuffle(a[1:], b[1:]).items():
        out[(a[0] + b[0],) + tail] += coefficient
    return dict(out)


def compositions(n):
    if n == 0:
        yield ()
    for first in range(1, n + 1):
        for tail in compositions(n - first):
            yield (first,) + tail


def admissible(n):
    return [entry for entry in compositions(n) if entry[0] >= 2]


def add(*polynomials):
    out = defaultdict(lambda: s.Integer(0))
    for poly in polynomials:
        for key, coefficient in poly.items():
            out[key] += coefficient
    return {k: s.expand(v) for k, v in out.items() if v}


def scale(poly, coefficient):
    return {k: s.Rational(coefficient) * v for k, v in poly.items() if coefficient * v}


def multiply(a, b):
    out = defaultdict(lambda: s.Integer(0))
    for (wa, ca), va in a.items():
        for (wb, cb), vb in b.items():
            for wc, coefficient in shuffle(wa, wb).items():
                out[(wc, tuple(sorted(ca + cb)))] += coefficient * va * vb
    return dict(out)


def function(n):
    return {(word((n,)), ()): s.Integer(1)}


def constant(n):
    return {((), (n,)): s.Integer(1)}


def integrate_endpoint(poly):
    out = defaultdict(lambda: s.Integer(0))
    for (w, constants), coefficient in poly.items():
        reduced = regularize((1,) + w)
        for n in constants:
            next_reduced = defaultdict(lambda: s.Integer(0))
            for current, current_coefficient in reduced.items():
                for combined, shuffle_coefficient in shuffle(current, word((n,))).items():
                    for target, reg_coefficient in regularize(combined).items():
                        next_reduced[target] += current_coefficient * shuffle_coefficient * reg_coefficient
            reduced = dict(next_reduced)
        for target, weight in reduced.items():
            out[index(target)] -= coefficient * weight
    return {k: s.expand(v) for k, v in out.items() if v}


def vector(values, slots):
    return s.Matrix([[values.get(k, 0) for k in slots]])


def reg_words(values):
    out = defaultdict(lambda: s.Integer(0))
    for w, coefficient in values.items():
        for target, weight in regularize(w).items():
            out[index(target)] += coefficient * weight
    return dict(out)


def main():
    l, b, p, A, C, R = s.symbols("l b p A C R")
    target = -2 * A**3 + 2 * p * b**2 * A + 16 * R * A * C - (l**2 - b**2) * R * (A**2 - p * b**2)
    forced = 16 * A**2 * C / l - s.Rational(2, 3) * (l**2 - b**2) * A**3 / l + 2 * p * b**2 * (l**2 - b**2) * A / l
    derivative = s.diff(forced, l) + s.diff(forced, A) * l * R / 2 - s.diff(forced, C) * l * A / 4
    residual = s.expand(derivative - target)
    assert s.expand(residual).coeff(R) == 0
    obstruction = s.Poly(residual, A, C).coeff_monomial(A**2 * C)
    assert obstruction == -16 / l**2

    log = {((0,), ()): s.Integer(1)}
    log2 = multiply(log, log)
    C0 = add(scale(function(4), 6), scale(multiply(log, function(3)), -3), scale(multiply(log2, function(2)), s.Rational(1, 2)), scale(multiply(log, constant(3)), 3), scale(multiply(log2, constant(2)), s.Rational(-1, 2)), scale(constant(4), -6))
    difference = add(function(2), scale(constant(2), -1))
    H = add(scale(multiply(difference, difference), 4), scale(multiply(constant(2), log2), -2))
    DC = add(scale(function(3), 3), scale(multiply(log, function(2)), -2), scale(multiply(log2, function(1)), s.Rational(1, 2)), scale(constant(3), 3), scale(multiply(constant(2), log), -1))
    DH = add(scale(multiply(difference, function(1)), 8), scale(multiply(constant(2), log), -4))
    integrand = add(multiply(DC, H), multiply(C0, DH))
    endpoint = integrate_endpoint(integrand)
    slots = admissible(8)
    relation_rows = []
    relation_labels = []
    for weight in range(2, 7):
        for a, bb in product(admissible(weight), admissible(8 - weight)):
            sh = reg_words(shuffle(word(a), word(bb)))
            st = reg_words({word(k): v for k, v in stuffle(a, bb).items()})
            relation_rows.append(vector(add(sh, scale(st, -1)), slots))
            relation_labels.append({"kind": "convergent_double_shuffle", "left": list(a), "right": list(bb)})
    for a in slots:
        dual = index(tuple(1 - letter for letter in reversed(word(a))))
        relation_rows.append(vector(add({a: s.Integer(1)}, {dual: s.Integer(-1)}), slots))
        relation_labels.append({"kind": "duality", "index": list(a), "dual": list(dual)})
    relations = s.Matrix.vstack(*relation_rows)
    reduced, pivots = relations.rref()
    nonzero_rows = reduced[: len(pivots), :]

    def normal(row):
        result = row.copy()
        for i, pivot in enumerate(pivots):
            result -= result[pivot] * nonzero_rows[i, :]
        return result

    E = vector(endpoint, slots)
    z53 = vector({(5, 3): 1}, slots)
    z8 = vector({(8,): 1}, slots)
    z35 = vector(reg_words(shuffle(word((3,)), word((5,)))), slots)
    full233 = defaultdict(lambda: s.Integer(0))
    for w33, c33 in shuffle(word((3,)), word((3,))).items():
        for combined, coefficient in shuffle(word((2,)), w33).items():
            full233[combined] += c33 * coefficient
    z233 = vector(reg_words(full233), slots)
    basis = [z53, z8, z35, z233]
    free = [i for i in range(len(slots)) if i not in pivots]
    normal_basis = s.Matrix([[normal(row)[i] for row in basis] for i in free])
    normal_E = s.Matrix([normal(E)[i] for i in free])
    solution = s.linsolve((normal_basis, normal_E))
    coefficients = tuple(next(iter(solution)))
    assert all(coefficient.is_Rational for coefficient in coefficients)
    remainder = E.copy()
    for coefficient, row in zip(coefficients, basis):
        remainder -= coefficient * row
    assert normal(remainder) == s.zeros(1, len(slots))
    witness, parameters = relations.T.gauss_jordan_solve(remainder.T)
    witness = witness.subs({parameter: 0 for parameter in parameters})
    assert relations.T * witness == remainder.T
    witness_rows = [dict(label, coefficient=str(coefficient)) for label, coefficient in zip(relation_labels, witness) if coefficient]
    result = {
        "scope": "Exact formal radial ansatz obstruction and finite MZV reduction of the local endpoint period; no six-loop zero proof",
        "radial_forced_current": str(forced),
        "radial_residual": str(s.factor(residual)),
        "uncancellable_A2C_coefficient": str(obstruction),
        "endpoint_MZV_word_count": len(endpoint),
        "endpoint_MZV": {",".join(map(str, k)): str(v) for k, v in sorted(endpoint.items())},
        "admissible_weight8_count": len(slots),
        "convergent_double_shuffle_duality_relation_rank": len(pivots),
        "basis": ["zeta(5,3)", "zeta(8)", "zeta(3)*zeta(5)", "zeta(2)*zeta(3)^2"],
        "basis_solution": str(solution),
        "basis_coefficient": list(map(str, coefficients)),
        "exact_quotient_residual": "0",
        "relation_witness": witness_rows,
        "exact_witness_residual": "0",
    }
    Path(__file__).with_name("six-loop-contour-stokes.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in {"endpoint_MZV", "relation_witness"}}, indent=2))


if __name__ == "__main__":
    main()
