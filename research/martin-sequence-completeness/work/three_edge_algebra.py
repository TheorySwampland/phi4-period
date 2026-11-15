"""Derive the graph trilinear partial-diagonal invariant formulas exactly."""

from itertools import product
import json
from math import factorial
from pathlib import Path

import sympy as sp


def main():
    p, q, t, u, v, w = sp.symbols("p q t u v w")
    coefficients = [
        sp.Integer(1), p, q, p*q-u*u, t, p*t-v*v, q*t-w*w,
        p*q*t+2*u*v*w-p*w*w-q*v*v-t*u*u,
    ]
    antipodal = [coefficients[i] * coefficients[7-i] for i in range(4)]
    first = sum(antipodal)
    second = sum(antipodal[i] * antipodal[j]
                 for i in range(4) for j in range(i+1, 4))
    parity = (coefficients[0]*coefficients[3]*coefficients[5]*coefficients[6]
              + coefficients[1]*coefficients[2]*coefficients[4]*coefficients[7])
    hyperdeterminant = sp.expand(first*first-4*second+4*parity)
    assert hyperdeterminant == 0

    aa = sp.symbols("A1:5")
    ss = sp.Symbol("S")
    formulas = {}
    for r in range(1, 5):
        powers = [sp.Integer(2), ss]
        for exponent in range(2, r//2+1):
            powers.append(sp.expand(ss*powers[-1]-sp.prod(aa)*powers[-2]))
        expression = 0
        for exponent in range(r//2+1):
            total = r-2*exponent
            for partial in product(range(total+1), repeat=3):
                last = total-sum(partial)
                if last < 0:
                    continue
                counts = (*partial, last)
                term = sp.prod(
                    aa[i]**counts[i] / (
                        factorial(counts[i])*factorial(counts[i]+exponent)
                    ) for i in range(4)
                )
                expression += term*(1 if exponent == 0 else powers[exponent])
        expression = sp.expand(factorial(2*r)*expression)
        symmetric, remainder, mapping = sp.symmetrize(expression, aa, formal=True)
        assert remainder == 0
        e1, e2, e3, e4 = [symbol for symbol, _ in mapping]
        graph_formula = sp.expand(symmetric.subs(ss, e2-e1**2/4))
        formulas[r] = str(graph_formula).replace("s1", "e1").replace("s2", "e2").replace("s3", "e3").replace("s4", "e4")

    output = {
        "purpose": "Exact principal-minor identity and first four graph partial diagonals",
        "symmetric_matrix_variable": ["p", "q", "t", "u", "v", "w"],
        "coefficient": [str(value) for value in coefficients],
        "hyperdeterminant": str(hyperdeterminant),
        "graph_diagonal_formula": formulas,
    }
    path = Path(__file__).with_name("three-edge-algebra.json")
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
