# /// script
# dependencies = ["python-flint==0.8.0"]
# ///
"""Factor actual fifth-edge collision polynomials in the sixth edge.

Reads the retained sparse forest coefficients, with alpha16=1 and all of
alpha6,...,alpha15 symbolic. It does not enumerate trees or forests.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import argparse
import json
from math import isqrt

from flint import fmpz_mpoly_ctx


parser = argparse.ArgumentParser()
parser.add_argument("--pairs", nargs="*", default=["a,p", "a,hq", "k,m", "k,p"])
parser.add_argument("--all-required", action="store_true")
parser.add_argument("--endpoints", action="store_true")
parser.add_argument("--output", default="modular-sixth-factor.json")
args = parser.parse_args()
source_path = Path(__file__).with_name("modular-next-block.json")
source = json.loads(source_path.read_text())
variables = list(range(6, 16))
ctx = fmpz_mpoly_ctx.get([f"alpha{i}" for i in variables])


def from_monomials(monomials):
    terms = Counter()
    for monomial in monomials:
        terms[tuple(monomial.count(i) for i in variables)] += 1
    return ctx.from_dict(dict(terms))


def serialize(poly):
    return [{"power": [int(p) for p in power], "coefficient": int(coefficient)}
            for power, coefficient in sorted(poly.to_dict().items())]


affine = {name: [from_monomials(pieces[str(i)]) for i in (0, 1)]
          for name, pieces in source["affine_edge5_coefficients"].items()}
required = {tuple(sorted(pair)) for pairs in source["antisymmetric_adjacency"].values()
            for pair in pairs}
if args.all_required:
    args.pairs = [",".join(pair) for pair in sorted(required)]
result = {
    "scope": "Exact multivariate collision factorization; no scalar specialization except projective alpha16=1",
    "input_file": source_path.name,
    "input_sha256": sha256(source_path.read_bytes()).hexdigest(),
    "variables": [f"alpha{i}" for i in variables],
    "gauge": "alpha16=1",
    "resultant_convention": "R(left,right)=left_1*right_0-left_0*right_1 in alpha5",
    "pair": [],
    "endpoint": [],
}
for pair_string in args.pairs:
    left, right = pair_string.split(",")
    started = perf_counter()
    polynomial = affine[left][1] * affine[right][0] - affine[left][0] * affine[right][1]
    print(f"Factoring {left},{right}: {len(polynomial.to_dict())} terms, alpha6 degree {polynomial.degrees()[0]}", flush=True)
    content, factors = polynomial.factor()
    reconstructed = ctx.constant(content)
    for factor, multiplicity in factors:
        reconstructed *= factor**multiplicity
    if reconstructed != polynomial:
        raise ValueError(f"Factor reconstruction failed: {left},{right}")
    item = {
        "pair": [left, right],
        "in_antisymmetric_adjacency": tuple(sorted((left, right))) in required,
        "terms": len(polynomial.to_dict()),
        "degree_alpha6": int(polynomial.degrees()[0]),
        "content": int(content),
        "factors": [{"multiplicity": int(multiplicity), "degree_alpha6": int(factor.degrees()[0]),
                     "terms": len(factor.to_dict()), "polynomial": serialize(factor),
                     "expression": str(factor)}
                    for factor, multiplicity in factors],
        "reconstruction_exact": True,
        "splits_linearly_over_remaining_rational_function_field": all(f.degrees()[0] <= 1 for f, _ in factors),
        "seconds": perf_counter() - started,
    }
    if item["degree_alpha6"] == 2:
        coefficients = [0, 0, 0]
        for powers, coefficient in polynomial.to_dict().items():
            coefficients[int(powers[0])] += int(coefficient)
        discriminant = coefficients[1]**2 - 4 * coefficients[0] * coefficients[2]
        item["specialized_discriminant"] = {
            "specialization": "alpha7=...=alpha15=1",
            "coefficient_alpha6_ascending": coefficients,
            "discriminant": discriminant,
            "integer_square": discriminant >= 0 and isqrt(discriminant)**2 == discriminant,
            "floor_sqrt": isqrt(discriminant) if discriminant >= 0 else None,
        }
    result["pair"].append(item)
    print(f"Done {left},{right}: factor degrees/multiplicities {[(f.degrees()[0],int(e)) for f,e in factors]}, {item['seconds']:.3f}s", flush=True)
    Path(__file__).with_name(args.output).write_text(json.dumps(result, separators=(",", ":")) + "\n")

if args.endpoints:
    for name in sorted(affine):
        for power in (0, 1):
            started = perf_counter()
            polynomial = affine[name][power]
            content, factors = polynomial.factor()
            reconstructed = ctx.constant(content)
            for factor, multiplicity in factors:
                reconstructed *= factor**multiplicity
            if reconstructed != polynomial:
                raise ValueError(f"Endpoint factor reconstruction failed: {name},{power}")
            item = {
                "letter": name, "power_alpha5": power,
                "terms": len(polynomial.to_dict()), "degree_alpha6": int(polynomial.degrees()[0]),
                "content": int(content),
                "factors": [{"multiplicity": int(multiplicity), "degree_alpha6": int(factor.degrees()[0]),
                             "terms": len(factor.to_dict()), "polynomial": serialize(factor),
                             "expression": str(factor)}
                            for factor, multiplicity in factors],
                "reconstruction_exact": True,
                "seconds": perf_counter() - started,
            }
            result["endpoint"].append(item)
            print(f"Endpoint {name}_{power}: factor degrees/multiplicities {[(int(f.degrees()[0]),int(e)) for f,e in factors]}, {item['seconds']:.3f}s", flush=True)
            Path(__file__).with_name(args.output).write_text(json.dumps(result, separators=(",", ":")) + "\n")
