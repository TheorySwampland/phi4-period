# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Tree supports and the rational coordinates used on the positive sectors."""
from collections import Counter
from itertools import combinations
import json

import sympy as sp

from modular import E, V, T, forest


def is_tree(edges):
    # Called only on sets of eight distinct edges of a nine-vertex graph.
    seen = {1}
    while True:
        adjacent = {b for a, b in edges if a in seen} | {a for a, b in edges if b in seen}
        if adjacent <= seen:
            return seen == V
        seen.update(adjacent)


def tree_supports():
    k, p, q, r = forest()
    a = p.diff(T[4])
    # Key = variables among the first three in the complementary monomial.
    expected = {(1, 2, 3): a, (1, 2): p + q, (1, 3): p + r, (2, 3): q + r,
                (1,): k, (2,): k, (3,): k}
    actual = Counter()
    for tree in combinations(range(1, 17), 8):
        if is_tree([E[i - 1] for i in tree]):
            key = tuple(i for i in range(1, 4) if i not in tree)
            powers = tuple(int(i not in tree) for i in range(4, 17))
            actual[key, powers] += 1
    assert actual == Counter({(key, power): int(coeff) for key, poly in expected.items()
                              for power, coeff in poly.items()})
    assert len(actual) == 3785 and max(actual.values()) == 1
    assert a*k == p*q + p*r + q*r
    return {"tree_count": len(actual), "terms_A_p_q_r_k": list(map(len, (a, p, q, r, k))),
            "degree_three_vertices": sorted(v for v in V if sum(v in e for e in E) == 3)}


def coordinates():
    # Identities of forms in the fibre, holding the base variables fixed.
    p, q, r, L, U, s, t = sp.symbols("p q r L U s t", positive=True)
    H = (p*q + p*r + q*r)/L
    lam, mu = q/p, r/p
    N, D = lam + (lam + 1)*t, (1 + t)*s + t
    xi, eta, w = p/(L*U), N/D, 1 + 1/N
    assert sp.cancel(w.subs(t, mu) - 1 - p**2/(L*H)) == 0
    assert sp.cancel(eta.subs(s, lam) - 1) == 0
    assert sp.cancel(sp.diff(w, t)/w + 1/((1 + t)*N)) == 0
    jac = sp.Matrix([xi, eta, w]).jacobian([U, s, t]).det()
    assert sp.cancel(jac/(w*L*p) + 1/(L**2*U**2*D**2)) == 0
    X, Y, Z = sp.symbols("X Y Z")
    shifted = [X+p/L, Y+q/L, Z+r/L]
    quadratic = L*sum(a*b for a, b in combinations(shifted, 2))
    assert sp.cancel(quadratic - (L*(X*Y + X*Z + Y*Z)
                                  + (q+r)*X + (p+r)*Y + (p+q)*Z + H)) == 0
    return {"jacobian_sign_shifted": -1, "jacobian_sign_with_inversion": 1}


def prime_two():
    """Diagonal coefficients of the three Ap_i at the star of vertex one."""
    edges = [edge for edge in E if 1 not in edge]

    def terminal_labels(subgraph):
        labels = {v: v for v in V if v != 1}
        for a, b in subgraph:
            source, target = labels[a], labels[b]
            if source == target:
                return None
            labels = {i: source if v == target else v for i, v in labels.items()}
        return [labels[i] for i in (4, 3, 2)]

    counts = [0, 0, 0]
    trees = 0
    for tree in combinations(edges, 7):
        if terminal_labels(tree) is None:
            continue
        trees += 1
        labels = terminal_labels(set(edges) - set(tree))
        if labels is not None:
            for i, value in enumerate(labels):
                counts[i] += int(labels.count(value) == 1)
    assert trees == 639 and counts == [63, 73, 183]
    return {"star_tree_count": trees, "terminals": [4, 3, 2], "prime_two_counts": counts}


def last_coordinate():
    # An independent expansion of the final three-variable polynomial.
    x, y, u, z = sp.symbols("x y u z")
    gamma = (1 + z)*u + z
    R = y**2*z*(1 + x + u*x) + x*(1 + y)*(1 + gamma*x*y + x + u*x + z*y + u*y)
    P = sp.expand((1 + z)*R.subs(u, 0) - z*R.diff(u))
    a, b, c = 1 + (1 + z)*y, 1 + x, z
    J = b*(a+c)*(a*c+b) - a*(b+c)*(c+1)
    det = sp.Matrix([a, b, c]).jacobian([x, y, z]).det()
    assert sp.expand((1 + z)*P - J) == 0
    assert det == -(1 + z)
    # Recreate the printed polynomial in an unambiguous variable order.
    polynomial = sp.Poly(P, x, y, z)
    assert polynomial.coeff_monomial(x*y**2*z**2) == 1
    return {"powers_xyz": [list(power) for power, coeff in polynomial.terms() if coeff],
            "coefficients": [int(c) for c in polynomial.coeffs()]}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    print(json.dumps({**tree_supports(), **coordinates(), **prime_two(), **last_coordinate()},
                     separators=(",", ":")))
