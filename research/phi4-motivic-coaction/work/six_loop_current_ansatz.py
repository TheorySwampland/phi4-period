"""Exact finite jet algebra for the six-loop current ansatz.

Run with uv run --no-project --with sympy==1.14.0 python <script>.
Only universal first-jet identities modulo the three Laplace equations are tested.
"""

import itertools
import json
from pathlib import Path

import sympy as s


def exponent_vector(maximum_degree):
    return [exponent for exponent in itertools.product(range(maximum_degree + 1), repeat=3) if sum(exponent) <= maximum_degree]


def polynomial_current(degree, F, w):
    powers = exponent_vector(degree)
    monomials = [s.prod(variable**power for variable, power in zip(F, exponent)) for exponent in powers]
    unknown = s.symbols(f"a0:{3 * len(monomials)}")
    A = [sum(unknown[i * len(monomials) + j] * monomial for j, monomial in enumerate(monomials)) for i in range(3)]
    equations = []
    for i in range(3):
        for j in range(i, 3):
            target = 6 * w if (i, j) == (1, 2) else 0
            polynomial = s.Poly(s.diff(A[i], F[j]) + s.diff(A[j], F[i]) - target, *F)
            equations.extend(polynomial.coeffs())
    matrix, right = s.linear_eq_to_matrix(equations, unknown)
    rank = matrix.rank()
    augmented = matrix.row_join(right).rank()
    return {
        "coefficient_degree_bound": degree,
        "unknown_count": len(unknown),
        "equation_count": len(equations),
        "rank": rank,
        "augmented_rank": augmented,
        "homogeneous_solution_dimension": len(unknown) - rank,
        "only_affine_killing_freedom": len(unknown) - rank == 6,
    }


def main():
    F = s.symbols("F1 F2 F3")
    w, V, G23 = s.symbols("F0 V G23")
    ell = s.symbols("ell")
    finite = [polynomial_current(degree, F, w) for degree in range(1, 5)]
    low_target = -12 * V * w * (F[0] * F[2] + F[1]**2) + 6 * w * G23
    green_divergence = 3 * w * (F[2] * (-4 * V * F[0]) + F[1] * (-4 * V * F[1]) + 2 * G23)
    full_target = F[0]**4 + 16 * w * F[0]**2 * F[1] + low_target
    residual = s.expand(full_target - green_divergence)
    checks = {
        "green_current_low_degree_part": s.expand(green_divergence - low_target) == 0,
        "residual_is_requested_high_degree_part": s.expand(residual - F[0]**4 - 16 * w * F[0]**2 * F[1]) == 0,
        "quadratic_ansatz_cannot_supply_quartic_coefficient": s.Poly(residual, *F).coeff_monomial(F[0]**4) == 1,
        "finite_system_affine_only": all(row["only_affine_killing_freedom"] and row["rank"] == row["augmented_rank"] for row in finite),
    }
    lowering = lambda polynomial: s.expand(F[0] * s.diff(polynomial, F[1]) / 2 + F[1] * s.diff(polynomial, F[2]) / 3)
    quartic = [s.prod(variable**power for variable, power in zip(F, exponent)) for exponent in exponent_vector(4) if sum(exponent) == 4]
    horizontal = []
    nilpotent = True
    for monomial in quartic:
        term = monomial
        solution = 0
        for n in range(9):
            solution += ell**(2 * n) * term / (4**n * s.factorial(n))
            term = lowering(term)
        nilpotent = nilpotent and term == 0
        horizontal.append(s.expand(2 * s.diff(solution, ell) - ell * lowering(solution)) == 0)
    checks["quartic_lowering_nilpotence"] = nilpotent
    checks["quartic_radial_homogeneous_normal_form"] = all(horizontal)
    particular = ell * F[0]**4 / 2
    checks["quartic_radial_particular"] = s.expand(2 * s.diff(particular, ell) - ell * lowering(particular) - F[0]**4) == 0
    checks["simple_pole_residue_constant_nonzero"] = 16 * F[0]**2 * F[1] != 0
    assert all(checks.values()), checks
    output = {
        "scope": "Universal currents B(z,F)+sum A_i(z,F) grad F_i, using only Laplace equations; not all actual ladder identities",
        "sympy": s.__version__,
        "finite_linear_system": finite,
        "check": checks,
        "unmatched_residual": str(residual),
        "radial_extension": {
            "coefficient_field": "K(r,ell), with delta=r*d/dr+2*d/dell and K a field of rational direction parameters",
            "ladder_degree_bound": 4,
            "quartic_normal_form": "H4=ell*F1^4/2+exp(ell^2*N/4) C4, N=F1*dF2/2+F2*dF3/3",
            "required_simple_pole_residue": "16*F1^2*F2+ell*dH4/dF1=0",
            "obstruction": "The constant term in ell of the required residue is nonzero.",
        },
        "conclusion": "Neither the stated universal first-jet current nor the degree-at-most-four rational-position radial correction can produce the target using their respective formal differential rules.",
    }
    Path(__file__).with_name("six-loop-current-ansatz.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
