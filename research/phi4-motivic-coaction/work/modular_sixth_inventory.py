"""Normalize and deduplicate cached sixth-edge factor certificates."""

from functools import reduce
from hashlib import sha256
from math import gcd
from pathlib import Path
from collections import Counter
import argparse
import json

parser = argparse.ArgumentParser()
parser.add_argument("--include-descendant", action="store_true")
args = parser.parse_args()
directory = Path(__file__).parent
filenames = ["modular-sixth-factor.json", "modular-sixth-factor-rest.json",
             "modular-sixth-endpoint-factor.json"]
if args.include_descendant:
    filenames.append("modular-sixth-descendant-factor.json")
records = [json.loads((directory / name).read_text()) for name in filenames]
if len({record["input_sha256"] for record in records}) != 1:
    raise ValueError("Certificate source hashes differ")
source = json.loads((directory / "modular-next-block.json").read_text())
if sha256((directory / "modular-next-block.json").read_bytes()).hexdigest() != records[0]["input_sha256"]:
    raise ValueError("Retained source changed")

inventory = {}
label_of = {}


def normalized_factor(factor):
    terms = {tuple(term["power"]): term["coefficient"] for term in factor["polynomial"]}
    content = reduce(gcd, map(abs, terms.values()))
    if terms[max(terms)] < 0:
        content = -content
    key = tuple((power, coefficient // content) for power, coefficient in sorted(terms.items()))
    if key not in label_of:
        label = f"F{len(inventory) + 1:02d}"
        label_of[key] = label
        inventory[label] = {
            "degree_alpha6": max(power[0] for power, _ in key),
            "total_degree": max(sum(power) for power, _ in key),
            "terms": len(key),
            "polynomial": [{"power": list(power), "coefficient": coefficient} for power, coefficient in key],
            "expression": factor["expression"] if content == 1 else f"({factor['expression']})/({content})",
        }
    return label_of[key], content


def normalized_record(item):
    output = {key: value for key, value in item.items() if key not in ("factors", "seconds")}
    output["factor"] = []
    for factor in item["factors"]:
        label, content = normalized_factor(factor)
        exponent = factor["multiplicity"]
        output["content"] *= content**exponent
        output["factor"].append({"label": label, "multiplicity": exponent})
    return output


pairs = [normalized_record(item) for record in records[:3] for item in record["pair"]]
endpoints = [normalized_record(item) for record in records[:3] for item in record.get("endpoint", [])]
if args.include_descendant:
    pairs.extend(normalized_record(item) for item in records[3]["pair"])
required = {tuple(sorted(pair)) for pairs_ in source["antisymmetric_adjacency"].values() for pair in pairs_}
initial_pairs = [item for item in pairs if item["in_antisymmetric_adjacency"]]
if {tuple(sorted(item["pair"])) for item in initial_pairs} != required or len(initial_pairs) != len(required):
    raise ValueError("Collision coverage mismatch")
if {(item["letter"], item["power_alpha5"]) for item in endpoints} != {(letter, power) for letter in source["affine_edge5_coefficients"] for power in (0, 1)}:
    raise ValueError("Endpoint coverage mismatch")
output = {
    "scope": "Generic factor inventory of current adjacency collisions and affine endpoints; not a full sixth-edge transport certificate",
    "input_sha256": records[0]["input_sha256"],
    "certificate_files": filenames,
    "variables": records[0]["variables"],
    "gauge": records[0]["gauge"],
    "normalization": "Primitive integer coefficients with positive lexicographic leading coefficient",
    "resultant_convention": records[0]["resultant_convention"],
    "factor_inventory": inventory,
    "pair": pairs,
    "endpoint": endpoints,
    "factor_count": len(inventory),
    "degree_alpha6_count": {str(degree): sum(f["degree_alpha6"] == degree for f in inventory.values()) for degree in (0, 1, 2)},
    "all_factors_affine_in_alpha6": all(f["degree_alpha6"] <= 1 for f in inventory.values()),
}


def polynomial(label):
    return {tuple(term["power"]): term["coefficient"] for term in inventory[label]["polynomial"]}


def add(*summands):
    result = Counter()
    for coefficient, summand in summands:
        for powers, value in summand.items():
            result[powers] += coefficient * value
    return {powers: value for powers, value in result.items() if value}


def multiply(left, right):
    result = Counter()
    for lp, lc in left.items():
        for rp, rc in right.items():
            result[tuple(a + b for a, b in zip(lp, rp, strict=True))] += lc * rc
    return {powers: value for powers, value in result.items() if value}


X, Y, Z, C, U = map(polynomial, ["F01", "F02", "F03", "F07", "F06"])
T = multiply(polynomial("F04"), polynomial("F05"))
relations = {
    "X-Y-C": add((1, X), (-1, Y), (-1, C)),
    "Z-U-T": add((1, Z), (-1, U), (-1, T)),
}
if args.include_descendant:
    relations.update({
        "R(hq,m)-(Y*Z-C*U)": add((1, polynomial("F25")), (-1, multiply(Y, Z)), (1, multiply(C, U))),
        "R(hr,m)-(X*Z+C*T)": add((1, polynomial("F26")), (-1, multiply(X, Z)), (-1, multiply(C, T))),
        "R(hr,q)-(X*U+C*T)": add((1, polynomial("F27")), (-1, multiply(X, U)), (-1, multiply(C, T))),
        "R(hq,r)-(Y*T-C*U)": add((1, polynomial("F28")), (-1, multiply(Y, T)), (1, multiply(C, U))),
    })
if any(relations.values()):
    raise ValueError("Factor polynomial relation failed")
output["factor_relation"] = {
    "notation": {"X": "F01", "Y": "F02", "Z": "F03", "C": "F07", "U": "F06", "T": "F04*F05"},
    "residual": {name: 0 for name in relations},
}
output_name = "modular-sixth-extended-inventory.json" if args.include_descendant else "modular-sixth-factor-inventory.json"
(directory / output_name).write_text(json.dumps(output, separators=(",", ":")) + "\n")
print("Unique factors:", output["factor_count"], output["degree_alpha6_count"])
for item in pairs:
    print("R(" + ",".join(item["pair"]) + ") =", item["content"], item["factor"])
for item in endpoints:
    print(f"{item['letter']}_{item['power_alpha5']} =", item["content"], item["factor"])
