"""Codimension-two exceptional incidence and Cech-de Rham transition.

Run: uv run --no-project --with sympy==1.14.0 <script>
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


def main():
    v, t, w, s, j = sp.symbols("v t w s j")
    P = s * (1 + v) + v * (1 + w)
    L = t + 1 + w + t * v
    parent_pullback = sp.factor(v / P.subs(s, v * t) ** 2)
    p_pullback = sp.factor(v / (P.subs(s, v * t) * (P.subs(s, v * t) + w)))
    q_pullback = sp.factor(-v / (w * P.subs(s, v * t)))
    assert sp.factor(parent_pullback - 1 / (v * L ** 2)) == 0
    parent_residue = sp.factor((v * parent_pullback).subs(v, 0))
    assert parent_residue == 1 / (t + w + 1) ** 2
    assert sp.factor((v * p_pullback).subs(v, 0)) == 0
    assert sp.factor((v * q_pullback).subs(v, 0)) == 0
    residue_primitive = 1 / (t + 1 + w)
    assert sp.factor(-sp.diff(residue_primitive, t) - parent_residue) == 0
    assert residue_primitive.subs(t, 0) == 1 / (1 + w)
    assert sp.limit(residue_primitive, t, sp.oo) == 0
    other_chart_residue = -1 / (1 + j * (1 + w)) ** 2
    assert sp.factor(parent_residue.subs(t, 1 / j) * (-1 / j ** 2) - other_chart_residue) == 0
    a, b, S, V = sp.symbols("a b S V")
    kk, uu, ww = b * (a + b), -a * b, a * (a + b)
    assert sp.expand(kk * uu + kk * ww + uu * ww) == 0
    initial_polar = (kk + uu) * S ** 2 + 2 * kk * S * V + (kk + ww) * V ** 2
    assert sp.expand(initial_polar - (b * S + (a + b) * V) ** 2) == 0
    y, h = sp.symbols("y h")
    base_a = 1 / y - 1
    fiber_b = y - y ** 2 * h
    change_jacobian = sp.Matrix([[sp.diff(base_a, y), sp.diff(base_a, h)], [sp.diff(fiber_b, y), sp.diff(fiber_b, h)]]).det()
    assert sp.factor(change_jacobian - 1) == 0
    # lambda_1=-h dy; lambda_2=-b da.
    lambda2_y = sp.factor(-fiber_b * sp.diff(base_a, y))
    assert sp.factor(-h - lambda2_y + 1 / y) == 0

    labels = ["s", "v", "u", "w", "k"]
    support = {
        "s": {"H_s"}, "v": {"H_v"},
        "u": {"F_0", "F_inf"}, "w": {"F_0", "F_minus1"},
        "k": {"F_inf", "F_minus1"},
    }
    point_support = {
        "P_s0": {"H_s", "F_0"}, "P_v0": {"H_v", "F_0"},
        "P_sinf": {"H_s", "F_inf"}, "P_vminus1": {"H_v", "F_minus1"},
    }

    def intersection_cells(subset):
        shared = set.intersection(*(support[labels[index]] for index in subset))
        cells = sorted(shared)
        for point, incident in point_support.items():
            if all(support[labels[index]] & incident for index in subset) and not shared & incident:
                cells.append(point)
        return cells

    degree_basis = []
    for count in range(1, 6):
        degree_basis.append([(subset, cell) for subset in itertools.combinations(range(5), count) for cell in intersection_cells(subset)])

    def contained(smaller, larger):
        return smaller == larger or smaller in point_support and larger in point_support[smaller]

    differential = []
    for degree in range(4):
        matrix = sp.zeros(len(degree_basis[degree + 1]), len(degree_basis[degree]))
        index = {key: column for column, key in enumerate(degree_basis[degree])}
        for row, (subset, cell) in enumerate(degree_basis[degree + 1]):
            for omitted in range(len(subset)):
                face = subset[:omitted] + subset[omitted + 1:]
                containing = [candidate for candidate in intersection_cells(face) if contained(cell, candidate)]
                assert len(containing) == 1
                matrix[row, index[(face, containing[0])]] += (-1) ** omitted
        differential.append(matrix)
    assert [len(basis) for basis in degree_basis] == [8, 11, 4, 0, 0]
    assert differential[1] * differential[0] == sp.zeros(4, 8)
    assert [matrix.rank() for matrix in differential] == [7, 4, 0, 0]
    cohomology = []
    for degree, basis in enumerate(degree_basis):
        incoming = differential[degree - 1].rank() if degree else 0
        outgoing = differential[degree].rank() if degree < len(differential) else 0
        cohomology.append(len(basis) - incoming - outgoing)
    assert cohomology == [1, 0, 0, 0, 0]
    record = {
        "scope": "New compact exceptional pair and direct-positive-face incidence; no complete simplex filling claim",
        "exceptional_surface": "P1_a x P1_t minus graph t=-1-a",
        "parent_residue": "dt wedge da/(t+1+a)^2",
        "scalar_henneberg_exceptional_residue": {"omega_p": 0, "omega_q": 0},
        "boundary_label_support": {label: sorted(value) for label, value in support.items()},
        "boundary_point_support": {point: sorted(value) for point, value in point_support.items()},
        "cech_basis": [[{"label": [labels[index] for index in subset], "component": cell} for subset, cell in basis] for basis in degree_basis[:3]],
        "cech_differential": [[[int(entry) for entry in row] for row in matrix.tolist()] for matrix in differential[:2]],
        "cech_dimension": [8, 11, 4], "cech_rank": [7, 4], "boundary_cohomology_dimension": cohomology,
        "relative_cohomology": {"H2": "Q(-1)", "other_reduced_degree": 0},
        "chart_transition": {"a": "1/y-1", "b": "y-y^2*h", "lambda_1": "-h dy", "lambda_2": "-b da", "lambda_1_minus_lambda_2": "-dlog y"},
        "check": {"exceptional_parent_residue": True, "scalar_residue_vanishes": True, "two_blowup_chart": True, "residue_boundary_compatibility": True, "global_polar_section_no_spurious_fiber": True, "two_affine_area_form": True, "cech_primitive_transition": True, "labelled_boundary_complex": True},
    }
    path = Path(__file__).with_name("henneberg-incidence.json")
    path.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({"cech_dimension": record["cech_dimension"], "cech_rank": record["cech_rank"], "boundary_cohomology_dimension": cohomology, "check": record["check"]}, indent=2))


if __name__ == "__main__":
    main()
