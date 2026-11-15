# A polynomial certificate system for Martin identities

Research date: 2026-11-15. This note turns the excess-degree relation into differential operators on a finite polynomial space. It supplies a sufficient algebraic certificate for an exceptional all-index identity, proves that the operators determine the invariant up to scale on four vertices for every degree, and computes several further finite-dimensional ranks. It does not produce the required all-index certificate on ten vertices.

## Exponential generating polynomial

Fix \(n\geq4\) and \(k\geq1\). Use one variable \(z_{ij}=z_{ji}\) for each unordered pair of distinct vertices. For a nonnegative integer array \(a=(a_{ij})\), write

\[
\deg_i(a)=\sum_{j\ne i}a_{ij},\qquad
a!=\prod_{i<j}a_{ij}!,\qquad
z^a=\prod_{i<j}z_{ij}^{a_{ij}}.
\]

Let \(G_a\) be the corresponding loopless multigraph and define the finite polynomial

\[
\mathcal F_{n,k}(z)=
\sum_{\deg_i(a)=2k\ \forall i}
\frac{M(G_a)}{a!}z^a.
\tag{1}
\]

In particular,

\[
\left(\sum_{j\ne i}z_{ij}\partial_{ij}\right)\mathcal F_{n,k}
=2k\,\mathcal F_{n,k}.
\tag{2}
\]

Set \(\partial_{ii}=0\). This is a convention excluding loop variables, not a statement that a full diagonal derivative vanishes.

## Pointed differential equation

For pairwise distinct vertices \(x,i,\ell\), put

\[
\mathcal D_{x;i,\ell}
=\sum_{j\ne x}
z_{xj}\bigl(\partial_{x\ell}\partial_{ij}
-\partial_{xi}\partial_{\ell j}\bigr).
\]

**Proposition.**

\[
\mathcal D_{x;i,\ell}\mathcal F_{n,k}=0.
\tag{3}
\]

**Proof.** Define

\[
\mathcal O_{x;i}
=z_{xi}\sum_{j\ne x}z_{xj}\partial_{ij}.
\]

Every monomial in \(\mathcal O_{x;i}\mathcal F_{n,k}\) has vertex degree \(2k+2\) at \(x\) and \(2k\) elsewhere. For an exponent array \(b\) of those degrees, its coefficient, in exponential normalization \(z^b/b!\), is

\[
b_{xi}\sum_{j\ne i,x}b_{xj}
M(G_b-xi-xj+ij).
\]

The [excess-degree identity](four-dimensional.md#excess-degree-identity) makes the sum independent of \(i\) whenever \(b_{xi}>0\). Consequently

\[
\theta_{x\ell}\mathcal O_{x;i}\mathcal F_{n,k}
-\theta_{xi}\mathcal O_{x;\ell}\mathcal F_{n,k}=0.
\]

If either indicated multiplicity is zero, both coefficients are zero, so there is no missing boundary case. Factoring out \(z_{xi}z_{x\ell}\), the two derivatives of the variable coefficients cancel because \(\partial_{i\ell}=\partial_{\ell i}\). The remaining operator is exactly \(\mathcal D_{x;i,\ell}\). Cancellation of the nonzero monomial in the polynomial ring proves (3). ∎

## Adjoint and finite certificate

Use the Fischer pairing

\[
\langle P,F\rangle=P(\partial)F\big|_{z=0}.
\]

Then \(\Lambda_{n,k}(z^a):=\langle z^a,\mathcal F_{n,k}\rangle=M(G_a)\) on the regular-degree monomials. Multiplication and differentiation are adjoint under this pairing. The adjoint of (3) is the first-order operator

\[
\boxed{\quad
\mathcal R_{x;i,\ell}
=\sum_{j\ne x}
\bigl(z_{x\ell}z_{ij}-z_{xi}z_{\ell j}\bigr)\partial_{xj},
\qquad
\Lambda_{n,k}(\mathcal R_{x;i,\ell}P)=0.
\quad}
\tag{4}
\]

The relevant inputs \(P\) have vertex degree \(2k-1\) at \(i,\ell\) and \(2k\) at every other vertex. The operator raises precisely those two deficient degrees by one.

Thus a polynomial identity

\[
P_1-P_2=\sum_{x,i,\ell}\mathcal R_{x;i,\ell}A_{x;i,\ell}
\tag{5}
\]

in the indicated multidegrees certifies \(\Lambda_{n,k}(P_1)=\Lambda_{n,k}(P_2)\). Verification of (5) is ordinary finite polynomial algebra; it does not require evaluation of a Martin invariant.

For a simple four-regular graph \(G\), write \(q_G=\prod_{e\in E(G)}z_e\). Its \(r\)-fold edge duplication is represented by \(q_G^r\), and \(k=2r\). An all-index certificate would therefore be an explicitly proved family

\[
q_{G_{30}}^r-q_{G_{36}}^r
=\sum_{x,i,\ell}\mathcal R_{x;i,\ell}A_{x;i,\ell}(r,z)
\qquad(r\geq1).
\tag{6}
\]

A finite hypergeometric or shift-operator description of the \(A\)'s would be sufficient if its polynomial identity and parameter boundaries were proved. The present note does not assert that such a finite description exists, or that the images in (5) exhaust the Martin kernel for general \(n,k\).

## Congruence geometry

Let \(Z\) be the symmetric zero-diagonal matrix with entries \(z_{ij}\). The vector field \(\mathcal R_{x;i,\ell}\) is the infinitesimal matrix congruence

\[
\dot Z=AZ+ZA^T,\qquad
A_{xi}=z_{x\ell},\quad A_{x\ell}=-z_{xi},
\]

with all other entries of \(A\) zero. Its \(xx\) entry vanishes because the two contributions cancel; every other diagonal entry is also unchanged. Since \(\operatorname{tr}A=0\),

\[
\mathcal R_{x;i,\ell}\det Z=0.
\]

The vector field has zero ordinary divergence. Only derivatives of the \(j=i\) and \(j=\ell\) coefficients can contribute, and these are \(-z_{i\ell}\) and \(+z_{i\ell}\).

These facts explain the integration-by-parts form of (4). They do not imply that a determinant power is itself the Martin generating polynomial: (3) is the adjoint equation, and replacing it with invariance under \(\mathcal R\) would be a different assertion.

## Determinant and logarithm representation

There is an explicit representation of (1) consistent with the source normalization. Let \(C_G(N)\) denote the circuit-partition polynomial. For positive integer \(N\), Gaussian Wick contraction gives the formal identity

\[
\sum_a\frac{C_{G_a}(N)}{a!}z^a
=\det(I-Z)^{-N/2}.
\tag{7}
\]

One way to derive it is to take independent standard \(N\)-component Gaussian vectors \(\phi_i\) and expand
\(\exp(\sum_{i<j}z_{ij}\phi_i\cdot\phi_j)\). At each vertex Wick contraction chooses a pairing, and every resulting circuit supplies a factor \(N\). Each fixed coefficient is polynomial in \(N\), so agreement at all positive integers proves (7) formally in the parameter.

The supplied Panzer–Yeats definition, with source labels “def:Martin-as-diff” and “eq:circuit-pol”, gives for \(k\geq2\)

\[
M(G)=\frac{2(-1)^{k+1}}{(k-1)!(2k)!}
C_G'(2-2k).
\]

The factor follows from \(C_G(N)=N\,\mathfrak m(G,N+2)\) and the zero of \(\mathfrak m\) at \(4-2k\). Differentiating (7) therefore yields

\[
\boxed{\quad
\mathcal F_{n,k}
=\frac{(-1)^k}{(k-1)!(2k)!}
\operatorname{proj}_{(2k,\ldots,2k)}
\left[\det(I-Z)^{k-1}\log\det(I-Z)\right].
\quad}
\tag{8}
\]

The logarithm is its formal expansion at \(Z=0\). The same formula for \(k=1\) follows separately from the fact that a loopless two-regular graph has Martin value one for a single cycle and zero for a disconnected union of cycles.

For a simple four-regular \(G\) on \(n\) vertices, let \(Z_G\) retain only its edge variables. Equation (8) specializes to

\[
M(G^{[r]})
=\frac{(r!)^{2n}}{(2r-1)!(4r)!}
\left[\prod_{e\in E(G)}z_e^r\right]
\det(I-Z_G)^{2r-1}\log\det(I-Z_G).
\tag{9}
\]

The exponential factorial is essential. This full-graph determinant coefficient is a different presentation from the decompleted Kirchhoff diagonal; its normalization must not be interchanged with the latter.

## Four vertices for every degree

**Theorem.** For \(n=4\) and every \(k\geq1\), the quotient of the regular-degree monomial space by the images in (4) has dimension one.

**Proof.** In a regular four-vertex graph, opposite edge multiplicities agree. Let them be \(a,b,c\), with \(a+b+c=2k\), and let \(f_{abc}\) be the values of any linear functional annihilating all the images (4). Put

\[
C_{abc}=\frac{f_{abc}}{a!b!c!},\qquad
H(X,Y,Z)=\sum_{a+b+c=2k}C_{abc}X^aY^bZ^c.
\]

Apply \(\mathcal R_{1;2,3}\) to the deficient-degree monomial with exponents \(a\) on \(12,34\), \(b\) on \(13,24\), \(c\) on \(14\), and \(c-1\) on \(23\). For \(c\geq1\), its image gives

\[
(b-a)C_{abc}
+(b+1)C_{a,b+1,c-1}
-(a+1)C_{a+1,b,c-1}=0.
\tag{10}
\]

The cyclic analogues also hold. Write \(m_a=C_{a,2k-a,0}\). Eliminating \(C_{a-1,b,1}\) between (10) and its cyclic analogue, with \(b=2k-a\), gives

\[
(b-a)m_a+(b-a+2)m_{a-1}=0
\qquad(1\leq a\leq2k).
\tag{11}
\]

At \(a=k\), this forces \(m_{k-1}=0\), and recurrence downwards forces every \(m_a=0\) for \(a<k\). At \(a=k+1\), it forces \(m_{k+1}=0\), and recurrence upwards forces the same for \(a>k\). Only \(m_k\) is free.

Equation (10) says that the coefficient with positive \(Z\)-degree in

\[
\bigl((Y+Z)\partial_Y-(X+Z)\partial_X\bigr)H
\]

is zero. The boundary result makes its \(Z\)-degree-zero coefficient vanish as well. The cyclic first-order equations therefore hold in full. The polynomial

\[
H_0=m_k(XY+XZ+YZ)^k
\]

satisfies those equations and has the same restriction to \(Z=0\). Let \(H-H_0=Z^m h(X,Y)+O(Z^{m+1})\) with \(m>0\) minimal if the difference is nonzero. Applying the cyclic field

\[
(Z+X)\partial_Z-(Y+X)\partial_Y
\]

produces the nonzero lowest term \(mXh\,Z^{m-1}\), a contradiction. Hence \(H=H_0\). There is exactly one free scalar, proving the theorem. ∎

For the actual Martin functional the four-cycle with \(k\) parallel copies of each edge has value \(k!\): its loopless transitions at one vertex are the \(k!\) bijections between the two neighbor bundles, each leaving a \(k\)-fold triangle. Thus \(m_k=1/k!\). The theorem recovers

\[
M(a,b,c)=
\frac{a!b!c!}{(k-a)!(k-b)!(k-c)!}
\]

when \(a,b,c\leq k\), and zero otherwise. The value formula is already accessible from the defining recursion; the point here is that the fixed-vertex pointed relations alone determine it.

## Finite higher-vertex calculation

The [rank script](telescoping_rank.py) enumerates the regular monomials and all deficient-degree monomials entering (4), then performs sparse elimination modulo \(1000003\). Its [recorded result](telescoping-rank.json) is:

| \(n\) | \(k\) | Regular monomials | Rank of pointed images |
| --- | --- | --- | --- |
| 4 | 1 | 6 | 5 |
| 4 | 2 | 15 | 14 |
| 4 | 3 | 28 | 27 |
| 4 | 4 | 45 | 44 |
| 5 | 1 | 22 | 21 |
| 5 | 2 | 158 | 157 |
| 5 | 3 | 654 | 653 |
| 6 | 1 | 130 | 129 |
| 6 | 2 | 3355 | 3354 |

These are exact rational-rank certificates. The modular rank gives the displayed lower bound over \(\mathbb Q\), while the known nonzero Martin functional annihilates every row and gives the upper bound “number of monomials minus one.” The last case attained that bound before its 30-second cap, even though the row list was not exhausted. Exhausting more rows cannot increase the rank.

The retained script stops as soon as this upper bound is reached and otherwise retains a 30-second cap per case. The initial run's longer row counts are kept in the JSON for traceability. Run:

    uv run research/martin-sequence-completeness/work/telescoping_rank.py

This finite evidence suggests a possible general uniqueness theorem, but the proof above establishes it only for four vertices. No rank or completeness assertion at \(n=10,k=2r\) is inferred from these cases. The outstanding exceptional certificate remains (6), or a corresponding hypergeometric sum of the pointed images.
