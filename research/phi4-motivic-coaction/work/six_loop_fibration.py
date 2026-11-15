"""One-moving-letter endpoint fibration into binary x-HPLs and MZVs.

Default forms are omega_0=dq/q, omega_1=dq/(1-q), and
omega_a=dq/(q-1/x). The input is the binary suffix following omega_a.
Output keys are (x_word, constant_factors); constant_factors is a tuple of
admissible binary MZV words. Coefficients are fractions.Fraction.

Run this module's new algebra certificate with:
    uv run --no-project --with sympy==1.14.0 python <script>
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from six_loop_stokes import regularize


def _fraction(value):
    numerator, denominator = value.as_numer_denom()
    return Fraction(int(numerator), int(denominator))


def _validate(word):
    word = tuple(word)
    if any(letter not in (0, 1) for letter in word):
        raise ValueError("Only one moving letter at the first position followed by a binary suffix is supported")
    return word


def _clean(poly):
    return {key: coefficient for key, coefficient in poly.items() if coefficient}


def _prefix(poly, letter, coefficient=Fraction(1)):
    out = defaultdict(Fraction)
    for (word, constants), value in poly.items():
        out[((letter,) + word, constants)] += coefficient * value
    return out


def binary_endpoint(word):
    """Regularized H_word(1), retaining admissible binary MZV words."""
    word = _validate(word)
    return {target: _fraction(value) for target, value in regularize(word).items() if value}


@lru_cache(None)
def _fibrate_h_cached(suffix):
    if not suffix:
        return ((((1,), ()), Fraction(-1)),)
    tail = dict(_fibrate_h_cached(suffix[1:]))
    if suffix[0] == 0:
        out = _prefix(tail, 0, Fraction(-1))
        for constant, coefficient in binary_endpoint(suffix).items():
            constants = (constant,) if constant else ()
            out[((1,), constants)] -= coefficient
    else:
        out = _prefix(tail, 0)
        for key, value in _prefix(tail, 1).items():
            out[key] += value
    return tuple(sorted(_clean(out).items()))


def fibrate_moving_first(suffix, convention="H"):
    """Return the endpoint integral of omega_a followed by the suffix.

    convention='H': suffix letters use dq/q and dq/(1-q).
    convention='G': suffix letters use dq/q and dq/(q-1).
    The moving first letter is dq/(q-1/x) in both conventions.
    """
    suffix = _validate(suffix)
    if convention not in {"H", "G"}:
        raise ValueError("convention must be 'H' or 'G'")
    sign = -1 if convention == "G" and sum(suffix) % 2 else 1
    return {key: sign * value for key, value in _fibrate_h_cached(suffix)}


def regularized_at_one(poly):
    """Take the x=1 tangential endpoint after fibration.

    This operation deliberately does not substitute a=1 before q integration.
    Products of constant MZV words remain as separate tuple factors.
    """
    out = defaultdict(Fraction)
    for (word, constants), coefficient in poly.items():
        for constant, value in binary_endpoint(word).items():
            factors = constants + ((constant,) if constant else ())
            out[tuple(sorted(factors))] += coefficient * value
    return _clean(out)


def _derivative_form(poly):
    """Exact coefficient dictionary for d/dx in the omega_0,omega_1 basis."""
    out = defaultdict(Fraction)
    for (word, constants), coefficient in poly.items():
        if word:
            out[(word[0], word[1:], constants)] += coefficient
    return _clean(out)


def _expected_derivative(suffix):
    if not suffix:
        return {(1, (), ()): Fraction(-1)}
    out = defaultdict(Fraction)
    tail = fibrate_moving_first(suffix[1:])
    if suffix[0] == 0:
        for (word, constants), coefficient in tail.items():
            out[(0, word, constants)] -= coefficient
        for constant, coefficient in binary_endpoint(suffix).items():
            constants = (constant,) if constant else ()
            out[(1, (), constants)] -= coefficient
    else:
        for (word, constants), coefficient in tail.items():
            out[(0, word, constants)] += coefficient
            out[(1, word, constants)] += coefficient
    return _clean(out)


def _serialize(poly):
    return [
        {"x_word": list(word), "constant_factors": [list(factor) for factor in constants], "coefficient": str(value)}
        for (word, constants), value in sorted(poly.items())
    ]


def main():
    # These rational identities are the independent q-integration-by-parts step.
    import sympy as s
    x, q, rho = s.symbols("x q rho")
    rational_residual = {
        "moving_kernel_derivative": s.factor(s.diff(-x / (1 - x * q), x) + s.diff(q / (1 - x * q), q)),
        "one_suffix_partial_fraction": s.factor(q / ((1 - x * q) * (1 - q)) - (1 / (1 - q) - 1 / (1 - x * q)) / (1 - x)),
        "cutoff_coefficient": s.factor(1 / (1 - x) - rho / (1 - x * rho) - (1 - rho) / ((1 - x) * (1 - x * rho))),
    }
    assert all(value == 0 for value in rational_residual.values())
    explicit = {
        (): {((1,), ()): Fraction(-1)},
        (0,): {((0, 1), ()): Fraction(1)},
        (1,): {((0, 1), ()): Fraction(-1), ((1, 1), ()): Fraction(-1)},
        (0, 0): {((0, 0, 1), ()): Fraction(-1)},
        (0, 1): {((1,), ((0, 1),)): Fraction(-1), ((0, 0, 1), ()): Fraction(1), ((0, 1, 1), ()): Fraction(1)},
    }
    for suffix, expected in explicit.items():
        assert fibrate_moving_first(suffix) == expected
    count = 0
    max_terms = 0
    for length in range(9):
        for suffix in product((0, 1), repeat=length):
            poly = fibrate_moving_first(suffix)
            assert _derivative_form(poly) == _expected_derivative(suffix)
            assert all(word and word[-1] == 1 for word, _ in poly)
            assert all(len(word) + sum(map(len, constants)) == length + 1 for word, constants in poly)
            count += 1
            max_terms = max(max_terms, len(poly))
    collision = regularized_at_one(fibrate_moving_first((1,)))
    assert collision == {((0, 1),): Fraction(-1)}
    result = {
        "scope": "One moving first letter and arbitrary binary suffix; preserves full x-HPLs and MZV constants; no full graph or outer-endpoint gluing claim",
        "forms": {"0": "dq/q", "1": "dq/(1-q)", "a": "dq/(q-1/x)"},
        "rational_residual": {name: str(value) for name, value in rational_residual.items()},
        "suffixes_checked_through_length_8": count,
        "maximum_terms": max_terms,
        "examples": {"".join(map(str, suffix)) or "empty": _serialize(poly) for suffix, poly in explicit.items()},
        "collision_example": "Reg_{x=1} F_(1)(x) = -zeta(2); setting a=1 before q-regularization instead gives 0",
        "x0_constant": "0 for every suffix",
    }
    Path(__file__).with_name("six-loop-fibration.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "examples"}, indent=2))


if __name__ == "__main__":
    main()
