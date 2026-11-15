# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact endpoint rescalings and normal forms; no period-limit inference.

Reads retained affine coefficients only. The flag identities establish local
cochain divisibility on the coefficient-unit locus, not global endpoint descent.
"""

from pathlib import Path
import hashlib
import json
import sympy as S

source = Path(__file__).with_name("modular-next-block.json")
data = json.loads(source.read_text())
block_count = {}
for letter, parts in data["affine_edge5_coefficients"].items():
    block_count[letter] = {
        str((i, j)): sum((6 in term) == bool(j) for term in parts[str(i)])
        for i in (0, 1) for j in (0, 1)
    }

eps, xi, v, u, y, z, w = S.symbols("epsilon xi v u y z w")
c00, c01, c10, c11, alpha, g0, g1 = S.symbols("c00 c01 c10 c11 alpha g0 g1")
svar, tvar = (1 - xi) / xi, 1 / eps
linear = c00 + c01 * svar + c10 * tvar
bilinear = linear + c11 * svar * tvar
L = xi * c10 + eps * (1 - xi) * c01 + eps * xi * c00
K = (1 - xi) * c11 + xi * c10 + eps * (1 - xi) * c01 + eps * xi * c00
residual = {
    "linear_Bernstein": S.factor(eps * xi * linear - L),
    "bilinear_Bernstein": S.factor(eps * xi * bilinear - K),
    "positive_p_log_identity": S.factor(
        ((1 - alpha) + alpha * v) * (alpha + (1 - alpha) * v)
        - (v + alpha * (1 - alpha) * (1 - v)**2)),
    "chart1_large_u": S.factor(
        eps / ((u * z) * (g0 * u + g1 * u * z * y)) * u
        - eps / (u * z * (g0 + g1 * z * y))),
    "chart1_small_u": S.factor(
        eps / (xi * (g0 * xi * z + g1 * xi * y)) * xi
        - eps / (xi * (g0 * z + g1 * y))),
    "chart2_small_u": S.factor(
        eps / (g0 * eps * z + g1 * eps * y) * eps
        - eps / (g0 * z + g1 * y)),
    "corner_z_larger": S.factor(z / (g0 * z + g1 * z * w) - 1 / (g0 + g1 * w)),
    "corner_y_larger": S.factor(y / (g0 * y * w + g1 * y) - 1 / (g0 * w + g1)),
}
if any(value != 0 for value in residual.values()):
    raise ValueError({key: str(value) for key, value in residual.items() if value != 0})

result = {
    "scope": "Exact local normal-form flags over the coefficient-unit locus; no global relative endpoint comparison asserted",
    "source_file": source.name,
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "joint_alpha5_alpha6_block_monomial_count": block_count,
    "block_count_index_order": "(power of alpha5, power of alpha6); the note's coefficient c01 corresponds to (1,0)",
    "variables": {"epsilon": "1/alpha6", "xi": "1/(1+alpha5)"},
    "initial_flag": ["epsilon=xi*v", "xi=epsilon*v"],
    "p_corner_flag": ["u>=xi or u<=xi in the first chart",
                      "u>=epsilon or u<=epsilon in the second chart",
                      "blow up (z,y) in each small-u chart"],
    "normal_form": "epsilon times a relative logarithmic top form, with zero relative boundary components, locally on the resolved coefficient-unit charts",
    "identity_residual": {key: str(value) for key, value in residual.items()},
    "remaining_step": "Assemble horizontal boundary and chart incidence and compare the physical relative specialization with the normalized word nearby-cycle endpoint, including remaining core-boundary degeneration",
}
print(json.dumps(result, indent=2))
