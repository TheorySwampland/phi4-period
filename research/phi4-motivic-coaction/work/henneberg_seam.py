"""Finite Kummer seam cap, boundary complexes and symmetric-square frame.

Run: uv run --no-project --with sympy==1.14.0 <script>
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main():
    L, ell = sp.symbols("L ell", nonzero=True)
    # Boundary loop order: F_rho={a=rho}, L={b=1}, D={a=b}.
    loop_to_torus = sp.Matrix([[0, 1, 1], [1, 0, 1]])
    seam = sp.Matrix([1, 1, -1])
    assert loop_to_torus * seam == sp.zeros(2, 1)
    assert loop_to_torus.rank() == 2
    swap = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    assert swap * seam == seam
    # Original D has the last two components; its H1 restriction is invertible.
    assert loop_to_torus[:, 1:].det() == 1
    # Generic three distinct vertices: triangular incidence, no triple stratum.
    d0 = sp.Matrix([[-1, 1, 0], [-1, 0, 1], [0, -1, 1]])
    d1_collision = sp.Matrix([[1, -1, 1]])
    assert d0.rank() == 2
    assert d1_collision * d0 == sp.zeros(1, 3)
    assert d1_collision.rank() == 1
    generic_nerve_h1 = 3 - d0.rank()
    collision_nerve_h1 = 3 - d0.rank() - d1_collision.rank()
    assert (generic_nerve_h1, collision_nerve_h1) == (1, 0)
    # Selected de Rham and Betti symmetric-square bases.
    K = sp.Matrix([[1, ell], [0, L]])
    rows = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 2]])
    columns = sp.Matrix([[1, 0, 0], [0, sp.Rational(1, 2), 0], [0, sp.Rational(1, 2), 0], [0, 0, sp.Rational(1, 2)]])
    period_matrix = rows * sp.kronecker_product(K, K) * columns
    expected = sp.Matrix([[1, ell, ell ** 2 / 2], [0, L, L * ell], [0, 0, L ** 2]])
    assert period_matrix == expected
    assert sp.factor(period_matrix.det() - L ** 3) == 0
    # T and swap(T) have the same boundary, opposite 2-form integrals.
    boundaries = sp.Matrix.hstack(seam, seam)
    even = sp.Matrix([sp.Rational(1, 2), sp.Rational(1, 2)])
    odd = sp.Matrix([sp.Rational(1, 2), -sp.Rational(1, 2)])
    pairings = sp.Matrix([[L ** 2 / 2, -L ** 2 / 2]])
    assert boundaries * even == seam
    assert boundaries * odd == sp.zeros(3, 1)
    assert (pairings * even)[0] == 0
    assert (pairings * odd)[0] == L ** 2 / 2
    # The moving rectangle cancels F_1 and leaves F_rho.
    # Temporary boundary order: F_1,F_rho,L,D.
    collision_cap_boundary = sp.Matrix([1, 0, 1, -1])
    rectangle_boundary = sp.Matrix([-1, 1, 0, 0])
    assert collision_cap_boundary + rectangle_boundary == sp.Matrix([0, 1, 1, -1])
    record = {
        "scope": "Universal full Kummer-interval cap; not a graph coaction closure certificate",
        "pair": {"X": "Gm_a x Gm_b", "D": ["b=1", "a=b"], "B_rho": ["a=rho", "b=1", "a=b"]},
        "loop_map": [[int(entry) for entry in row] for row in loop_to_torus.tolist()],
        "cap_boundary": [1, 1, -1],
        "generic_boundary_nerve_H1": generic_nerve_h1,
        "collision_boundary_nerve_H1": collision_nerve_h1,
        "relative_H2": {"original_D": "Q(-2)", "rho_equal_1": "Q(-1)_(swap+) direct_sum Q(-2)_(swap-)", "rho_not_equal_1": "Sym^2 K_rho, rank 3 with weights 0,2,4"},
        "period_matrix": [[str(entry) for entry in row] for row in period_matrix.tolist()],
        "cap_period": {"ordered_triangle": "L^2/2", "swap_even_seam": "0", "moving_normalized_cap": "L*log(rho)", "graph_pullback_sum": "-L*I_G^m"},
        "check": {"boundary_loop_relation": True, "original_pair_loop_isomorphism": True, "collision_nerve_loss": True, "swap_eigensplitting": True, "symmetric_square_period_matrix": True, "moving_internal_boundary_cancellation": True},
    }
    output = Path(__file__).with_name("henneberg-seam.json")
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
