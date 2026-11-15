"""Small exact checks for the new twin-weight quadrature representation.

This checks the scalar weight only, never a graph Martin prefix. The integral
is evaluated using exact arcsine moments, without numerical quadrature.
"""

from fractions import Fraction
from math import comb, factorial
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def polynomial(n):
    result = [Fraction(0) for _ in range(n+1)]
    for j in range(n//2+1):
        result[n-2*j] = Fraction(comb(n, 2*j)*comb(2*j, j), 4**j)
    return result


def multiply(a, b):
    result = [Fraction(0) for _ in range(len(a)+len(b)-1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def arcsine_value(r, A, B, C):
    product = multiply(multiply(polynomial(A), polynomial(B)), polynomial(C))
    return 4**r*sum(value*Fraction(comb(i, i//2), 2**i)
                   for i, value in enumerate(product) if i % 2 == 0)


def original(r, A, B, C):
    return sum(comb(A, a)**2*comb(B, b)**2*comb(C, r-a-b)**2
               for a in range(A+1) for b in range(B+1)
               if 0 <= r-a-b <= C)


def main():
    checked = 0
    legendre_checked = 0
    for r in range(4):
        for A in range(2*r+1):
            for B in range(2*r-A+1):
                C = 2*r-A-B
                assert arcsine_value(r, A, B, C) == original(r, A, B, C)
                checked += 1
        for j in range(r+1):
            direct = sum((-1)**(r-k)*comb(2*r-2*j, r-k)*comb(2*j, k)**2
                         for k in range(2*j+1) if 0 <= r-k <= 2*r-2*j)
            closed = Fraction((-1)**(r+j)*factorial(2*j)*factorial(r+j)*factorial(2*r-2*j),
                              factorial(j)**2*factorial(r-j)*factorial(r)**2)
            assert direct == closed
            legendre_checked += 1
    result = {'purpose': 'Bounded exact scalar-identity check, not a graph invariant prefix',
              'maximum_r': 3, 'convolution_cases': checked,
              'legendre_functional_cases': legendre_checked,
              'all_equal': True, 'example': {'r': 3, 'A': 2, 'B': 2, 'C': 2, 'H': original(3, 2, 2, 2)}}
    (WORK/'twin-weight-quadrature.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
