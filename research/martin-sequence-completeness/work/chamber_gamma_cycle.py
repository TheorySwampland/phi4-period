"""Exact formal Gamma cycles and fixed-core endpoint obstruction.

This computes no graph period or Martin prefix. It records the local star
counter, low integer-dimension Gamma recurrence, and a higher-degree
periodic-factor obstruction on one positive integer parameter direction.
"""

from collections import Counter
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp


WORK = Path(__file__).resolve().parent
R = (Fraction(1),)*3
A = (Fraction(1), Fraction(0), Fraction(0))
B = (Fraction(0), Fraction(1), Fraction(0))


def scale(value, form):
    return tuple(value*x for x in form)


def add(*forms):
    return tuple(map(sum, zip(*forms)))


def minus(first, second):
    return add(first, scale(-1, second))


def selected(kind, parameter):
    if kind == 'integer_chamber':
        return [(scale(2, parameter), 1), (minus(scale(12, parameter), scale(3, R)), 1),
                (scale(3, parameter), -1), (minus(scale(4, parameter), R), -1)]
    return [(parameter, 1), (scale(Fraction(1, 3), add(parameter, R)), 1),
            (scale(Fraction(1, 2), parameter), -1), (scale(Fraction(1, 2), add(parameter, R)), -1)]


def cycle_counter(kind):
    counter = Counter()
    word = []
    for parameter, orientation in ((A, 1), (B, -1)):
        for f, exponent in selected(kind, parameter):
            exponent *= orientation
            triangle = (f, minus(R, f), R)
            star = (R, add(R, f), minus(scale(2, R), f))
            for form in triangle:
                counter[form] += exponent
            for form in star:
                counter[form] -= exponent
            word.append({'kind': 'triangle_to_star' if exponent == 1 else 'star_to_triangle',
                         'triangle_form': [[str(x) for x in form] for form in triangle],
                         'star_form': [[str(x) for x in form] for form in star]})
    counter = {form: exponent for form, exponent in counter.items() if exponent}
    assert all(counter.get(minus(scale(2, R), form), 0) == -exponent for form, exponent in counter.items())
    assert sum(counter.values()) == 0
    assert all(sum(exponent*form[j] for form, exponent in counter.items()) == 0 for j in range(3))
    return counter, word


def denominator(total, value):
    return sp.prod(value+j for j in range(total))*sp.prod(total-value+j for j in range(total))


def q_value(kind, total, x):
    if kind == 'integer_chamber':
        return sp.factor(denominator(total, 3*x)*denominator(total, 4*x-total)
                         / (denominator(total, 2*x)*denominator(total, 12*x-3*total)))
    return sp.factor(denominator(total, x/2)*denominator(total, (x+total)/2)
                     / (denominator(total, x)*denominator(total, (x+total)/3)))


def main():
    x = sp.symbols('x')
    result = {'purpose': 'Formal physical-unit Gamma cycles with exact fixed-core endpoint obstructions',
              'coordinate': ['a', 'b', 'c'], 'r': 'a+b+c',
              'kappa_convention': 'kappa_r(L)=Gamma(L)/Gamma(2r-L)',
              'case': []}
    counters = {}
    for kind, expected, a, b in (
        ('integer_chamber', sp.Rational(1, 4), sp.Rational(3, 5), sp.Rational(5, 8)),
        ('rational_full_cone', sp.Rational(9, 16), sp.Rational(1, 2), sp.Rational(1)),
    ):
        counter, word = cycle_counter(kind)
        counters[kind] = counter
        first = q_value(kind, 1, x)
        second = q_value(kind, 2, x)
        assert first == expected
        sample = sp.factor(second.subs(x, a)/second.subs(x, b))
        assert sample != 1
        if kind == 'rational_full_cone':
            assert all(min(form) >= 0 and max(form) <= 2 and any(form) for form in counter)
        item = {'kind': kind, 'complement_antisymmetry': True, 'net_gamma_count': 0,
                'net_argument_sum': ['0', '0', '0'], 'net_vertex_charge': 0,
                'star_word': word,
                'gamma_counter': [{'form': [str(x) for x in form], 'exponent': exponent}
                                  for form, exponent in sorted(counter.items())],
                'Q_at_r1': str(first), 'F_at_r1': '1', 'Q_at_r2_factorized': str(second),
                'r2_example': {'a': str(a), 'b': str(b), 'c': str(2-a-b), 'F': str(sample)}}
        if kind == 'integer_chamber':
            pole = sp.Rational(5, 12)
            fixed_b = sp.Rational(3, 5)
            residue = sp.factor(sp.residue(second, x, pole)/second.subs(x, fixed_b))
            assert residue != 0
            item['positive_simplex_pole'] = {'r': 2, 'a': str(pole), 'b': str(fixed_b),
                                             'c': str(2-pole-fixed_b),
                                             'Q_residue_in_a': str(sp.residue(second, x, pole)),
                                             'F_residue_in_a': str(residue)}
        result['case'].append(item)

    direction = (1, 2, 1)
    r0 = sum(direction)
    h = 2*r0
    scalar = Counter()
    for form, exponent in counters['rational_full_cone'].items():
        value = sum(coefficient*coordinate for coefficient, coordinate in zip(form, direction))
        scalar[value] += exponent
    scalar = {value: exponent for value, exponent in scalar.items() if exponent}
    lower = {value: exponent for value, exponent in scalar.items() if value < r0}
    assert all(scalar.get(h-value, 0) == -exponent for value, exponent in lower.items())

    def periodic(index):
        odd = sum(exponent for value, exponent in lower.items() if (value*index).denominator != 1)
        out = Fraction(-1 if odd % 2 else 1)
        for value, exponent in lower.items():
            if (value*index).denominator == 1:
                out *= ((h-value)/value)**exponent
        return out

    table = {str(index): str(periodic(index)) for index in range(1, 7)}
    quotient = periodic(6)/periodic(1)
    assert quotient == Fraction(323, 6435)
    result['even_degree_periodic_obstruction'] = {
        'parameter_direction': direction, 'r_along_ray': '4t', 'completed_degree': '16', 'half_degree_h': h,
        'lower_complementary_counter': [[str(value), exponent] for value, exponent in sorted(lower.items())],
        'period': 6, 'C_at_positive_integer': table,
        'C6_over_C1': str(quotient), 'periodic_factor_is_nonconstant': True,
        'required_endpoint_condition': 'C(m) has a positive limit, hence must be constant; it need not equal one',
    }
    (WORK/'chamber-gamma-cycle.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'physical_F': [case['F_at_r1'] for case in result['case']],
                      'r2_F_examples': [case['r2_example']['F'] for case in result['case']],
                      'integer_cycle_pole': result['case'][0]['positive_simplex_pole'],
                      'rational_cycle_periodic_ratio': str(quotient)}, indent=2))


if __name__ == '__main__':
    main()
