"""Clean tube quotient and explicit tetrahedron-hypersurface cohomology.

Run: uv run --no-project --with sympy==1.14.0 <script>
The earlier kernel and boundary certificates are not rerun.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main():
    alpha, beta = sp.symbols("alpha beta")
    # Nearby basis e0,f1,f2,g; gamma=0 using tau=1/R_r.
    N = sp.zeros(4)
    N[0, 3] = -1
    connection = sp.zeros(4)
    connection[0, 1] = alpha
    connection[0, 2] = beta
    projection_zero = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
    projection_one = sp.Matrix([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    kernel_connection = connection[:3, :3]
    assert projection_one * N == sp.zeros(3, 4)
    assert projection_zero * connection == kernel_connection * projection_zero
    assert projection_one * connection == sp.zeros(3, 4)
    assert N.rank() == 1 and projection_zero[:, :3] == sp.eye(3) and projection_one[:, 1:] == sp.eye(3)
    assert sp.Matrix([[1, 0, 0, 0]]) * N != sp.zeros(1, 4)
    lam, a, b = sp.symbols("lambda a b")
    obstruction = sp.Poly(sp.expand(a * lam * (1 + lam) + b * (1 + lam) - lam), lam)
    assert sp.solve(obstruction.all_coeffs(), (a, b)) == []
    source = json.loads(Path(__file__).with_name("henneberg-kernel.json").read_text())
    u, v, w, s, k = sp.symbols("u v w s k")
    namespace = {str(variable): variable for variable in (u, v, w, s, k)}
    core = {name: sp.sympify(value, locals=namespace).subs(k, 1) for name, value in source["core_polynomial"].items()}
    A1 = sp.diff(core["A"], u)
    u_on_quadric = sp.solve(core["A"], u)[0]
    forest = {name: sp.factor(value.subs(u, u_on_quadric)) for name, value in core.items()}
    B = s + v + s * v
    P = B + v * w
    assert sp.factor(forest["p"] + (P + w) * P / A1) == 0
    assert sp.factor(forest["q"] - w * P / A1) == 0
    assert sp.factor(forest["r"] + (P + w) * w / A1) == 0
    scalar_p = sp.factor(1 / (A1 * forest["p"]))
    scalar_q = sp.factor(1 / (A1 * forest["q"]))
    parent = sp.factor(1 / (A1 * (forest["p"] + forest["q"])))
    PP = sp.symbols("P")
    s_new = (PP - v * (1 + w)) / (1 + v)
    scalar_p_new = sp.factor(scalar_p.subs(s, s_new) / (1 + v))
    scalar_q_new = sp.factor(scalar_q.subs(s, s_new) / (1 + v))
    parent_new = sp.factor(parent.subs(s, s_new) / (1 + v))
    assert sp.factor(scalar_p_new + 1 / ((1 + v) * PP * (PP + w))) == 0
    assert sp.factor(scalar_q_new - 1 / ((1 + v) * w * PP)) == 0
    primitive = 1 / ((1 + v) * PP)
    assert sp.factor(sp.diff(primitive, PP) - parent_new) == 0
    face_primitive = primitive.subs(PP, v * (1 + w))
    assert sp.factor(face_primitive - (1 / v - 1 / (1 + v)) / (1 + w)) == 0
    curve = {v: 1, s: 1, u: -3 / (lam + 2), w: -3 * lam / (2 * lam + 1)}
    assert sp.factor(core["A"].subs(curve)) == 0
    assert sp.factor((core["q"] / core["p"]).subs(curve) - lam) == 0
    # Winding vectors for P/(P+w), V=1+v, w on the two nested-radius tori.
    residue_p_first = -sp.Matrix([[1, 0, -1], [0, 1, 0], [0, 0, 1]]).det()
    residue_p_second = -sp.Matrix([[0, 0, 0], [0, 1, 0], [0, 0, 1]]).det()
    residue_matrix = sp.Matrix([[residue_p_first, 1], [residue_p_second, 1]])
    assert residue_matrix.det() == -1
    output = {
        "scope": "Exact clean-open tube quotient and absolute/relative residue distinction; no global closure claim",
        "tube_cohomology": {"H0": "rank-three Kummer kernel", "H1": "Q(-2)^3", "physical_image": "Q(-2)^2 with scalar forms nu/p and nu/q"},
        "quadric_chart": {"u": str(u_on_quadric), "A1": str(A1), "P": str(P), "nu_over_p_coefficient": str(scalar_p_new), "nu_over_q_coefficient": str(scalar_q_new), "parent_coefficient": str(parent_new), "parent_primitive_coefficient": str(primitive), "s_zero_boundary_coefficient": str(sp.factor(face_primitive))},
        "curve_on_A_zero": {"k": 1, "v": 1, "s": 1, "u": "-3/(lambda+2)", "w": "-3*lambda/(2*lambda+1)", "q_over_p": "lambda"},
        "normalized_torus_period_matrix": [[int(entry) for entry in row] for row in residue_matrix.tolist()],
        "check": {"horizontal_tube_quasi_isomorphism": True, "simplex_functional_not_closed_tube": True, "constant_parent_map_obstruction": True, "quadric_forest_factorization": True, "logarithmic_scalar_forms": True, "parent_relative_boundary_primitive": True, "actual_core_ratio_curve": True, "independent_absolute_torus_class": True},
    }
    path = Path(__file__).with_name("henneberg-gluing.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
