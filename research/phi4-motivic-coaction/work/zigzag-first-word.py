"""Finite word-polynomial checks for the first appended ladder."""

import json
from pathlib import Path

import sympy as sp


def main():
    z, q, lz, lq = sp.symbols("z q lz lq")
    a = sp.symbols("a1:5")
    b = sp.symbols("b1:5")
    L = lz + lq
    phi1 = 2 * (a[1] - b[1]) - L * (a[0] - b[0])
    phi2 = (
        6 * (a[3] - b[3])
        - 3 * L * (a[2] - b[2])
        + L**2 * (a[1] - b[1]) / 2
    )

    def derivative(expr, variable, logarithm, letters):
        value = sp.diff(expr, variable) + sp.diff(expr, logarithm) / variable
        value += sp.diff(expr, letters[0]) / (1 - variable)
        for index in range(1, 4):
            value += sp.diff(expr, letters[index]) * letters[index - 1] / variable
        return sp.expand(value)

    mixed = derivative(derivative(phi2, q, lq, b), z, lz, a)
    differential_residual = sp.factor(mixed + phi1 / (z * q))
    monodromy_residual = sp.expand(
        lz**3 + lq**3
        - sp.Rational(3, 2) * L * (lz**2 + lq**2)
        + L**3 / 2
    )
    checks = {
        "mixed_differential": str(differential_residual),
        "anti_diagonal_monodromy_at_one": str(monodromy_residual),
    }
    assert all(value == "0" for value in checks.values()), checks
    report = {
        "scope": "Finite differential/monodromy polynomials; framing is proved in zigzag-first-append.md.",
        "checks": checks,
        "check_count": len(checks),
        "all_passed": True,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"checks": len(checks), "all_passed": True}))


if __name__ == "__main__":
    main()
