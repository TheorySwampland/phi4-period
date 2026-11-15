"""Exact rational integration of binary HPLs with full endpoint jets.

Public input: {(word, tuple_of_constant_MZV_words): rational_function_in_x}.
Output: {admissible_binary_MZV_word: Fraction}; the empty word is the unit.
Every individual integral is the constant term for the common endpoint cutoff.
Use endpoint_divergences() to inspect convergence of the complete combination.

Run: uv run --no-project --with sympy==1.14.0 python <script>
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
import argparse
import hashlib
import json

import sympy as s
from six_loop_stokes import shuffle, regularize

x = s.Symbol("x")
_t = s.Symbol("_endpoint_t")


def tidy(poly):
    return {key: value for key, value in poly.items() if value}


def add_into(target, source, scale=Q(1)):
    for key, value in source.items():
        target[key] += scale * value


@lru_cache(None)
def Z(word):
    return {key: Q(value) for key, value in regularize(tuple(word)).items() if value}


@lru_cache(None)
def zero_series(word, order):
    """H_word(t) through t**order; keys are (t power, log(t) power)."""
    word = tuple(word)
    if order < 0:
        return {}
    if not word:
        return {(0, 0): Q(1)}
    head, tail = word[0], word[1:]
    if head not in (0, 1):
        raise ValueError("Only binary HPL words are supported")
    out = defaultdict(Q)
    if head == 0:
        for (power, log_power), coefficient in zero_series(tail, order).items():
            if power == 0:
                out[(0, log_power + 1)] += coefficient / (log_power + 1)
            else:
                for j in range(log_power + 1):
                    factor = Q((-1)**j * factorial(log_power), factorial(log_power - j) * power**(j + 1))
                    out[(power, log_power - j)] += coefficient * factor
    else:
        for (power, log_power), coefficient in zero_series(tail, order - 1).items():
            for new_power in range(power + 1, order + 1):
                for j in range(log_power + 1):
                    factor = Q((-1)**j * factorial(log_power), factorial(log_power - j) * new_power**(j + 1))
                    out[(new_power, log_power - j)] += coefficient * factor
    return tidy(out)


@lru_cache(None)
def endpoint_series(word, endpoint, order):
    """Taylor-log jet with coefficients that are rational MZV word vectors."""
    word = tuple(word)
    if endpoint == 0:
        return {key: {(): coefficient} for key, coefficient in zero_series(word, order).items()}
    if endpoint != 1:
        raise ValueError("Endpoint must be 0 or 1")
    out = defaultdict(lambda: defaultdict(Q))
    # Path composition and reversal, including the regularized suffix constant.
    for k in range(len(word) + 1):
        prefix = tuple(1 - letter for letter in word[:k])
        constants = Z(word[k:])
        if not constants:
            continue
        for key, coefficient in zero_series(prefix, order).items():
            add_into(out[key], constants, (-1)**k * coefficient)
    return {key: tidy(value) for key, value in out.items() if tidy(value)}


@lru_cache(None)
def rational_series(rational, endpoint, max_power, variable=x):
    """All Laurent coefficients through max_power, exactly over Q."""
    rational = s.cancel(rational)
    if not rational:
        return {}
    coordinate = _t if endpoint == 0 else 1 - _t
    numerator, denominator = s.fraction(s.cancel(rational.subs(variable, coordinate)))
    pn = s.Poly(numerator, _t, domain=s.QQ)
    pd = s.Poly(denominator, _t, domain=s.QQ)
    nc = {power[0]: Q(value) for power, value in pn.terms()}
    dc = {power[0]: Q(value) for power, value in pd.terms()}
    nv, dv = min(nc), min(dc)
    valuation = nv - dv
    if valuation > max_power:
        return {}
    nc = {key - nv: value for key, value in nc.items()}
    dc = {key - dv: value for key, value in dc.items()}
    coefficients = []
    for k in range(max_power - valuation + 1):
        correction = sum(dc.get(j, Q(0)) * coefficients[k - j] for j in range(1, min(k, max(dc)) + 1))
        coefficients.append((nc.get(k, Q(0)) - correction) / dc[0])
    return {valuation + k: coefficient for k, coefficient in enumerate(coefficients) if coefficient}


@lru_cache(None)
def endpoint_product_constant(rational, word, endpoint, variable=x):
    """CT of rational(x)*H_word(x), retaining pole times positive-order jets."""
    coefficients = rational_series(s.cancel(rational), endpoint, 0, variable)
    if not coefficients:
        return {}
    order = max(-power for power in coefficients)
    jet = endpoint_series(tuple(word), endpoint, order)
    out = defaultdict(Q)
    for power, coefficient in coefficients.items():
        add_into(out, jet.get((-power, 0), {}), coefficient)
    return tidy(out)


@lru_cache(None)
def rational_parts(rational, variable=x):
    """Polynomial plus partial fractions c/x**k and c/(1-x)**k."""
    rational = s.cancel(rational)
    poles = []
    remainder = rational
    for endpoint in (0, 1):
        for power, coefficient in rational_series(rational, endpoint, -1, variable).items():
            k = -power
            poles.append((endpoint, k, coefficient))
            denominator = variable**k if endpoint == 0 else (1 - variable)**k
            remainder -= s.Rational(coefficient.numerator, coefficient.denominator) / denominator
    remainder = s.cancel(remainder)
    try:
        polynomial = s.Poly(remainder, variable, domain=s.QQ)
    except s.PolynomialError as exc:
        raise ValueError("Rational coefficient has poles other than 0 and 1") from exc
    polynomial_terms = tuple((power[0], Q(coefficient)) for power, coefficient in polynomial.terms() if coefficient)
    return tuple(poles), polynomial_terms


@lru_cache(None)
def integrate_word(rational, word, variable=x):
    """Regularized integral of one rational coefficient times one HPL."""
    rational, word = s.cancel(rational), tuple(word)
    if not rational:
        return {}
    poles, polynomial = rational_parts(rational, variable)
    out = defaultdict(Q)

    def rational_primitive(primitive):
        add_into(out, endpoint_product_constant(primitive, word, 1, variable))
        add_into(out, endpoint_product_constant(primitive, word, 0, variable), Q(-1))
        if word:
            kernel = 1 / variable if word[0] == 0 else 1 / (1 - variable)
            add_into(out, integrate_word(s.cancel(-primitive * kernel), word[1:], variable))

    for endpoint, k, coefficient in poles:
        if k == 1:
            add_into(out, Z((endpoint,) + word), coefficient)
        else:
            c = s.Rational(coefficient.numerator, coefficient.denominator)
            primitive = c * variable**(1 - k) / (1 - k) if endpoint == 0 else c * (1 - variable)**(1 - k) / (k - 1)
            rational_primitive(primitive)
    for degree, coefficient in polynomial:
        c = s.Rational(coefficient.numerator, coefficient.denominator)
        rational_primitive(c * variable**(degree + 1) / (degree + 1))
    return tidy(out)


@lru_cache(None)
def constant_product(factors):
    factors = tuple(factor for factor in factors if factor)
    out = {(): Q(1)}
    for factor in factors:
        if factor[0] != 0 or factor[-1] != 1:
            raise ValueError("Constant factors must be admissible binary MZV words")
        next_value = defaultdict(Q)
        for current, coefficient in out.items():
            for combined, multiplicity in shuffle(current, factor).items():
                next_value[combined] += coefficient * Q(multiplicity)
        out = tidy(next_value)
    return out


def multiply_factors(poly, factors):
    out = defaultdict(Q)
    for word, coefficient in poly.items():
        add_into(out, constant_product(tuple(sorted((word,) + tuple(factors)))), coefficient)
    return tidy(out)


def integrate_terms(terms, *, x=x):
    """Input {(word, constant_factors): rational}; output a rational MZV vector."""
    out = defaultdict(Q)
    for (word, factors), rational in terms.items():
        add_into(out, multiply_factors(integrate_word(s.cancel(rational), tuple(word), x), tuple(factors)))
    return tidy(out)


def endpoint_divergences(terms, *, x=x, certificate=False):
    """Coefficients of t**n log(t)**k with n<0 in the full integrand.

    Coefficients are unreduced MZV vectors. Nonzero vectors can still vanish by
    motivic MZV relations; a separate finite relation witness may be necessary.
    """
    results = {}
    trace = {}
    for endpoint in (0, 1):
        out = defaultdict(lambda: defaultdict(Q))
        positive = defaultdict(lambda: defaultdict(Q))
        negative = defaultdict(lambda: defaultdict(Q))
        pole_term_count = max_pole = max_jet = scalar_contribution_count = 0
        for (word, factors), rational in terms.items():
            coefficients = rational_series(s.cancel(rational), endpoint, -1, x)
            if not coefficients:
                continue
            pole_term_count += 1
            order = -min(coefficients) - 1
            max_pole = max(max_pole, order + 1)
            max_jet = max(max_jet, order)
            jet = endpoint_series(tuple(word), endpoint, order)
            for power, coefficient in coefficients.items():
                for (n, log_power), constants in jet.items():
                    if power + n < 0:
                        sector = (power + n, log_power)
                        values = multiply_factors(constants, tuple(factors))
                        add_into(out[sector], values, coefficient)
                        if certificate:
                            for mzv_word, value in values.items():
                                contribution = coefficient * value
                                if contribution:
                                    scalar_contribution_count += 1
                                    (positive if contribution > 0 else negative)[sector][mzv_word] += abs(contribution)
        results[endpoint] = {key: tidy(value) for key, value in out.items() if tidy(value)}
        if certificate:
            witness = []
            for sector in sorted(set(positive) | set(negative)):
                p, n = tidy(positive[sector]), tidy(negative[sector])
                witness.append({"power": sector[0], "log_power": sector[1],
                                "positive": word_vector(p), "negative": word_vector(n),
                                "literal_word_cancellation": p == n})
            trace[endpoint] = {"rational_pole_term_count": pole_term_count,
                               "maximum_rational_pole_order": max_pole,
                               "maximum_required_HPL_jet_order": max_jet,
                               "nonzero_scalar_word_contribution_count": scalar_contribution_count,
                               "cancellation_witness": witness}
    return (results, trace) if certificate else results


def read_terms(path, *, x=x):
    data = json.loads(Path(path).read_text())
    terms = {}
    for row in data["q_integral"]:
        key = (tuple(row["word"]), tuple(tuple(word) for word in row["constant_factors"]))
        terms[key] = s.cancel(terms.get(key, 0) + s.sympify(row["coefficient"], locals={"x": x}))
    return terms


def word_vector(poly):
    return [{"word": list(word), "coefficient": str(coefficient)} for word, coefficient in sorted(poly.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--integrate", action="store_true", help="Also run the reusable outer integration API; the default only computes endpoint jets.")
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("six-loop-square-bulk.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("six-loop-binary-integral.json"))
    args = parser.parse_args()
    checks = {
        "pole_times_vanishing_log_at_one": endpoint_product_constant(1 / (1 - x), (0,), 1) == {(): Q(-1)},
        "pole_times_vanishing_word_at_zero": endpoint_product_constant(1 / x, (1,), 0) == {(): Q(1)},
        "second_jet_at_one": endpoint_product_constant(1 / (1 - x)**2, (1, 0), 1) == {(): Q(1, 4)},
        "convergent_double_pole": integrate_word(1 / (1 - x)**2, (0, 0)) == {(0, 1): Q(1)},
        "finite_double_pole_log": integrate_word(1 / (1 - x)**2, (0,)) == {(): Q(-1)},
        "simple_pole_prefix": integrate_word(1 / x, (0, 1)) == {(0, 0, 1): Q(1)},
    }
    assert all(checks.values()), checks
    path = args.input
    actual = read_terms(path)
    divergence, trace = endpoint_divergences(actual, certificate=True)
    result = {
        "scope": "Exact regularized binary HPL integration with complete finite endpoint jets; no expected bulk value supplied",
        "check": checks,
        "input_term_count": len(actual),
        "input_file": path.name,
        "input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "q_integral_sha256": hashlib.sha256(json.dumps(json.loads(path.read_text())["q_integral"], sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "endpoint_unreduced_divergence": {
            str(endpoint): [{"power": n, "log_power": k, "MZV_vector": word_vector(poly)} for (n, k), poly in sorted(values.items())]
            for endpoint, values in divergence.items()
        },
        "endpoint_certificate": trace,
    }
    if args.integrate:
        integral = integrate_terms(actual)
        result["MZV_word_count"] = len(integral)
        result["MZV_vector"] = word_vector(integral)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key not in {"MZV_vector", "endpoint_unreduced_divergence", "endpoint_certificate"}}, indent=2))
    print("Endpoint unresolved sectors:", {endpoint: list(values) for endpoint, values in divergence.items()})
    print("Endpoint coverage:", {endpoint: {key: value for key, value in evidence.items() if key != "cancellation_witness"} for endpoint, evidence in trace.items()})


if __name__ == "__main__":
    main()
