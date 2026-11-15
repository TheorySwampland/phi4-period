# Algebraic independence of zigzag sequence and period families

Research date: 2026-11-15. Status: proposed consequences of the new [Lucas linear-independence theorem](lucas-linear-independence.md), pending independent review. The discrete statement uses no analytic recovery or Mellin interpolation. The meromorphic-function statement additionally uses the analytic results specified below. Neither statement asserts algebraic independence of numerical periods at \(s=1\).

## Linear-independence input

Use the following results from the Lucas/factorial argument.

* Distinct full raw Martin-sequence classes of admissible completed four-regular graphs are linearly independent over \(\mathbb Q(r)\), including relations that vanish only for all sufficiently large positive integers \(r\).
* The same holds over \(\mathbb C(r)\). For a fixed coefficient-degree bound after clearing denominators, the evaluation matrix has rational entries and finitely many columns. A nonzero complex kernel would therefore contain a nonzero rational vector.
* The corresponding homogeneous period families

    \[
    J_G(s)=\frac{\Gamma(2s)}{\Gamma(s)^{m_G}}I_G(s),
    \qquad m_G=2|V(G)|-4,
    \]

    are linearly independent over \(\mathbb C(s)\), one representative per distinct full Martin class, across all graph sizes. This last statement uses the proposed interpolation \(J_G(-r)=J_G(0)M(G^{[r]})\), with \(J_G(0)\ne0\).

The doubled triangle is included as the unit class: its Martin sequence and its \(J\)-family are both identically one.

## Exact functional product

Let \(G_1,G_2\) be admissible graphs with chosen triangles, and let \(G=G_1\#G_2\) be their admissible triangle gluing as in [the product construction](product-gluing.md). Then

\[
\boxed{J_G(s)=J_{G_1}(s)J_{G_2}(s)}
\tag{1}
\]

holds first for \(\Re s>0\), and then as a meromorphic identity.

**Integer-dimensional factorization.** Fix a positive integer \(k\), use dimension \(D=4k\), and give every original edge propagator exponent \(k\). The convergence inequalities are the original primitive cut inequalities scaled by \(k\). By the [Schwinger normalization](dimensional-lift.md), the resulting completed period is \(J_G(k)\).

Fix the three common cut vertices at \(0,e,\infty\), with \(|e|=1\). The interiors of \(G_1\) and \(G_2\) have no edges between them. In the two completed factors, the restored triangle has only its \(0e\) edge left after decompletion at \(\infty\), and that propagator equals one. Thus the integrand and normalized measure of the glued graph separate exactly into the two factor integrals. Absolute convergence permits Fubini, giving

\[
J_G(k)=J_{G_1}(k)J_{G_2}(k)
\qquad(k=1,2,\ldots).
\tag{2}
\]

No noninteger-dimensional Euclidean integration has been used.

**The beta correction.** Vertex count gives

\[
m_G=m_1+m_2-2.
\]

Let \(T\) be the doubled triangle. Its graph Laurent polynomial is

\[
F_T(z)=z+2+z^{-1}=\frac{(1+z)^2}{z},
\]

and its Mellin integral is

\[
B(s):=I_T(s)=
\int_0^\infty\frac{z^{s-1}}{(1+z)^{2s}}\,dz
=\frac{\Gamma(s)^2}{\Gamma(2s)}
\qquad(\Re s>0).
\tag{3}
\]

Equation (2), with the gamma normalizations retained, is therefore

\[
B(k)I_G(k)=I_{G_1}(k)I_{G_2}(k).
\tag{4}
\]

Take all Laurent variables to be disjoint. The two sides of (4) are the Mellin integrals of

\[
F_T(z)F_G(x)
\quad\text{and}\quad
F_{G_1}(y)F_{G_2}(w),
\]

respectively. Both are positive Laurent polynomials with the origin in the interior of their Newton polytopes. Their positive Mellin integrals converge, by product factorization. The compact-moment uniqueness argument in [the Mellin note](mellin-converse.md#integer-mellin-samples-suffice) now upgrades equality at every positive integer to

\[
B(s)I_G(s)=I_{G_1}(s)I_{G_2}(s)
\qquad(\Re s>0).
\tag{5}
\]

Since \(B(s)\) has no zero on that half-plane, the defining gamma factors turn (5) into (1). Uniqueness of meromorphic continuation gives the global identity. This argument uses compact moment determinacy, not a claim that arbitrary holomorphic functions are determined by their values at the positive integers.

For a product of \(q\) factors, iteration yields

\[
J_G(s)=\prod_{i=1}^qJ_{G_i}(s),\qquad
I_G(s)=B(s)^{\,1-q}\prod_{i=1}^qI_{G_i}(s).
\tag{6}
\]

The empty product is represented by \(T\): \(J_T=1\), \(I_T=B\).

The normalization at zero also gives the tropical-factor identity

\[
\mathcal H_G=2^{\,1-q}\prod_{i=1}^q\mathcal H_{G_i},
\tag{7}
\]

because \(J_G(0)=\mathcal H_G/2\). Thus the raw Hepp normalization has a factor \(1/2\) per binary triangle gluing, while \(J\) itself is exactly multiplicative.

## Independent zigzag factor

The [arithmetic construction](arithmetic-converse.md#infinite-independent-martin-family) selects infinitely many completed zigzags \(Z_{n_j}\) with

\[
M(Z_{n_j})=2b_j,\qquad b_j>1\text{ odd},
\]

where the \(b_j\) are pairwise coprime. Consequently the integers \(M(Z_{n_j})\) are multiplicatively independent: a prime dividing \(b_j\) divides none of the other odd parts, so its valuation detects the exponent of the \(j\)-th factor.

Every selected graph has two edge-disjoint triangles. Hence every finite monomial in its Martin sequences, or in its \(J\)-families, is realized by an admissible triangle-product graph. Distinct exponent vectors give different first Martin values and therefore different full Martin classes. The zero exponent vector is the doubled-triangle unit.

## Discrete algebraic independence

Let

\[
\mathbf M_j=\bigl(M(Z_{n_j}^{[r]})\bigr)_{r\geq1}.
\]

Regard these sequences as elements of the ring of complex sequences modulo eventual equality. The field \(\mathbb C(r)\) acts by evaluating rational functions at the positive integers away from their finitely many poles; choices at those exceptional indices do not matter.

**Theorem.** The infinite family \(\{\mathbf M_j\}_{j\geq1}\) is algebraically independent over \(\mathbb C(r)\), and in particular over \(\mathbb Q(r)\).

**Proof.** A polynomial relation involves only finitely many generators and has the form

\[
\sum_{\alpha\in A}R_\alpha(r)
\prod_j M(Z_{n_j}^{[r]})^{\alpha_j}=0
\]

for all sufficiently large integers \(r\), with distinct finite exponent vectors \(\alpha\) and rational functions \(R_\alpha\in\mathbb C(r)\).

For each \(\alpha\), choose a triangle-product realization \(G_\alpha\). Established Martin multiplicativity identifies its full sequence with the displayed monomial. Different \(\alpha\)'s give different Martin classes by the private-prime argument. The discrete linear-independence theorem therefore forces every \(R_\alpha\) to vanish. ∎

This conclusion is purely arithmetic and combinatorial. It does not invoke the proposed density recovery, Mellin-pole calculation, or any conjecture about numerical periods.

## Functional algebraic independence

Put \(\mathcal J_j(s)=J_{Z_{n_j}}(s)\).

**Theorem.** The infinite meromorphic family \(\{\mathcal J_j(s)\}_{j\geq1}\) is algebraically independent over \(\mathbb C(s)\), and in particular over \(\mathbb Q(s)\).

**Proof.** By (1), every monomial \(\prod_j\mathcal J_j^{\alpha_j}\) is \(J_{G_\alpha}\) for the corresponding triangle-product graph. Its Martin class is distinct for each exponent vector, including the unit monomial. A polynomial relation among the \(\mathcal J_j\) would therefore be a forbidden \(\mathbb C(s)\)-linear relation among these distinct homogeneous period families. ∎

Equivalently, the proposed interpolation gives

\[
\mathcal J_j(-r)=\mathcal J_j(0)M(Z_{n_j}^{[r]}),
\qquad\mathcal J_j(0)\ne0.
\]

Evaluating a putative meromorphic polynomial relation at all sufficiently large negative integers would yield a nonzero polynomial relation over \(\mathbb C(r)\) among the \(\mathbf M_j\), after the invertible rescaling by \(\mathcal J_j(0)\). The discrete theorem excludes it. This gives the same functional conclusion directly from interpolation.

In particular, the field generated by these homogeneous period families has infinite transcendence degree over \(\mathbb Q(s)\). The graph-size-dependent gamma normalization is part of the statement; no corresponding independence claim for arbitrary unnormalized Mellin families is inferred merely by dropping it.

## Specialization is a separate question

At \(s=1\),

\[
\mathcal J_j(1)=P(Z_{n_j}),
\]

the numerical odd-zeta periods studied in the arithmetic note. Algebraic independence of the meromorphic functions does not imply algebraic independence, or even pairwise distinctness, of their values at this single point.

For an elementary illustration, \(e^s\) and \(e^{s^2}\) are algebraically independent over \(\mathbb C(s)\): after clearing denominators in a putative relation, the term with largest quadratic exponential rate, then largest linear exponential rate, dominates as \(s\to+\infty\). Yet the two functions have the same value \(e\) at \(s=1\). These are not graph families; the example only separates the functional and numerical logical claims.

The new independence theorems therefore strengthen the structure of full Martin and homogeneous period families. They do not settle the original converse from equality of the single physical period.
