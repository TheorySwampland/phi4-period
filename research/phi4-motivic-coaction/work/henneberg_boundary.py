"""New local blowup and sector-coupling identities for the Henneberg pencil.

Run: uv run --no-project --with sympy==1.14.0 <script>
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main():
    u, s, t, v = sp.symbols("u s t v")
    a0, a1, q0, q1, c0, p0, r0 = sp.symbols("a0 a1 q0 q1 c0 p0 r0", nonzero=True)
    A = a0 + a1 * u
    q = q0 + q1 * u
    B = q ** 2 / (A * c0)
    rho = u + s * B
    z = s * B / rho
    jacobian = sp.Matrix([[sp.diff(rho, u), sp.diff(rho, s)], [sp.diff(z, u), sp.diff(z, s)]]).det()
    assert sp.factor(jacobian - B / rho) == 0
    density = q / (A * (u * A * c0 + s * q ** 2))
    assert sp.factor(density / jacobian - 1 / (A * q)) == 0
    first_chart = sp.cancel(density.subs(s, u * t) * u)
    second_chart = sp.cancel(density.subs(u, s * v) * s)
    assert sp.factor(first_chart.subs(u, 0) - q0 / (a0 * (a0 * c0 + t * q0 ** 2))) == 0
    assert sp.factor(second_chart.subs(s, 0) - q0 / (a0 * (v * a0 * c0 + q0 ** 2))) == 0
    angular = t * q0 ** 2 / (a0 * c0 + t * q0 ** 2)
    assert angular.subs(t, 0) == 0
    assert sp.limit(angular, t, sp.oo) == 1
    assert sp.factor((a0 * c0 + t * q0 ** 2).subs(t, -a0 * c0 / q0 ** 2)) == 0
    theta = p0 / (p0 + r0)
    common = 1 / (a0 * q0)
    c0_relation = q0 * (p0 + r0) / a0
    assert sp.factor((p0 / (a0 ** 2 * c0)).subs(c0, c0_relation) - common * theta) == 0
    assert sp.factor((r0 / (a0 ** 2 * c0)).subs(c0, c0_relation) - common * (1 - theta)) == 0
    p, qq, r, aa, cc = sp.symbols("p q r A C", nonzero=True)
    frame = sp.Matrix([0, 1 / p, 1 / qq, 1 / r])
    N_pair = sp.zeros(4)
    N_pair[0, 1] = N_pair[0, 2] = 1
    N_D = sp.zeros(4)
    N_D[0, 1] = N_D[0, 2] = N_D[0, 3] = -1
    assert N_pair.rank() == N_D.rank() == 1
    assert N_pair ** 2 == N_D ** 2 == sp.zeros(4)
    assert sp.simplify((N_pair * frame)[0].subs(qq, -p)) == 0
    assert sp.simplify((N_D * frame)[0].subs(r, -p * qq / (p + qq))) == 0
    assert sp.factor((N_D * frame)[0] + (p * qq + p * r + qq * r) / (p * qq * r)) == 0
    source = json.loads(Path(__file__).with_name("henneberg-kernel.json").read_text())
    uu, vv, ww, ss, kk = sp.symbols("u v w s k", positive=True)
    namespace = {str(variable): variable for variable in (uu, vv, ww, ss, kk)}
    core = {name: sp.sympify(poly, locals=namespace) for name, poly in source["core_polynomial"].items()}
    A0 = sp.factor(core["A"].subs(uu, 0))
    Q0 = sp.factor(core["q"].subs(uu, 0))
    P0 = sp.factor(sp.cancel(core["p"] / uu).subs(uu, 0))
    R0 = sp.factor(sp.cancel(core["r"] / uu).subs(uu, 0))
    C0 = sp.factor(sp.cancel(core["C"] / uu).subs(uu, 0))
    assert sp.expand(A0 * C0 - Q0 * (P0 + R0)) == 0
    assert sp.factor(C0 - Q0) == 0
    assert sp.factor(A0 - P0 - R0) == 0
    parent_density = 1 / (core["A"] * (core["p"] + core["q"]))
    assert sp.factor(parent_density.subs(uu, 0) - 1 / (A0 * Q0)) == 0
    x, y = sp.symbols("x y", positive=True)
    binary_entropy = 2 * ((x + y) * sp.log(x + y) - x * sp.log(x) - y * sp.log(y))
    assert sp.factor(x * y * sp.diff(binary_entropy, x, y) / 2 - x * y / (x + y)) == 0
    assert sp.simplify(sp.limit(binary_entropy, x, 0, dir="+")) == 0
    assert sp.simplify(sp.limit(binary_entropy, y, 0, dir="+")) == 0
    output = {
        "scope": "Local relative boundary and first normal jet; no global coaction coefficient assertion",
        "blowup": {"rho": "u+s*q(u)^2/(A(u)*C0(u))", "z": "s*q(u)^2/(A(u)*C0(u)*rho)", "density": "d rho wedge d z / (A(u)*q(u))", "exceptional_pair": "(A1_z,{0,1})", "exceptional_period": 1},
        "generic_sector_partition": {"theta": "P0/(P0+R0)", "p_map": "z=theta*s_p", "r_map": "z=theta+(1-theta)*s_r", "common_normal_coefficient": "1/(A0*Q0)"},
        "tetrahedron_boundary": {"A0": str(A0), "Q0": str(Q0), "P0": str(P0), "R0": str(R0), "C0": str(C0), "theta": str(sp.factor(P0 / (P0 + R0))), "parent_normal_density": str(1 / (A0 * Q0))},
        "monodromy_matrix_pair": [[int(entry) for entry in row] for row in N_pair.tolist()],
        "monodromy_matrix_D": [[int(entry) for entry in row] for row in N_D.tolist()],
        "check": {"blowup_jacobian": True, "exact_form_transport": True, "both_blowup_chart": True, "exceptional_endpoint": True, "sector_partition": True, "nilpotent_nearby_residue": True, "physical_invariant_specialization": True, "tetrahedron_parent_normal_jet": True, "binary_entropy_parent_residue": True},
    }
    path = Path(__file__).with_name("henneberg-boundary.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
