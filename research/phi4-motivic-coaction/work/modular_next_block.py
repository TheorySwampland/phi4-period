# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Fifth-edge affine alphabet and grouped word calculation.

Reads the retained forest certificate; never re-enumerates graph trees.
The sixth-edge factorization output is explicitly a specialization diagnostic.
"""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as s

source_path = Path(__file__).with_name("modular-simplex.json")
source = json.loads(source_path.read_text())
old = source["forest_polynomial_monomial"]
monomial = {"a": old["a"], "p": [m for m in old["p"] if 4 not in m],
            "q": old["q"], "r": old["r"],
            "k": [m for m in old["k"] if 4 not in m]}
monomial["m"] = monomial["q"] + monomial["r"]
monomial["hq"] = monomial["p"] + monomial["q"]
monomial["hr"] = monomial["p"] + monomial["r"]

affine = {
    name: {str(power): [sorted(i for i in term if i != 5)
                       for term in terms if (5 in term) == bool(power)]
           for power in (0, 1)}
    for name, terms in monomial.items()
}
counts = {name: {power: len(terms) for power, terms in pieces.items()}
          for name, pieces in affine.items()}

def vector(**kwargs):
    return kwargs

# Each triple is sign, log(H) exponent vector, dlog(F) exponent vector.
derivative = {
    "p": [
        (1, vector(r=1, m=-1), vector(q=1, m=-1)),
        (1, vector(q=1, m=-1), vector(r=1, m=-1)),
        (1, vector(q=1, r=1, a=-1, k=-1), vector(m=1, p=1, a=-1, k=-1)),
        (-1, vector(r=1, hq=1, a=-1, k=-1), vector(q=1, p=1, a=-1, k=-1)),
        (-1, vector(q=1, hr=1, a=-1, k=-1), vector(r=1, p=1, a=-1, k=-1)),
    ],
    "q": [(1, vector(m=1, hq=1, a=-1, k=-1), vector(q=2, a=-1, k=-1))],
    "r": [(1, vector(m=1, hr=1, a=-1, k=-1), vector(r=2, a=-1, k=-1))],
}
outer = {"p": vector(r=1, q=-1), "q": vector(m=1, q=-1),
         "r": vector(r=1, m=-1)}
words = Counter()
for sector, terms in derivative.items():
    for sign, H, F in terms:
        if sum(H.values()) != 0 or sum(F.values()) != 0:
            raise ValueError("Unbalanced logarithmic degree")
        for h, f, c in product(H, F, outer[sector]):
            words[h, f, c] += sign * H[h] * F[f] * outer[sector][c]
words = {word: coefficient for word, coefficient in words.items() if coefficient}
adjacency = {}
for position in (0, 1):
    pairs = set()
    for word, coefficient in words.items():
        reverse = list(word)
        reverse[position], reverse[position + 1] = reverse[position + 1], reverse[position]
        if coefficient != words.get(tuple(reverse), 0):
            pairs.add(tuple(sorted(word[position:position + 2])))
    adjacency[str(position)] = sorted(pairs)
required = set(adjacency["0"]) | set(adjacency["1"])

alpha5, alpha6 = s.symbols("alpha5 alpha6")
specialized = {}
for name, terms in monomial.items():
    specialized[name] = s.expand(sum(
        alpha5**int(5 in term) * alpha6**int(6 in term) for term in terms))
diagnostic = []
for left, right in combinations(monomial, 2):
    resultant = s.factor(s.resultant(specialized[left], specialized[right], alpha5))
    if resultant == 0:
        continue
    degree = s.degree(resultant, alpha6)
    factors = s.factor_list(resultant, alpha6)[1]
    split = all(s.degree(factor, alpha6) <= 1 for factor, _ in factors)
    item = {"pair": sorted((left, right)), "resultant": str(resultant),
            "degree_alpha6": int(degree), "splits_linearly_over_Q": split,
            "in_antisymmetric_adjacency": tuple(sorted((left, right))) in required}
    if degree == 2:
        item["discriminant"] = str(s.factor(s.discriminant(resultant, alpha6)))
    diagnostic.append(item)

q0, q1, r0, r1, t = s.symbols("q0 q1 r0 r1 t")
qt, rt = q0 * (1 - t) + q1 * t, r0 * (1 - t) + r1 * t
mt = qt + rt
rho = r1 * q0 - q1 * r0
outer_residual = {
    "p": s.factor(s.diff(rt / qt, t) / (rt / qt) - rho / (qt * rt)),
    "q": s.factor(s.diff(mt / qt, t) / (mt / qt) - rho / (qt * mt)),
    "r": s.factor(s.diff(rt / mt, t) / (rt / mt) - rho / (rt * mt)),
}
if any(outer_residual.values()):
    raise ValueError("Outer-form identity failed")

result = {
    "scope": "Exact fifth-edge alphabet and word identities; sixth-edge factors are specialized evidence only",
    "input_file": source_path.name,
    "input_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "alphabet": {"p": "p0", "k": "k0", "m": "q+r", "hq": "p0+q", "hr": "p0+r"},
    "affine_edge5_coefficients": affine,
    "coefficient_value_at_other_parameters_1": counts,
    "derivative_log_pair": derivative,
    "relative_system_rank_bound": 12,
    "third_length_word": [{"word": list(word), "coefficient": coefficient}
                          for word, coefficient in sorted(words.items())],
    "antisymmetric_adjacency": adjacency,
    "outer_form_residual": {key: str(value) for key, value in outer_residual.items()},
    "sixth_edge_diagnostic_specialization": "alpha7=...=alpha16=1",
    "specialized_letter": {name: str(poly) for name, poly in specialized.items()},
    "specialized_pair_resultant": diagnostic,
    "all_required_pairs_split_at_specialization": all(
        item["splits_linearly_over_Q"] for item in diagnostic if item["in_antisymmetric_adjacency"]),
    "cancelled_a_k_collision": ("a", "k") not in adjacency["0"] and ("a", "k") not in adjacency["1"],
}
print(json.dumps(result, indent=2))
