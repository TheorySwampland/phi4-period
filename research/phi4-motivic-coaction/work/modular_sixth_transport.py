# /// script
# dependencies = []
# ///
"""Closed grouped Chen variation for the sixth modular edge.

Consumes exact retained factor certificates and all lower-length initial terms.
No spanning-tree enumeration and no new multivariate factorization occur here.
"""

from collections import Counter, defaultdict, deque
from functools import reduce
from math import gcd
from pathlib import Path
import hashlib
import json

folder = Path(__file__).parent
word_path = folder / "modular-next-block.json"
factor_path = folder / "modular-sixth-extended-inventory.json"
word_data = json.loads(word_path.read_text())
factor_data = json.loads(factor_path.read_text())
factors = factor_data["factor_inventory"]
degree = {label: value["degree_alpha6"] for label, value in factors.items()}
endpoint = {(entry["letter"], entry["power_alpha5"]):
            {item["label"]: item["multiplicity"] for item in entry["factor"]}
            for entry in factor_data["endpoint"]}
pair = {tuple(sorted(entry["pair"])):
        {item["label"]: item["multiplicity"] for item in entry["factor"]}
        for entry in factor_data["pair"]}
derivative_rows = word_data["derivative_log_pair"]
outer = {"p": {"r": 1, "q": -1}, "q": {"m": 1, "q": -1},
         "r": {"r": 1, "m": -1}}


def clean(counter):
    return {key: value for key, value in counter.items() if value}


def add_scaled(target, source, scale):
    for key, value in source.items():
        target[key] += scale * value


def word_variation(word):
    if not word:
        return []
    terms = [(("left", word[0]), word[1:], -1),
             (("right", word[-1]), word[:-1], 1)]
    for i in range(len(word) - 1):
        if word[i] == word[i + 1]:
            continue
        label = ("collision",) + tuple(sorted(word[i:i + 2]))
        terms.append((label, word[:i] + word[i + 1:], 1))
        terms.append((label, word[:i + 1] + word[i + 2:], -1))
    return terms


def factor_rate(label):
    kind, *letters = label
    terms = Counter()
    if kind in ("left", "right"):
        terms.update(endpoint[letters[0], int(kind == "right")])
        terms["slope:" + letters[0]] -= 1
    else:
        terms.update(pair[tuple(letters)])
        for letter in letters:
            terms["slope:" + letter] -= 1
    return {name: coefficient for name, coefficient in terms.items()
            if coefficient and degree.get(name, 1) != 0}


def state_weight(state):
    initial, word = state
    return len(word) + (2 if initial.startswith("B:") else 1 if initial.startswith("L:") else 0)


def initial_variation(initial):
    """Map initial values to factor -> lower-initial-coefficient combinations."""
    result = defaultdict(Counter)
    if initial == "one":
        return result
    if initial.startswith("L:"):
        letter = initial[2:]
        for name, coefficient in endpoint[letter, 0].items():
            if degree[name]:
                result[name]["one"] += coefficient
        for name, coefficient in endpoint["m", 0].items():
            if degree[name]:
                result[name]["one"] -= coefficient
    else:
        sector = initial[2:]
        for sign, H, F in derivative_rows[sector]:
            for h, h_coefficient in H.items():
                if h == "m":
                    continue
                for f, f_coefficient in F.items():
                    for name, coefficient in endpoint[f, 0].items():
                        if degree[name]:
                            result[name]["L:" + h] += sign * h_coefficient * f_coefficient * coefficient
    return result


def variation(vector):
    result = defaultdict(Counter)
    raw_word_rates = defaultdict(Counter)
    for (initial, word), coefficient in vector.items():
        for label, shorter, sign in word_variation(word):
            raw_word_rates[label][initial, shorter] += coefficient * sign
        for name, initial_vector in initial_variation(initial).items():
            for lower_initial, value in initial_vector.items():
                result[name][lower_initial, word] += coefficient * value
    # Combine words before replacing collision rates by their factors.
    for label, raw in raw_word_rates.items():
        grouped = clean(raw)
        if not grouped:
            continue
        for name, coefficient in factor_rate(label).items():
            add_scaled(result[name], grouped, coefficient)
    result = {name: clean(vector) for name, vector in result.items() if clean(vector)}
    if any(name.startswith("slope:") for name in result):
        raise ValueError("An unremoved compact-coordinate slope survives")
    if any(degree[name] > 1 for name in result):
        raise ValueError("A quadratic factor survives the grouped variation")
    return result


target = Counter()
for sector, rows in derivative_rows.items():
    for o, oc in outer[sector].items():
        target["B:" + sector, (o,)] += oc
    for sign, H, F in rows:
        for h, hc in H.items():
            for f, fc in F.items():
                for o, oc in outer[sector].items():
                    target["one", (h, f, o)] += sign * hc * fc * oc
                    if h != "m":
                        target["L:" + h, (f, o)] += sign * hc * fc * oc
target = clean(target)

# Record the four weighted second-variation cancellations separately.
top_word = {word: coefficient for (initial, word), coefficient in target.items() if initial == "one"}
first_variation = defaultdict(Counter)
for word, coefficient in top_word.items():
    for label, shorter, sign in word_variation(word):
        first_variation[label][shorter] += coefficient * sign
bad_rate_certificate = []
for bad in (("hq", "m"), ("hr", "m"), ("hr", "q"), ("hq", "r")):
    terms = []
    exponent = Counter()
    for first_label, words in first_variation.items():
        second = Counter()
        for word, coefficient in clean(words).items():
            for label, shorter, sign in word_variation(word):
                if label == ("collision",) + bad:
                    second[shorter] += coefficient * sign
        coefficient = second.get((bad[1],), 0)
        if not coefficient:
            continue
        terms.append({"label": list(first_label), "coefficient": coefficient})
        if first_label[0] != "collision":
            raise ValueError("Unexpected endpoint term in collision certificate")
        for name, multiplicity in pair[tuple(first_label[1:])].items():
            exponent[name] += coefficient * multiplicity
        for letter in first_label[1:]:
            exponent["slope:" + letter] -= coefficient
    if clean(exponent):
        raise ValueError("Weighted quadratic rate failed to cancel")
    bad_rate_certificate.append({"collision": list(bad), "rate_combination": terms,
                                 "factor_exponent_residual": {}})


def normalize(vector):
    ordered = sorted(clean(vector).items())
    common = reduce(gcd, (abs(value) for _, value in ordered))
    if ordered[0][1] < 0:
        common = -common
    return common, tuple((key, value // common) for key, value in ordered)


node_by_key = {}
nodes = []
queue = deque()


def insert(vector):
    scalar, key = normalize(vector)
    if key not in node_by_key:
        identifier = len(nodes)
        node_by_key[key] = identifier
        weights = {state_weight(state) for state, _ in key}
        if len(weights) != 1:
            raise ValueError("Inhomogeneous formal period weight")
        nodes.append({"id": identifier, "weight": weights.pop(), "key": key, "connection": []})
        queue.append(identifier)
    return scalar, node_by_key[key]


target_scalar, target_id = insert(target)
active = set()
while queue:
    identifier = queue.popleft()
    node = nodes[identifier]
    for name, lower_vector in sorted(variation(dict(node["key"])).items()):
        scalar, lower_id = insert(lower_vector)
        if nodes[lower_id]["weight"] != node["weight"] - 1:
            raise ValueError("Connection does not lower formal weight")
        node["connection"].append({"factor": name, "coefficient": scalar, "target": lower_id})
        active.add(name)

for node in nodes:
    node["expression"] = [
        {"initial": state[0], "word": list(state[1]), "coefficient": coefficient}
        for state, coefficient in node.pop("key")
    ]

rho_record = next(entry for entry in factor_data["pair"] if entry["pair"] == ["q", "r"])
if rho_record["content"] != -1 or pair["q", "r"] != {"F07": 1, "F03": 1}:
    raise ValueError("Unexpected rho normalization")
F03_constant = [term for term in factors["F03"]["polynomial"] if term["power"][0] == 0]
F03_linear = [{"power": [0] + term["power"][1:], "coefficient": term["coefficient"]}
              for term in factors["F03"]["polynomial"] if term["power"][0] == 1]
endpoint_support = {
    name: {str(power): sum(term["power"][0] == power for term in factors[name]["polynomial"])
           for power in (0, 1)} for name in sorted(active)
}
if any(not counts["0"] or not counts["1"] for counts in endpoint_support.values()):
    raise ValueError("An active affine factor lacks a strictly positive endpoint coefficient")

result = {
    "scope": "Exact grouped sixth-variable Chen connection with finite-path initial logs and dilogs; independent tangential endpoint identification remains open",
    "input": [{"file": p.name, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
              for p in (word_path, factor_path)],
    "target": "N = rho*(F_p+F_q+F_r), rho=r1*q0-q1*r0=F07*F03",
    "target_term_count": len(target),
    "target_node": target_id, "target_scalar": target_scalar,
    "node_count": len(nodes),
    "node_count_by_weight": dict(sorted(Counter(node["weight"] for node in nodes).items())),
    "active_factor": sorted(active),
    "active_factor_count": len(active),
    "all_active_factors_affine": all(degree[name] <= 1 for name in active),
    "all_active_factors_nonnegative_coefficients": all(
        min(term["coefficient"] for term in factors[name]["polynomial"]) >= 0 for name in active),
    "quadratic_factors_absent": all(degree[name] < 2 for name in active),
    "all_slope_terms_cancelled": True,
    "weighted_quadratic_cancellation": bad_rate_certificate,
    "active_endpoint_support": endpoint_support,
    "sixth_integration": {
        "integrated_state": "Z", "weight": 4, "initial_value": 0,
        "connection": [{"factor": "F03", "coefficient": target_scalar, "target": target_id}],
        "closed_state_count_with_Z": len(nodes) + 1,
        "F03_constant_coefficient": F03_constant,
        "F03_linear_coefficient": F03_linear,
        "D6": "F07 times the alpha6 coefficient of F03",
        "physical_fibre": "Z_physical/D6 retains the inherited graph boundary and unnormalized quotient chart; it is not identified with an independently regularized word endpoint",
        "independent_tangential_endpoint_identification": "open; analytic decay does not prove motivic boundary coefficient vanishing",
        "compact_coordinate": "xi=F03(0)/F03(alpha6)",
    },
    "initial_value_rule": "Set alpha6=0 in each initial log/dilog and in the fifth-edge iterated integral; retain all specified real paths",
    "node": nodes,
}
print(json.dumps(result, indent=2))
