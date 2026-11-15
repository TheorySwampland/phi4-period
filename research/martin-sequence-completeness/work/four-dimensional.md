# Four dimensional identity and an excess degree recurrence

Research date: 2026-11-15. No admissible counterexample was obtained. The useful positive result is an exact weighted-Martin relation obtained by partially pairing a vertex of excess degree two. Applied to the exceptional eight-loop slide, it gives an all-index telescoping formula. The elementary electrical and uniqueness transformations considered below do not provide a dimension-four-only equality of two admissible periods.

## Excess degree identity

For distinct vertices \(i,j\) adjacent to a distinguished vertex \(x\), write

\[
T_{ij}=+xi+xj-ij
\]

for the formal change of edge multiplicities. Let \(K\) be a loopless multigraph on at least four vertices in which \(x\) has degree \(2k+2\) and every other vertex has degree \(2k\). Write \(m_i\) for the multiplicity of \(xi\). Then

\[
\boxed{\quad
S_i=\sum_{\substack{j\ne i\\m_j>0}}m_j\,M(K-T_{ij})
\quad\text{is independent of }i\text{ whenever }m_i>0.
\quad}
\tag{1}
\]

Each graph in the sum is \(2k\)-regular. Here \(K-T_{ij}\) removes one edge \(xi\) and one edge \(xj\), and adds one edge \(ij\); this operation is defined even if \(ij\) was absent.

**Proof.** Fix one labeled half-edge \(h=xi\) at \(x\). Pair it with any other half-edge, smooth that pair, and retain \(x\). The resulting graph is \(2k\)-regular. Expanding its Martin invariant at the remaining \(2k\) half-edges of \(x\) completes the partial pairing to a full pairing of the original \(2k+2\) half-edges. Every full pairing occurs exactly once, since its partner of \(h\) is determined. The total therefore does not depend on which half-edge \(h\) was fixed first. Partners ending at the same vertex \(i\) create a self-loop and contribute zero. Partners ending at \(j\ne i\) give the same unlabeled graph in \(m_j\) ways. This proves (1). ∎

This uses only the defining Martin recursion. It does not depend on a dimensionally regularized integration-by-parts identity or on the proposed analytic recovery theorem.

For example, let \(G\) be a simple four-regular graph, let \(a,b,c,d\) be the neighbors of \(x\), and suppose \(ab\) is an edge. For every \(r\geq1\), put

\[
K=rG+T_{ab},\qquad Q_{ij}=K-T_{ij}.
\]

Here \(rG\) denotes uniform edge multiplicity \(r\). The graph \(K\) has degree \(4r+2\) at \(x\) and degree \(4r\) elsewhere, and all its multiplicities are nonnegative. Its four spoke multiplicities are \(r+1,r+1,r,r\). Subtracting (1) for \(i=a\) and \(i=b\) gives

\[
M(Q_{ac})+M(Q_{ad})=M(Q_{bc})+M(Q_{bd}).
\tag{2}
\]

The full weighted row identities also relate \(M(rG)=M(Q_{ab})\) to the other \(M(Q_{ij})\). At \(r=1\), every nontrivial \(Q_{ij}\) retains at least one doubled spoke from \(T_{ab}\), so these auxiliary graphs are outside the primitive graph domain. Equation (2) is useful as a relation between weighted cores, not itself a counterexample or a new equality of admissible periods.

## Exceptional slide interpolation

Use the edge labels of [the exceptional geometry note](exceptional-geometry.md). For the \(P_{8,30}\) to \(P_{8,36}\) replacement, set

\[
x=3,\qquad A=\{9,10\},\quad B=\{1,8\},\quad C=\{2,6\},
\]

and define, for \(0\leq t\leq r\),

\[
G_t=rG_{30}+t(T_A-T_B).
\]

All these graphs are \(4r\)-regular with nonnegative integral multiplicities. The endpoints are \(rG_{30}\) and a relabeling of \(rG_{36}\). For \(0\leq t<r\), let

\[
K_t=G_t+T_A.
\]

Its six spoke multiplicities at \(x\) are \(t+1\) on \(A\), \(r-t\) on \(B\), and \(r\) on \(C\). The edge \(9\,10\) has multiplicity \(r-t-1\), so the indicated range ensures nonnegativity.

Write \(M_t=M(G_t)\), and define

\[
C_{UV}(t)=\sum_{i\in U,\ j\in V}M(K_t-T_{ij}),
\qquad
D(t)=C_{AC}(t)-C_{BC}(t).
\]

Summing the two anchored row identities (1) over \(i\in A\), then subtracting their sum over \(i\in B\), gives

\[
2(t+1)M_t-2(r-t)M_{t+1}
+(r-2t-1)C_{AB}(t)+rD(t)=0.
\tag{3}
\]

The internal \(A\) pair contributes \(2(t+1)M_t\), the internal \(B\) pair contributes \(2(r-t)M_{t+1}\), and the cross-pair multiplicities give the remaining coefficients. Thus (3) is exact for every positive integer \(r\) and every \(0\leq t<r\).

Set

\[
\eta_t=\frac{\binom rt}{t+1}
=\frac{\binom{r+1}{t+1}}{r+1},\qquad
E_t=(r-2t-1)C_{AB}(t)+rD(t).
\]

Multiplication by \(\eta_t\) makes the first two terms in (3) telescope:

\[
\boxed{\quad
M(rG_{30})-M(rG_{36})
=-\frac12\sum_{t=0}^{r-1}\eta_tE_t.
\quad}
\tag{4}
\]

In particular, reflection antisymmetry \(E_t=-E_{r-1-t}\) would suffice to prove the exceptional all-index identity, since \(\eta_t=\eta_{r-1-t}\). The weaker requirement that the weighted sum in (4) vanishes is exactly equivalent to that identity.

An initially tempting stronger route was to prove \(C_{AB}\) reflection-even and \(D\) reflection-odd separately. The [slide interpolation calculation](slide-interpolation.json) from the weighted-symmetry branch disproves both assertions already at \(r=2\):

\[
\begin{aligned}
C_{AB}(0)&=2541640679424,& C_{AB}(1)&=2549131444224,\\
D(0)&=-220869033984,&D(1)&=224614416384.
\end{aligned}
\]

Also \(M_t\) is not constant: its three values are \(590728495104,820339900416,590728495104\). The [next discriminating calculation](slide-reflection.json) also disproves reflection symmetry at \(r=3\):

\[
M(G_1)-M(G_2)=-1432710568597304770560\ne0.
\]

Consequently the combined pointwise antisymmetry \(E_t=-E_{r-1-t}\) does not supply a general proof either. The exact recurrence remains valid. The remaining target is the binomial-weighted total cancellation in (4), which must mix the auxiliary families and need not hold term by term.

## Completed integration by parts

Schnetz's [Seven loops \(\phi^4\)](https://arxiv.org/abs/2212.03663), published as [Phys. Rev. D 107, 036002](https://doi.org/10.1103/PhysRevD.107.036002), equation (35), organizes completed integration-by-parts relations using triangle changes \(T_{ij}\). In propagator exponents, rather than the paper's weights divided by \(\lambda=D/2-1\), these changes are by \(+1,+1,-1\). Starting from a completed graph, first subtract \(T_{ab}\), then add \(T_{ij}\). The radial exponents of the intermediate star sum to \(D-2\), and weighted sums of the resulting integrals are independent of the chosen row \(i\).

The shifts stay equal to \(1\) as \(D\) changes. They do not become \(s\) under \(D=4s\). Thus these relations act on heterogeneously shifted families and are not automatically covered by the uniform integer-dimension criterion.

There is nevertheless a direct convergence obstruction to the simplest application. At \(D=4\), begin with an admissible simple four-regular graph and choose \(a,b\) among the four neighbors \(a,b,c,d\) of \(x\). After subtracting \(T_{ab}\), the radial exponents are

\[
(\nu_a,\nu_b,\nu_c,\nu_d)=(0,0,1,1).
\]

Every term with a nonzero coefficient \(\nu_j\) in the row sum adds a unit to either the \(xc\) or \(xd\) propagator. It therefore has a squared propagator, whose local collision integral behaves as

\[
\int_0^\epsilon \rho^{3}\rho^{-4}\,d\rho
=\int_0^\epsilon\frac{d\rho}{\rho}.
\]

It is logarithmically divergent. The unchanged primitive graph is the term \(ij=ab\), but its row coefficient is zero at \(D=4\). One must not turn this into an identity of separately convergent primitive periods by discarding divergent terms or products of a vanishing coefficient with a divergent integral.

Allowing initially absent, zero-weight edges can produce degree-preserving two-switches among the net graphs at \(D=4\), but the accompanying doubled-spoke terms still require a common regularization and cancellation. Isomorphism of only the net weighted graphs at \(s=1\) is insufficient: their exponent deformations can differ, and a first-order difference can multiply a pole to leave a finite term.

The source labels its noninteger-dimensional extension conjectural; the present note does not promote that extension to a theorem. The exact discrete relation (1) supplies a useful analogue without any regulator assumption.

## Electrical change of variables

Let a three-star have conductances \(a,b,c>0\), and put \(S=a+b+c\). Its electrical triangle conductances are

\[
g_{12}=\frac{ab}{S},\qquad
g_{13}=\frac{ac}{S},\qquad
g_{23}=\frac{bc}{S}.
\]

This is a positive rational bijection, with inverse

\[
a=\frac{g_{12}g_{13}+g_{12}g_{23}+g_{13}g_{23}}{g_{23}},
\]

and cyclic analogues. Its logarithmic Jacobian has determinant \(-1\). Indeed, the derivative matrix is \(B-\mathbf1q^T\), where

\[
B=\begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix},
\qquad q=\frac1S(a,b,c)^T.
\]

Since \(\det B=-2\), \(B^{-1}\mathbf1=\frac12\mathbf1\), and \(q^T\mathbf1=1\), the determinant lemma gives \(-2(1-\frac12)=-1\).

The matrix-tree theorem and Schur complement give

\[
\tau_Y(a,b,c,z)=S\,\tau_\Delta(g_{12},g_{13},g_{23},z).
\]

For the Laurent expression \(\mathcal F=\tau^2/\prod_e y_e\), this becomes

\[
\mathcal F_Y=\frac{abc}{S}\,\mathcal F_\Delta.
\tag{5}
\]

A single star-to-triangle step changes the rank, so the multiplier in (5) cannot simply be omitted. However, every composition of these transformations preserves logarithmic volume up to sign and is homogeneous under common scaling. It therefore also preserves the induced projective logarithmic measure.

Consequently, if such a composition directly identifies the physical differential forms of two admissible graphs,

\[
\frac{d\log y}{F_1(y)}
=\left|\phi^*\frac{d\log z}{F_2(z)}\right|,
\]

then \(F_1=F_2\circ\phi\), and the same identity holds with either denominator raised to every \(s>0\). Bare electrical substitutions cannot supply a genuinely dimension-four-only counterexample by pointwise equality of forms. A nontrivial integration, integration by parts, or numerator cancellation would have to supply the missing mechanism.

## Uniqueness obstruction

The convergent scalar position-space star–triangle relation requires three propagator exponents \(\alpha_1+\alpha_2+\alpha_3=D\), with \(0<\alpha_i<D/2\) for local integrability at the three distinct endpoints. In dimension four there is no positive integral triple satisfying these conditions: each exponent would have to be \(1\), whose sum is only \(3\). The only positive integral partition of \(4\) into three parts is a permutation of \((2,1,1)\), and its exponent-two endpoint is logarithmically divergent.

Likewise a convergent two-valent chain in dimension four needs \(0<\alpha,\beta<2\) and \(\alpha+\beta>2\); no positive integral pair satisfies these conditions. Thus ordinary convergent chain and unique-star elimination cannot even begin from unit-edge data in this dimension. Analytic regularization and finite-part manipulations are additional operations, not automatic equalities of primitive periods.

The general uniqueness framework is described in [Preti, STR](https://arxiv.org/abs/1811.04935). The elementary convergence exclusions above follow directly from radial power counting. Brown's [parametric star–triangle relation](https://arxiv.org/abs/0910.0114), Lemma 41, likewise retains extra graph-polynomial factors in dimension four; it is not an unweighted period identity.

## A genuinely special two-edge kernel

There is a concrete place where a dimension-four-only mechanism could enter. For positive coefficients \(a,b,c,d\),

\[
\int_0^\infty\!\!\int_0^\infty
\frac{dx\,dy}{(axy+bx+cy+d)^2}
=L(ad,bc),\qquad
L(A,B)=\frac{\log(A/B)}{A-B},
\tag{6}
\]

with the continuous value at \(A=B\). At general Mellin exponent, the same integration instead gives

\[
\mathrm B(s,s)^2(ad)^{-s}
{}_2F_1\!\left(s,s;2s;1-\frac{bc}{ad}\right).
\tag{7}
\]

Thus using a special logarithm identity after (6), rather than a rational change preserving the original logarithmic form, need not preserve (7). For example, for any positive integer \(q\),

\[
L(A,B)
=L\!\left(
\frac{qA^q}{A^{q-1}+A^{q-2}B+\cdots+B^{q-1}},
\frac{qB^q}{A^{q-1}+A^{q-2}B+\cdots+B^{q-1}}
\right).
\tag{8}
\]

The ratio on the right is \((A/B)^q\), and its difference is \(q(A-B)\), which proves the identity. Equation (8) is a kernel identity, not a graph-period counterexample.

For a graph polynomial expanded in two edges, the Dodgson relation makes \(bc-ad\) a polynomial square. The initial nonsquare-\(q\) obstruction can now be strengthened: [the Dodgson ratio argument](dodgson-ratio.md) proves that a nonconstant graph ratio \(ad/(bc)\) is never a constant multiple of a proper rational power. Thus (8) cannot produce a second nondegenerate graph coefficient pair for any integer \(q\geq2\), including \(q=4\). The same note classifies rational-prefactor identities between two such logarithmic kernels, allowing birational background changes: their ratios must agree or be reciprocal. Identities involving a further integration, a sum of kernels, or a variable common rescaling with a compensating Jacobian remain outside this exclusion.

## Gram and contact boundary

The parallel [Gram-identity exploration](gram-identity.md) proves that no nontrivial binomial relation between distance monomials can hold pointwise in four-dimensional configurations. It also identifies an explicit numerator obstruction in the complete three-dimensional space of published eight-point conformal Gram relations. The genuinely dimension-four harmonic identity produces a six-valent contact vertex after contraction, so further cancellation is needed to return to the four-regular primitive class. These results rule out the simplest Gram or single-contact shortcut; they do not rule out a longer regulated identity.
