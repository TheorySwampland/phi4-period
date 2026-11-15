"""Exact gamma-shift simplification on a fixed total-parameter plane.

Uses Gamma(z+n)/Gamma(z) for integer n and factorization of affine linear
polynomials over Q. It is a sufficient identity screen, not a complete gamma
identity algorithm: reflection and multiplication formulae are not assumed.
"""

from collections import Counter
from fractions import Fraction
from functools import reduce
from math import factorial, gcd, lcm


def affine_argument(form, total_form, total):
    a, b, c = map(Fraction, form)
    u, v, w = map(Fraction, total_form)
    assert w
    return a-c*u/w, b-c*v/w, c*total/w


def primitive_factor(form):
    """Return rational multiplier and a canonical primitive affine factor."""
    denominator = lcm(*(value.denominator for value in form))
    integer = tuple(int(value*denominator) for value in form)
    common = reduce(gcd, (abs(value) for value in integer))
    assert common, 'identically zero recurrence factor'
    sign = 1 if next(value for value in integer if value) > 0 else -1
    primitive = tuple(sign*value//common for value in integer)
    return Fraction(sign*common, denominator), primitive


def normal_form(potential, total_form=(1, 1, 1), total=1):
    """Represent the quotient exactly after setting total_form·x=total."""
    total = Fraction(total)
    combined = Counter()
    for form, exponent in potential:
        combined[tuple(map(Fraction, form))] += exponent
    constant = Fraction(1)
    polynomial = Counter()
    gamma = Counter()
    for form, exponent in combined.items():
        if not exponent:
            continue
        u, v, shift = affine_argument(form, total_form, total)
        if u == v == 0 and shift.denominator == 1:
            if shift <= 0:
                raise ValueError('nonpositive constant gamma argument on the chosen plane')
            constant *= Fraction(factorial(int(shift)-1))**exponent
            continue
        integer_shift = shift.numerator // shift.denominator
        fractional_shift = shift-integer_shift
        base = (u, v, fractional_shift)
        gamma[base] += exponent
        factors = ((j, exponent) for j in range(integer_shift)) if integer_shift >= 0 else ((-j, -exponent) for j in range(1, 1-integer_shift))
        for j, power in factors:
            affine = (u, v, fractional_shift+j)
            multiplier, primitive = primitive_factor(affine)
            constant *= multiplier**power
            if primitive != (0, 0, 1):
                polynomial[primitive] += power
    gamma = {key: value for key, value in gamma.items() if value}
    polynomial = {key: value for key, value in polynomial.items() if value}
    return {
        'method': 'integer gamma shifts and exact affine-factor cancellation',
        'total_form': list(total_form), 'total': str(total),
        'rational_constant': str(constant),
        'gamma_factor': [[list(map(str, key)), value] for key, value in sorted(gamma.items())],
        'polynomial_factor': [[list(key), value] for key, value in sorted(polynomial.items())],
        'certified_one': not gamma and not polynomial and constant == 1,
        'fully_reduced_to_rational_function': not gamma,
    }
