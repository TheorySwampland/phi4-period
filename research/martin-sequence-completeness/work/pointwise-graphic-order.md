# Pointwise graph-polynomial incomparability

Research date: 2026-11-15. This applies a published binary-matroid weak-map theorem to the pointwise-ordering strategy in [the monotonicity note](monotonicity-limit.md). For primitive graph polynomials with a fixed edge identification, global pointwise order is possible only when the polynomials are identical. This does not order their integrated periods or rule out comparisons after partial integration.

## Pointwise order detects basis inclusion

Let \(M,N\) be matroids of the same rank \(h\) on the same finite ground set, with coefficient-one basis polynomials

\[
B_M(x)=\sum_{S\in\mathcal B(M)}x^S,\qquad
B_N(x)=\sum_{S\in\mathcal B(N)}x^S.
\]

If \(\mathcal B(M)\subseteq\mathcal B(N)\), then \(B_M(x)\leq B_N(x)\) for every positive \(x\).

Conversely, suppose a basis \(S\) of \(M\) is absent from \(N\). Set \(x_e=t\) for \(e\in S\), and \(x_e=1\) for the other elements. The monomial \(x^S=t^h\) occurs in \(B_M\). Every basis monomial of \(N\) contains at most \(h-1\) elements of \(S\), so

\[
\frac{B_M(x(t))}{B_N(x(t))}
\geq \frac{t}{|\mathcal B(N)|}\longrightarrow\infty.
\tag{1}
\]

Therefore a global bound \(B_M\leq C B_N\), for any fixed finite \(C>0\), already forces \(\mathcal B(M)\subseteq\mathcal B(N)\).

In particular,

\[
B_M\leq B_N\text{ on the positive orthant}
\quad\Longleftrightarrow\quad
\mathcal B(M)\subseteq\mathcal B(N).
\tag{2}
\]

The equal-degree assumption matters. All graph comparisons below have a common edge count and half-degree.

## Published binary rigidity

D. Lucas's rank-preserving weak-map theorem implies that two connected binary matroids of the same rank cannot have properly nested basis sets. The version needed here is stated as Theorem 7.1 on journal page 327 in [Geelen–Oxley–Vertigan–Whittle, “Weak Maps and Stabilizers of Classes of Matroids,” Advances in Applied Mathematics 21 (1998), 305–341](https://homepages.ecs.vuw.ac.nz/~whittle/pubs/weak_maps_and_stabilizers.pdf#page=23). That paper attributes the result to D. Lucas, “Weak maps of combinatorial geometries,” Transactions of the AMS 206 (1975), 247–279.

In the language of (2), if \(M,N\) are connected binary matroids and \(\mathcal B(M)\subseteq\mathcal B(N)\), then \(M=N\). This is a source theorem, not a new theorem claimed by this exploration.

Combining it with (1) proves:

**Corollary.** For two distinct connected binary matroids of the same rank on an identified ground set,

\[
\sup_{x>0}\frac{B_M(x)}{B_N(x)}=\infty,
\qquad
\inf_{x>0}\frac{B_M(x)}{B_N(x)}=0.
\tag{3}
\]

Indeed, neither basis set contains the other, so one monomial ray gives each extreme. Homogeneity allows either ray to be normalized to any fixed projective gauge.

## Primitive graph consequence

For a primitive completed four-regular graph, the cycle matroid of a decompletion is connected and binary. Its dual has the same properties, and its basis polynomial is the Kirchhoff polynomial \(\Psi\) used in the period integral. Connectedness is part of the [graph bridge](graph-bridge.md); the doubled-triangle unit gives the connected two-element matroid as the smallest case.

Choose two graphs of the same size and fix a bijection between the decompletion edges. Then precisely one of the following occurs:

* Their labelled basis sets coincide, so the two Kirchhoff polynomials are identical.
* Their polynomial ratio is unbounded both above and below on the positive projective domain.

In the first case, the period integrals and every normalized diagonal coefficient agree by the literal polynomial identity. In the second, neither polynomial, Laurent integrand, or reciprocal period integrand has a global pointwise ordering, even after multiplication by a finite positive constant.

Thus the sufficient pointwise criterion in the monotonicity note yields no strict comparison between genuinely different primitive graphic basis polynomials under a fixed edge identification. Permuting edge labels does not change the statement: apply it after each chosen permutation.

## Relation to the matroid test

The coefficient-one rank-three classification can use proper basis inclusion because several of its matroids are nonbinary. There is no contradiction with their strict period ordering. The binary restriction sharply separates that ordering mechanism from a possible general graph proof.

The conclusion is about the original polynomial integrands and ordinary edge identifications. It does not exclude ordering after integrating selected variables, nonlinear changes of variables, conditional expectation, graph-specific contour identities, or other comparisons between the resulting measures. It also does not say that distinct graphs have unequal periods: graph symmetries can relate integrals whose pointwise ratios cross.

No graph enumeration or numerical integration is used in this note.
