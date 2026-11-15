"""Exact checks for the central Henneberg sector of the four-spoke wheel.

Run: uv run --no-project --with sympy python <path-to-this-file>
"""

from collections import Counter
from functools import lru_cache
import json
from pathlib import Path

import sympy as sp


u, v, w, s, X, Y = sp.symbols("u v w s X Y")
U, C, R, D = sp.symbols("U C R D")
aa, bb, cc = sp.symbols("aa bb cc")

B = v + s + v * s
T = X * Y + X + Y
A = s + u + v + w + s * u + s * v + u * w + v * w
p = s * u + u * v + s * u * v + u * v * w
q = s * w + v * w + s * u * w + s * v * w
r = u * w
forest_C = s * u * w + u * v * w + s * u * v * w
core_map = {u: B / (Y - s), w: B / (X - v)}
core_jacobian = sp.Matrix([core_map[u], core_map[w]]).jacobian([X, Y]).det()

ordered_map = sp.Matrix([D * C / R, R * U / (D * C), D, R / D])
ordered_jacobian = ordered_map.jacobian([U, C, R, D]).det()

first_stuffle_lhs = 1 / ((1 - aa) * (1 - bb))
first_stuffle_rhs = (
    aa / ((1 - aa) * (1 - aa * bb))
    + bb / ((1 - bb) * (1 - aa * bb))
    + 1 / (1 - aa * bb)
)
second_stuffle_lhs = bb / ((1 - aa) * (1 - bb) * (1 - bb * cc))
second_stuffle_rhs = (
    aa**2 * bb / ((1 - aa) * (1 - aa * bb) * (1 - aa * bb * cc))
    + bb**2 * aa / ((1 - bb) * (1 - aa * bb) * (1 - aa * bb * cc))
    + bb**2 * cc / ((1 - bb) * (1 - bb * cc) * (1 - aa * bb * cc))
    + aa * bb / ((1 - aa * bb) * (1 - aa * bb * cc))
    + bb / ((1 - bb) * (1 - aa * bb * cc))
)

identities = {
    "core_p_over_r": (p / r).subs(core_map) - X,
    "core_q_over_r": (q / r).subs(core_map) - Y,
    "core_C_over_r": (forest_C / r) - B,
    "core_A": A.subs(core_map) - B * T / ((X - v) * (Y - s)),
    "core_measure": -core_jacobian / (A * r).subs(core_map) - 1 / (B * T),
    "core_log_endpoint": (r**2 / (A * forest_C)).subs(core_map) - 1 / T,
    "ordered_product_U": ordered_map[0] * ordered_map[1] - U,
    "ordered_product_R": ordered_map[2] * ordered_map[3] - R,
    "ordered_logarithmic_jacobian": (
        ordered_jacobian / sp.prod(ordered_map) - 1 / (U * C * R * D)
    ),
    "first_cubical_stuffle": first_stuffle_lhs - first_stuffle_rhs,
    "second_cubical_stuffle": second_stuffle_lhs - second_stuffle_rhs,
}
checks = {name: sp.factor(value) == 0 for name, value in identities.items()}


def word_to_index(word):
    lengths = []
    for letter in word:
        if letter == "1":
            lengths.append(1)
        else:
            lengths[-1] += 1
    return tuple(reversed(lengths))


def dual(word):
    return "".join("1" if letter == "0" else "0" for letter in reversed(word))


words = ["10000", "10010", "11000", "11010"]
word_data = {word: list(word_to_index(word)) for word in words}
duality = {
    "110": "100",
    "11010": "10100",
    "10110": "10010",
}
checks["word_duality"] = all(dual(word) == expected for word, expected in duality.items())
P, z5, z23, z32, z41 = sp.symbols("P z5 z23 z32 z41")
relation_1 = P - z23 - z32 - z5
relation_2 = P - 2 * z23 - 2 * z32 - z41
jr = z5 + z23 + z32 + z41
checks["finite_mzv_reduction"] = sp.expand(jr - 2 * z5 - relation_1 + relation_2) == 0


@lru_cache(maxsize=None)
def shuffle(left, right):
    if not left:
        return Counter({right: 1})
    if not right:
        return Counter({left: 1})
    result = Counter()
    for word, coefficient in shuffle(left[1:], right).items():
        result[left[0] + word] += coefficient
    for word, coefficient in shuffle(left, right[1:]).items():
        result[right[0] + word] += coefficient
    return result


shuffle_2_3 = shuffle("10", "100")
checks["zeta2_zeta3_shuffle_count"] = shuffle_2_3 == Counter(
    {"11000": 6, "10100": 3, "10010": 1}
)
# A has the fixed chain b<c<y<x with letters 1,1,0,0, and one
# extra 1-letter a<x. The factor 2 is the shuffle square L_y^2.
a_words = Counter()
base_word = "1100"
for position in range(4):
    a_words[base_word[:position] + "1" + base_word[position:]] += 2
checks["auxiliary_A_ordered_chain"] = a_words == Counter({"11100": 6, "11010": 2})
checks["auxiliary_A_word_duality"] = dual("11100") == "11000"
auxiliary_A = 6 * z41 + 2 * z32
shuffle_relation = P - 6 * z41 - 3 * z32 - z23
checks["auxiliary_A_reduction"] = sp.expand(
    auxiliary_A - z5 - relation_1 + shuffle_relation
) == 0

result = {
    "status": "passed" if all(checks.values()) else "failed",
    "checks": checks,
    "ascending_words": word_data,
    "central_sector": "J_r^m = 2 zeta^m(5)",
    "zeta2_zeta3_shuffle": dict(shuffle_2_3),
    "auxiliary_A_words": dict(a_words),
    "auxiliary_A": "A^m = zeta^m(5)",
    "scope": (
        "Rational identities, Jacobians, and finite word algebra only. "
        "The remaining wheel sectors are handled in the separate wheel-four route."
    ),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
if not all(checks.values()):
    raise SystemExit(1)
