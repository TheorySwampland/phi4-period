# Rigidity of a graph logarithmic kernel

Research date: 2026-11-15. Status: proposed elementary proof, pending independent review. This closes the rational power-substitution route suggested in [the four-dimensional note](four-dimensional.md). It does not establish the numerical period converse: identities involving further integration or sums of kernels remain outside the result.

## Graph coefficient ratio

Expand a graph polynomial in two edge variables:

\[
\Psi=axy+bx+cy+d.
\]

The coefficients \(a,b,c,d\) are multiaffine polynomials in the remaining edge variables. For a graph polynomial, the Dodgson identity gives

\[
bc-ad=\Delta^2
\tag{1}
\]

for a polynomial \(\Delta\).

One can obtain (1) directly from the determinant representation. A fundamental cycle matrix gives \(\Psi=\det(B\operatorname{diag}(x_e)B^T)\) by Cauchy–Binet. Writing the two selected rank-one terms as \(xuu^T+yvv^T\) and the remaining matrix as \(N\), the determinant lemma, over the rational function field where \(d=\det N\ne0\), gives

\[
b=d\,u^TN^{-1}u,\quad c=d\,v^TN^{-1}v,\quad
a=d\bigl((u^TN^{-1}u)(v^TN^{-1}v)-(u^TN^{-1}v)^2\bigr).
\]

Thus \(\Delta=u^T\operatorname{adj}(N)v\) is polynomial and proves (1).

Assume \(a,b,c,d\) are nonzero and the rational function

\[
R=\frac{ad}{bc}
\]

is nonconstant. This is the nondegenerate case of the positive two-edge integration kernel. Terms with a zero coefficient or constant ratio are not included in the statement.

**Proposition.** The rational function \(R\) is not a constant multiple of a proper power in the rational function field: there are no \(c\in\mathbb Q^\times\), \(U\in\mathbb Q(z_1,\ldots,z_\ell)\), and integer \(q\geq2\) with \(R=cU^q\).

**Proof.** Choose a background variable \(z\) on which \(R\) depends, and regard all other variables as belonging to the coefficient field \(K\). Set \(A=ad\) and \(B=bc\). Multiaffinity gives

\[
\deg_z A\leq2,\qquad \deg_z B\leq2.
\]

Thus \(R\), as a rational map in \(z\), has degree at most two. The degree of a nonconstant \(q\)-th power is at least \(q\), ruling out \(q\geq3\).

Suppose \(R=c(p/q_0)^2\), with \(p,q_0\in K[z]\) coprime. The fraction is nonconstant. Coprimality implies

\[
A=c\,h\,p^2,\qquad B=h\,q_0^2
\]

for a polynomial \(h\in K[z]\). At least one of \(p,q_0\) has degree one, and neither can have larger degree. The degree bounds force \(h\in K^\times\). Write \(p=p_1z+p_0\) and \(q_0=q_1z+q_0^{(0)}\). Their coefficient determinant is nonzero because their ratio is nonconstant.

Equation (1) now reads

\[
\Delta(z)^2=h\bigl(q_0(z)^2-cp(z)^2\bigr).
\]

The left side is a square of a polynomial of degree at most one, so its quadratic discriminant is zero. The right side has discriminant

\[
4c\,h^2\bigl(p_1q_0^{(0)}-p_0q_1\bigr)^2\ne0.
\]

This contradiction rules out a square, and completes the proof. The argument works over any characteristic-zero coefficient field; positivity is needed later to fix the logarithm branch, not for this algebraic obstruction. ∎

Equivalently, the nonzero valuations of \(R\) along irreducible divisors have greatest common divisor one. Otherwise unique factorization would express \(R\) as a constant times a proper power. This property is preserved by a birational change of the background variables over \(\mathbb Q\).

## Rational logarithm comparison

**Lemma.** Let \(R_1,R_2\) be nonconstant positive rational functions on a connected real open set. Suppose neither is a constant multiple of a proper rational power. If

\[
\log R_1=Q(z)\log R_2
\tag{2}
\]

there for a rational function \(Q\), then \(R_1=R_2\) or \(R_1=R_2^{-1}\).

**Proof.** Continue the local identity to the complex domain away from the divisors and poles of its functions. Take a small loop around a smooth generic point of an irreducible zero or pole divisor of \(R_2\), with nonzero valuation \(v_2\). Logarithmic continuation changes the right side of (2) by \(2\pi i\,v_2 Q(z)\), while the left side changes by \(2\pi i\,v_1\), where \(v_1\) is the integer valuation of \(R_1\). Thus \(Q=v_1/v_2\) on an open neighborhood and hence identically. It is a nonzero rational constant.

Write \(Q=p/q\) in lowest terms. Comparing valuations in (2) shows \(q\) divides every valuation of \(R_2\), and \(p\) divides every valuation of \(R_1\). Their primitive valuation vectors imply \(q=1\) and \(|p|=1\). Equation (2), with the real positive logarithm, then gives exactly \(R_1=R_2\) or \(R_1=R_2^{-1}\), with no additional constant factor. ∎

The loop can be chosen in a local complex chart where all other divisors are absent. A rational prefactor is single-valued there even if it has a pole on the removed divisor, so the monodromy comparison still applies.

## Consequence for the integrated kernel

For positive \(a,b,c,d\),

\[
\int_0^\infty\!\int_0^\infty
\frac{dx\,dy}{(axy+bx+cy+d)^2}
=L(A,B),\qquad
A=ad,\quad B=bc,\quad
L(A,B)=\frac{\log(A/B)}{A-B}.
\]

Consider two graph-derived kernels with nonconstant ratios, in the same rational background field, allowing a birational reparametrization of one background. A pointwise identity

\[
L(A_1,B_1)=J(z)L(A_2,B_2)
\tag{3}
\]

with a rational prefactor \(J\) implies a rational-prefactor identity between their logarithms. The proposition and lemma force the ratios to be equal or reciprocal. Thus for a rational function \(\lambda\),

\[
(A_2,B_2)=\lambda(A_1,B_1)
\quad\text{or}\quad
(A_2,B_2)=\lambda(B_1,A_1),
\qquad J=\lambda.
\]

In particular, the integer-power kernel construction

\[
(A,B)\longmapsto
\left(\frac{qA^q}{S_q(A,B)},\frac{qB^q}{S_q(A,B)}\right),
\qquad
S_q(A,B)=\sum_{j=0}^{q-1}A^{q-1-j}B^j,
\]

cannot yield a second nondegenerate graph coefficient pair for any integer \(q\geq2\): its ratio is the proper rational power \((A/B)^q\). This rules out the previously singled-out square choice \(q=4\), as well as nonsquare choices. A common rational rescaling does not change this obstruction.

## Remaining scope

This is a pointwise statement about two integrated kernels. A variable common rescaling \(\lambda\) can still interact with the background Jacobian, and the proposition does not prove that such an identity preserves the whole Mellin family. It also does not cover linear combinations of kernels, a further integration that creates a new identity, nonbirational background substitutions in the general comparison (3), degenerate zero coefficients, or constant ratios. None of those possibilities is a counterexample without an admissible graph realization and an exact period identity.

The key source ingredient is the graph Dodgson-square identity; all additional algebra and the monodromy argument are supplied above. The original two-edge kernel and power transformation are derived in [four-dimensional.md](four-dimensional.md).
