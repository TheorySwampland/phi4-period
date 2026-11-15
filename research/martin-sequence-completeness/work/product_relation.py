"""Exact multiplicative relations visible in the ordinary MZV f-alphabet.

Run with:
    uv run --with sympy research/martin-sequence-completeness/work/product_relation.py

The polynomial representation uses the shuffle algebra on odd letters and a
central variable p = Pi**2.  It proves identities in that formal algebra only;
its injectivity into numerical periods is not assumed.
"""

from __future__ import annotations

import ast
import argparse
from collections import Counter, defaultdict
from functools import cache
from fractions import Fraction
from hashlib import sha256
import json
import gzip
from math import prod
from pathlib import Path
import re
import sys

import sympy as sp

from screen_period_product import split_fields


WORK = Path(__file__).resolve().parent
SOURCE = WORK / "source" / "periods-1603.04289v2.txt"
WORD_ATOM = re.compile(r"\bf\[([0-9,]+)\]")
PI = sp.Symbol("Pi")
P = sp.Symbol("p")
GENERATORS: dict[tuple[int, ...], sp.Symbol] = {}


def source_bytes():
    value = SOURCE.read_bytes()
    return gzip.decompress(value) if SOURCE.suffix == ".gz" else value


def lyndon_factorization(word):
    """Chen--Fox--Lyndon factorization, in nonincreasing lexicographic order."""
    word = tuple(word)
    result = []
    i = 0
    while i < len(word):
        j = i + 1
        k = i
        while j < len(word) and word[k] <= word[j]:
            k = i if word[k] < word[j] else k + 1
            j += 1
        length = j - k
        while i <= k:
            result.append(word[i : i + length])
            i += length
    return tuple(result)


@cache
def shuffle(left, right):
    """Return a tuple of (word, multiplicity) for two ordinary words."""
    if not left:
        return ((right, 1),)
    if not right:
        return ((left, 1),)
    result = Counter()
    for tail, coefficient in shuffle(left[1:], right):
        result[(left[0],) + tail] += coefficient
    for tail, coefficient in shuffle(left, right[1:]):
        result[(right[0],) + tail] += coefficient
    return tuple(sorted(result.items()))


def shuffle_product(factors):
    result = {(): 1}
    for factor in factors:
        new = Counter()
        for word, coefficient in result.items():
            for target, multiplicity in shuffle(word, factor):
                new[target] += coefficient * multiplicity
        result = dict(new)
    return result


@cache
def word_polynomial(word):
    if not word:
        return sp.Integer(1)
    factors = lyndon_factorization(word)
    if len(factors) == 1:
        return GENERATORS.setdefault(
            word, sp.Symbol("L_" + "_".join(map(str, word)))
        )
    expansion = shuffle_product(factors)
    leading = expansion.pop(word)
    assert all(other < word for other in expansion)
    numerator = prod(word_polynomial(factor) for factor in factors)
    numerator -= sum(
        coefficient * word_polynomial(other)
        for other, coefficient in expansion.items()
    )
    return sp.expand(numerator / leading)


def arithmetic(node, atoms):
    """Parse only rational arithmetic and the already identified atoms."""
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return sp.Integer(node.value)
    if isinstance(node, ast.Name) and node.id in atoms:
        return atoms[node.id]
    if isinstance(node, ast.UnaryOp):
        value = arithmetic(node.operand, atoms)
        if isinstance(node.op, ast.UAdd):
            return value
        if isinstance(node.op, ast.USub):
            return -value
    if isinstance(node, ast.BinOp):
        left, right = arithmetic(node.left, atoms), arithmetic(node.right, atoms)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        if isinstance(node.op, ast.Pow) and right.is_Integer and right >= 0:
            return left**right
        if isinstance(node.op, ast.Pow) and left == 3 and right == sp.Rational(1, 2):
            return sp.sqrt(3)
    raise ValueError(ast.dump(node))


def expression_polynomial(text, even_pi=True):
    atoms = {"Pi": PI, "I": sp.I}

    def replace(match):
        name = "a" + str(len(atoms))
        word = tuple(map(int, match[1].split(",")))
        assert all(letter >= 3 and letter % 2 for letter in word)
        atoms[name] = word_polynomial(word)
        return name

    code = WORD_ATOM.sub(replace, text).replace("^", "**")
    value = sp.expand(arithmetic(ast.parse(code, mode="eval").body, atoms))
    if not even_pi:
        return value
    pi_polynomial = sp.Poly(value, PI)
    if any(exponents[0] % 2 for exponents, _ in pi_polynomial.terms()):
        raise ValueError("Odd power of Pi in ordinary MZV expression")
    return sp.expand(
        sum(coefficient * P ** (exponents[0] // 2)
            for exponents, coefficient in pi_polynomial.terms())
    )


def factor_signature(polynomial):
    variables = sorted(polynomial.free_symbols, key=str)
    if not variables:
        return sp.Rational(polynomial), ()
    coefficient, factors = sp.factor_list(polynomial, *variables)
    normalized = []
    coefficient = sp.Rational(coefficient)
    for factor, exponent in factors:
        primitive = sp.Poly(factor, *variables, domain=sp.QQ)
        scale = primitive.LC()
        monic = sp.expand(factor / scale)
        coefficient *= scale**exponent
        normalized.append((sp.sstr(monic), int(exponent)))
    return coefficient, tuple(sorted(normalized))


def ramified_extension(kind="alternating", output_prefix="product-relation"):
    """Use only ramified Lyndon coefficients; no choice of MZV embedding."""
    raw = source_bytes()
    function = "f2" if kind == "alternating" else (
        "f6e" if b"f6e[" in raw else "f6"
    )
    has_ramification = (
        (lambda word: 1 in word) if kind == "alternating"
        else (lambda word: any(letter % 2 == 0 for letter in word))
    )
    expressions = defaultdict(list)
    for match in re.finditer(r"Period\[(\d+),(\d+)\]:=\[(.*?)\]:", raw.decode(), re.S):
        fields = split_fields(match[3])
        if function + "[" in fields[1]:
            expressions[fields[1]].append(tuple(map(int, match.group(1, 2))))
    items = []
    ramified_parts = []
    original = {}
    for text, labels in expressions.items():
        original[labels[0]] = text
        atoms = {"Pi": PI, "I": sp.I}

        def replace_alternating(match):
            name = "a" + str(len(atoms))
            word = tuple(map(int, match[1].split(",")))
            if kind == "alternating":
                assert all(letter >= 1 and letter % 2 for letter in word)
            else:
                assert all(letter >= 2 for letter in word)
            atoms[name] = word_polynomial(word)
            return name

        # Ordinary-MZV terms lie in the unramified subalgebra and hence do not
        # affect the coefficients of Lyndon words containing the letter 1.
        for term in re.split(r"(?=[+-])", text):
            assert not (function + "[" in term and WORD_ATOM.search(term))
        code = re.sub(r"\b" + function + r"\[([0-9,]+)\]", replace_alternating, text)
        code = WORD_ATOM.sub("0", code).replace("^", "**")
        polynomial = sp.expand(arithmetic(ast.parse(code, mode="eval").body, atoms))
        ramified = {generator for word, generator in GENERATORS.items()
                    if has_ramification(word)}
        used = sorted(polynomial.free_symbols & ramified, key=str)
        assert used
        ramification_polynomial = sp.Poly(polynomial, *used)
        projection = sp.expand(polynomial - polynomial.subs({var: 0 for var in used}))
        constant_coefficients = {
            str(var): str(sp.diff(projection, var))
            for var in used if sp.diff(projection, var).is_number
            and sp.diff(projection, var) != 0
        }
        ramified_parts.append(projection)
        items.append({
            "representative": labels[0],
            "label": labels,
            "ramified_lyndon_projection": sp.sstr(projection),
            "ramified_total_degree": ramification_polynomial.total_degree(),
            "nonzero_constant_linear_coefficient": constant_coefficients,
        })
    variables = sorted(set().union(*(value.free_symbols for value in ramified_parts)), key=str)
    monic = [sp.Poly(value, *variables).monic().as_expr() for value in ramified_parts]
    proportional = defaultdict(list)
    projection_by_label = {}
    for item, value in zip(items, monic):
        proportional[sp.sstr(value)].append(item["representative"])
    for item, value in zip(items, ramified_parts):
        projection_by_label[item["representative"]] = value
    separations = []
    for labels in proportional.values():
        for first_index, first in enumerate(labels):
            for second in labels[first_index + 1 :]:
                a, b = projection_by_label[first], projection_by_label[second]
                coefficient = sp.simplify(sp.Poly(a, *variables).LC()
                                          / sp.Poly(b, *variables).LC())
                assert sp.expand(a - coefficient * b) == 0
                first_tail = expression_polynomial(
                    re.sub(r"\b" + function + r"\[[0-9,]+\]", "0", original[first]),
                    even_pi=False,
                )
                second_tail = expression_polynomial(
                    re.sub(r"\b" + function + r"\[[0-9,]+\]", "0", original[second]),
                    even_pi=False,
                )
                difference = sp.expand(first_tail - coefficient * second_tail)
                separations.append({
                    "pair": [first, second],
                    "projection_ratio": str(coefficient),
                    "ordinary_difference_nonzero": difference != 0,
                    "ordinary_difference_polynomial": sp.sstr(difference),
                })
    result = {
        "purpose": "Irreducibility and nonassociation from ramified Lyndon coefficients",
        "source_sha256": sha256(raw).hexdigest(),
        "alphabet": kind,
        "record_count": sum(map(len, expressions.values())),
        "distinct_expression_count": len(items),
        "all_have_constant_linear_ramified_generator": all(
            item["nonzero_constant_linear_coefficient"] for item in items
        ),
        "pairwise_nonproportional_ramified_projection": len(proportional) == len(items),
        "no_constant_linear_generator": [
            item["representative"] for item in items
            if not item["nonzero_constant_linear_coefficient"]
        ],
        "proportional_projection_group": [
            labels for labels in proportional.values() if len(labels) > 1
        ],
        "proportional_projection_separation": separations,
        "pairwise_nonassociate_certified": all(
            entry["ordinary_difference_nonzero"] for entry in separations
        ),
        "expression": items,
    }
    target = WORK / (output_prefix + "-" + kind + ".json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key != "expression"}, indent=2))


def hepp_check(output_prefix):
    """Compare exact Hepp and loop data within canonical linear f-word classes."""
    raw = source_bytes()
    groups = defaultdict(list)
    atom_pattern = re.compile(r"\b(f|f2|f6e|f6)\[([0-9,]+)\]")
    for match in re.finditer(r"Period\[(\d+),(\d+)\]:=\[(.*?)\]:", raw.decode(), re.S):
        fields = split_fields(match[3])
        assert len(fields) == 9
        if fields[1] == "FAIL":
            continue
        atoms = {"Pi": PI, "I": sp.I}
        word_atoms = set()

        def replace(match):
            name = match[1].upper() + "_" + match[2].replace(",", "_")
            atoms[name] = sp.Symbol(name)
            word_atoms.add(atoms[name])
            return name

        code = atom_pattern.sub(replace, fields[1]).replace("^", "**")
        expression = sp.expand(arithmetic(ast.parse(code, mode="eval").body, atoms))
        if word_atoms:
            assert sp.Poly(expression, *sorted(word_atoms, key=str)).total_degree() <= 1
        groups[sp.sstr(expression)].append({
            "label": [int(match[1]), int(match[2])],
            "hepp": str(Fraction(fields[-1])),
        })
    result = {
        "purpose": "Exact comparison within canonical symbolic-expression classes",
        "source_sha256": sha256(raw).hexdigest(),
        "analytic_record_count": sum(map(len, groups.values())),
        "canonical_expression_count": len(groups),
        "mixed_loop_class": [
            rows for rows in groups.values()
            if len({row["label"][0] for row in rows}) > 1
        ],
        "different_hepp_class": [
            rows for rows in groups.values()
            if len({row["hepp"] for row in rows}) > 1
        ],
        "class": [
            {"expression_sha256": sha256(text.encode()).hexdigest(), "record": rows}
            for text, rows in groups.items()
        ],
    }
    target = WORK / (output_prefix + "-hepp.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "class"}, indent=2))


def main(cache_path=None, output_prefix="product-relation", source_url=None):
    raw = source_bytes()
    all_known = []
    for match in re.finditer(r"Period\[(\d+),(\d+)\]:=\[(.*?)\]:", raw.decode(), re.S):
        label = tuple(map(int, match.group(1, 2)))
        fields = split_fields(match[3])
        assert len(fields) in {7, 9}
        if fields[1] != "FAIL":
            all_known.append((label, fields))

    ordinary = [
        (label, fields)
        for label, fields in all_known
        if set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", fields[1])) <= {"Pi", "f"}
    ]
    expressions = defaultdict(list)
    for label, fields in ordinary:
        expressions[fields[1]].append(label)

    factor_cache = {}
    if cache_path is not None:
        old = json.loads(Path(cache_path).read_text())
        factor_cache = {item["input_f_expression"]: item for item in old["expression"]}
        for word in old["lyndon_generator"]:
            word = tuple(word)
            GENERATORS.setdefault(word, sp.Symbol("L_" + "_".join(map(str, word))))
    items = []
    reused = 0
    for index, (text, labels) in enumerate(expressions.items()):
        if text in factor_cache:
            item = dict(factor_cache[text])
            reused += 1
        else:
            polynomial = expression_polynomial(text)
            coefficient, factors = factor_signature(polynomial)
            item = {
                "input_f_expression": text,
                "lyndon_polynomial": sp.sstr(polynomial),
                "rational_factor": str(coefficient),
                "factor": [{"polynomial": factor, "exponent": exponent}
                           for factor, exponent in factors],
            }
        item.update({
            "representative": labels[0],
            "label": labels,
            "loop": sorted({label[0] for label in labels}),
        })
        items.append(item)
        if index % 25 == 0:
            print(f"Factored {index + 1}/{len(expressions)}", flush=True)

    factor_ids = sorted({
        factor["polynomial"] for item in items for factor in item["factor"]
    })
    factor_position = {factor: index for index, factor in enumerate(factor_ids)}
    matrix = sp.zeros(len(factor_ids), len(items) - 1)
    nonunit = [item for item in items if item["factor"]]
    assert len(nonunit) == len(items) - 1
    for column, item in enumerate(nonunit):
        for factor in item["factor"]:
            matrix[factor_position[factor["polynomial"]], column] = factor["exponent"]
    kernel = matrix.nullspace()

    shared = defaultdict(list)
    for item in nonunit:
        for factor in item["factor"]:
            shared[factor["polynomial"]].append(item["representative"])

    result = {
        "purpose": "Exact formal shuffle-algebra product-relation search; no numerical period injectivity assumed",
        "source_url": source_url or "https://arxiv.org/src/1603.04289v2/anc/Periods",
        "source_sha256": sha256(raw).hexdigest(),
        "known_expression_record_count": len(all_known),
        "ordinary_mzv_record_count": len(ordinary),
        "ordinary_distinct_expression_count": len(items),
        "nonunit_expression_count": len(nonunit),
        "reused_factorization_count": reused,
        "excluded_record": [label for label, fields in all_known
                            if not set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", fields[1]))
                            <= {"Pi", "f"}],
        "lyndon_generator": [list(word) for word in sorted(GENERATORS)],
        "irreducible_factor_count": len(factor_ids),
        "factor_incidence_rank": int(matrix.rank()),
        "factor_incidence_kernel": [[str(entry) for entry in vector] for vector in kernel],
        "factor_incidence_column": [item["representative"] for item in nonunit],
        "reducible_expression": [
            item["representative"] for item in nonunit
            if sum(factor["exponent"] for factor in item["factor"]) > 1
        ],
        "shared_irreducible_factor": {
            factor: labels for factor, labels in shared.items() if len(labels) > 1
        },
        "expression": items,
    }
    target = WORK / (output_prefix + ".json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items()
                      if key not in {"expression", "lyndon_generator",
                                     "shared_irreducible_factor", "excluded_record",
                                     "factor_incidence_column"}}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--source-url")
    parser.add_argument("--output-prefix", default="product-relation")
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--ordinary-only", action="store_true")
    parser.add_argument("--alternating-only", action="store_true")
    parser.add_argument("--sixth-root-only", action="store_true")
    parser.add_argument("--hepp-only", action="store_true")
    args = parser.parse_args()
    SOURCE = args.source
    if args.hepp_only:
        hepp_check(args.output_prefix)
    elif "--alternating-only" in sys.argv:
        ramified_extension(output_prefix=args.output_prefix)
    elif "--sixth-root-only" in sys.argv:
        ramified_extension("sixth-root", args.output_prefix)
    else:
        main(args.cache, args.output_prefix, args.source_url)
        if not args.ordinary_only:
            ramified_extension(output_prefix=args.output_prefix)
            ramified_extension("sixth-root", args.output_prefix)
