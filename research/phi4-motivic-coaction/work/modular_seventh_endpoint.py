# /// script
# dependencies = ["python-flint==0.8.0"]
# ///
"""Generic alpha7 factorization of endpoints of actual sixth-edge letters.

Only the 17 active letters, their 34 alpha6 coefficients, and the D6
normalizer are inspected. No pair collisions or graph enumeration.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import json

from flint import fmpz_mpoly_ctx


directory = Path(__file__).parent
inventory_path = directory / "modular-sixth-extended-inventory.json"
transport_path = directory / "modular-sixth-transport.json"
inventory = json.loads(inventory_path.read_text())
transport = json.loads(transport_path.read_text())
active = transport["active_factor"]
source = inventory["factor_inventory"]
variables = [f"alpha{i}" for i in range(7, 16)]
ctx = fmpz_mpoly_ctx.get(variables)
factor_inventory = {}
label_by_key = {}
factor_by_label = {}


def extract(label, power):
    terms = Counter()
    for term in source[label]["polynomial"]:
        if term["power"][0] == power:
            terms[tuple(term["power"][1:])] += term["coefficient"]
    return ctx.from_dict(dict(terms))


def serialize(poly):
    return [{"power": [int(p) for p in powers], "coefficient": int(coefficient)}
            for powers, coefficient in sorted(poly.to_dict().items())]


def factor_record(poly):
    started = perf_counter()
    content, factors = poly.factor()
    reconstructed = ctx.constant(content)
    references = []
    for factor, multiplicity in factors:
        reconstructed *= factor**multiplicity
        key = tuple((tuple(map(int, powers)), int(coefficient))
                    for powers, coefficient in sorted(factor.to_dict().items()))
        if key not in label_by_key:
            label = f"E{len(factor_inventory) + 1:02d}"
            label_by_key[key] = label
            factor_by_label[label] = factor
            factor_inventory[label] = {
                "degree_alpha7": int(factor.degrees()[0]),
                "total_degree": int(factor.total_degree()),
                "terms": len(key),
                "polynomial": serialize(factor),
                "expression": str(factor),
                "all_coefficients_positive": all(coefficient > 0 for _, coefficient in key),
                "alpha7_coefficient_support": {
                    str(power): sum(powers[0] == power for powers, _ in key) for power in (0, 1)
                },
            }
        references.append({"label": label_by_key[key], "multiplicity": int(multiplicity)})
    if reconstructed != poly:
        raise ValueError("Endpoint factor reconstruction failed")
    return {
        "terms": len(poly.to_dict()),
        "degree_alpha7": int(poly.degrees()[0]),
        "content": int(content),
        "factor": references,
        "reconstruction_exact": True,
        "seconds": perf_counter() - started,
    }


result = {
    "scope": "Prospective seventh-edge endpoint algebra from the actual 17-letter sixth-edge connection; no seventh transport or endpoint-incidence assertion",
    "input": [{"file": p.name, "sha256": sha256(p.read_bytes()).hexdigest()}
              for p in (inventory_path, transport_path)],
    "variables": variables,
    "gauge": "alpha16=1",
    "active_factor": active,
    "source_bidegree_alpha6_alpha7": {
        label: [max(term["power"][i] for term in source[label]["polynomial"])
                for i in (0, 1)] for label in active
    },
    "endpoint": [],
}
endpoint_polynomial = {}
endpoint_record = {}
for label in active:
    for power in (0, 1):
        polynomial = extract(label, power)
        item = {"source_factor": label, "coefficient_power_alpha6": power,
                **factor_record(polynomial)}
        result["endpoint"].append(item)
        endpoint_polynomial[label, power] = polynomial
        endpoint_record[label, power] = item
        print(f"{label}[alpha6^{power}]: {item['terms']} terms, degree alpha7={item['degree_alpha7']}, {item['factor']}", flush=True)

normalizer = factor_record(extract("F07", 0))
normalizer["source_factor"] = "F07"
result["normalizer_F07"] = normalizer
c1 = endpoint_record["F03", 1]
exponents = Counter()
for item in (normalizer, c1):
    for factor in item["factor"]:
        exponents[factor["label"]] += factor["multiplicity"]
D6 = extract("F07", 0) * endpoint_polynomial["F03", 1]
D6_content = normalizer["content"] * c1["content"]
D6_reconstructed = ctx.constant(D6_content)
for label, exponent in exponents.items():
    D6_reconstructed *= factor_by_label[label]**exponent
if D6_reconstructed != D6:
    raise ValueError("D6 reconstruction failed")
result["normalizer_D6"] = {
    "formula": "F07 * coefficient(alpha6^1,F03)",
    "terms": len(D6.to_dict()),
    "degree_alpha7": int(D6.degrees()[0]),
    "content": D6_content,
    "factor": [{"label": label, "multiplicity": exponent} for label, exponent in sorted(exponents.items())],
    "reconstruction_exact": True,
    "interpretation": "Retained quotient normalization; no new physical pole is asserted",
}
result["factor_inventory"] = factor_inventory
result["factor_count"] = len(factor_inventory)
result["degree_alpha7_count"] = {
    str(degree): sum(item["degree_alpha7"] == degree for item in factor_inventory.values())
    for degree in range(1 + max(item["degree_alpha7"] for item in factor_inventory.values()))
}
result["all_factors_affine_alpha7"] = all(item["degree_alpha7"] <= 1 for item in factor_inventory.values())
result["collision_pairs_computed"] = 0
(directory / "modular-seventh-endpoint.json").write_text(json.dumps(result, separators=(",", ":")) + "\n")
print("Summary:", result["factor_count"], result["degree_alpha7_count"])
print("D6:", result["normalizer_D6"])
