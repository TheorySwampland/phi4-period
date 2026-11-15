# Nontermwise reconstruction of the twin-transition core

Research date: 2026-11-15. This route replaces the twin source's split convolution by an exact positive spectral sum. It also identifies two obstructions to simpler matching strategies. No \(31/35\) identity is claimed, and no Martin invariant is assigned to a signed anchor.

## Collapsed nonnegative source

In the recorded \(G_{31}\), vertices 6 and 7 are nonadjacent twins with common neighbor set

\[
Q=\{3,5,9,10\}.
\]

Apply the [two-transition formula](two-transition-reconstruction.md) with triples \((a,b,c)\) and \((d,e,f)\), each summing to \(r\). The surviving nonnegative core depends only on

\[
A=a+d,\qquad B=b+e,\qquad C=c+f,\qquad A+B+C=2r.
\]

Write it as \(K_r(A,B,C)\). Its old edges have multiplicity \(r\); the three opposite-pair matchings on \(Q\) have multiplicities \(A,B,C\). Every vertex has degree \(4r\).

Collecting equal aggregate triples gives the exact finite sum

\[
\boxed{
M(G_{31}^{[r]})=(r!)^8
\sum_{A+B+C=2r}W_r(A,B,C)\,M(K_r(A,B,C)),
}
\tag{1}
\]

where

\[
W_r(A,B,C)=
\frac{H_r(A,B,C)}{(A!B!C!)^2},
\qquad
H_r(A,B,C)=
\sum_{a+b+c=r}\binom Aa^2\binom Bb^2\binom Cc^2.
\tag{2}
\]

Out-of-range binomial coefficients vanish. The factorization in (2) follows from

\[
\frac1{a!^2(A-a)!^2}
=\frac{\binom Aa^2}{A!^2}
\]

in each coordinate. This includes boundary triples; it is a combinatorial regrouping of nonnegative integer graph multiplicities.

## Positive spectral transformation

The [quadrature derivation](twin-weight-quadrature.md) gives a useful nontermwise identity. Define

\[
R_n(y)=
\sum_{j=0}^{\lfloor n/2\rfloor}
\binom n{2j}\binom{2j}{j}\frac{y^{n-2j}}{4^j},
\]

and set

\[
q=\left\lfloor\frac r2\right\rfloor+1,\qquad
y_j=\cos\frac{(2j-1)\pi}{4q}\quad(1\leq j\leq q).
\]

Then

\[
\boxed{
W_r(A,B,C)=\frac{4^r}{q}
\sum_{j=1}^q
\frac{R_A(y_j)}{(A!)^2}
\frac{R_B(y_j)}{(B!)^2}
\frac{R_C(y_j)}{(C!)^2}.
}
\tag{3}
\]

Every node and every displayed factor is strictly positive. The same grid works for all triples on \(A+B+C=2r\). This replaces the two-dimensional split sum in (2) by one finite sum whose terms separate the three aggregate parameters.

For graph use, define the explicitly weighted core contraction

\[
\mathcal A_r(y)=
\sum_{A+B+C=2r}
\frac{R_A(y)R_B(y)R_C(y)}{(A!B!C!)^2}
M(K_r(A,B,C)).
\]

Equations (1)–(3) become

\[
\boxed{
M(G_{31}^{[r]})
=\frac{(r!)^8\,4^r}{q}\sum_{j=1}^q\mathcal A_r(y_j).
}
\tag{4}
\]

This is an exact candidate form for a target recoupling calculation. The \(\mathcal A_r\) are weighted sums over the original nonnegative cores, not Martin invariants of the signed dual anchor or of an auxiliary nonregular graph.

The node count \(q\) is optimal within the common-real-node \(R\)-evaluation form: the products \(R_A(y)R_{2r-A}(y)\), \(0\leq A\leq r\), span all even polynomials through degree \(2r\), and a quadrature with fewer nodes fails on a nonnegative polynomial vanishing at all those nodes. Thus no fixed number of such evaluation terms works for all \(r\). This is not an arbitrary tensor-rank lower bound.

A complementary Legendre form in the same note is

\[
H_r(A,B,C)=\mathcal L_r(P_AP_BP_C),
\]

with explicitly evaluated spectral coefficients

\[
\mathcal L_r(P_{2j})
=(-1)^{r+j}
\frac{(2j)!(r+j)!(2r-2j)!}
{(j!)^2(r-j)!(r!)^2},
\qquad
\mathcal L_r(P_{2j+1})=0.
\tag{5}
\]

These coefficients permit an exact recoupling calculation in a Legendre basis, including its signs. The positive formula (3) avoids first computing the triple-product linearization.

## Franel boundary obstruction

The boundary \(A=B=r,C=0\) reveals a nontrivial fourth-Franel sum:

\[
H_r(r,r,0)=f_r:=\sum_{k=0}^r\binom rk^4,
\qquad
W_r(r,r,0)=\frac{f_r}{(r!)^4}.
\tag{6}
\]

These are the fourth Franel numbers. Their classical recurrence is recorded, for example, in the primary paper [Jin–Dickinson, Apéry sequences and Legendre transforms](https://doi.org/10.1017/S1446788700001440):

\[
(n+1)^3f_{n+1}
-2(2n+1)(3n^2+3n+1)f_n
-4n(4n-1)(4n+1)f_{n-1}=0.
\tag{7}
\]

For direct traceability, the [symbolic certificate](twin-convolution-obstruction.json) also gives an independent telescoping proof of (7). Let \(N=n+1\), and let \(P(n,k)\) be the degree-five polynomial in \(k\) whose six coefficients are stored there. It satisfies identically

\[
\begin{aligned}
(N-k)^4P(n,k+1)-k^4P(n,k)
={}&N^7n^3
-2(2n+1)(3n^2+3n+1)n^3(N-k)^4\\
&-4(4n-1)(4n+1)(N-k)^4(n-k)^4.
\end{aligned}
\tag{8}
\]

Multiply (8) by \(\binom Nk^4/(n^3N^4)\) and sum \(k=0,\ldots,N\). The left side telescopes using

\[
G(n,k)=
\frac{k^4P(n,k)}{n^3N^4}\binom Nk^4,
\qquad G(n,0)=G(n,N+1)=0.
\]

The right side is exactly (7). The [script](twin_convolution_obstruction.py) verifies the polynomial remainder in (8) is zero, without fitting recurrence coefficients to a numerical prefix.

### No rational term ratio

The recurrence has no nonzero hypergeometric solution, meaning no solution with rational ratio \(f_{n+1}/f_n\). Here is a short certificate using the normal-form divisor criterion from [Petkovšek's Hyper algorithm](https://doi.org/10.1016/0747-7171(92)90038-6).

If a rational ratio \(R(n)\) existed, balancing degrees at infinity in (7) would give

\[
R(n)=\lambda\left(1+\frac{\rho}{n}+O(n^{-2})\right),
\qquad
\lambda^2-12\lambda-64=0.
\]

The next coefficient gives

\[
\lambda(\rho+3)=18-\frac{64\rho}{\lambda}.
\]

For both roots \(\lambda=16,-4\), this forces \(\rho=-3/2\).

After shifting (7) to a recurrence for \(f_n,f_{n+1},f_{n+2}\), the trailing coefficient is

\[
p_0(n)=-4(n+1)(4n+3)(4n+5),
\]

and the shifted leading coefficient is \(p_2(n-1)=(n+1)^3\). The hypergeometric normal form requires

\[
R(n)=z\,\frac{a(n)}{b(n)}
\frac{c(n+1)}{c(n)},
\]

where \(a,b\) are monic divisors of these two polynomials and \(c\) is a nonzero polynomial. Degree balance forces \(\deg a=\deg b\). Thus the coefficient of \(1/n\) contributed by \(a/b\) is one of

\[
-\frac14,\quad0,\quad\frac14,
\]

from subsets of the linear parameters \(1,3/4,5/4\) compared with the same number of denominator parameters 1. The polynomial quotient contributes the nonnegative integer \(\deg c\). None can give \(\rho=-3/2\). This excludes every normal-form candidate; the exact eight-case list is recorded in the certificate.

Therefore neither \(f_r\) nor \(W_r(r,r,0)\) has a rational consecutive-term ratio. In particular, \(W_r(A,B,C)\) cannot globally be one nonzero rational factor times a finite product or quotient of factorials of integer-affine forms in \(r,A,B,C\), with that expression well defined on \(A=B=r,C=0\). Such a restriction would be hypergeometric in \(r\).

This obstruction does not exclude sums, rational-slope gamma expressions outside that class, singular regularized formulas, or a transformation that also changes the Martin core contraction.

## Why scalar regrouping cannot match a target by itself

There is also a universal coefficient-level obstruction, independent of the Franel recurrence.

For four distinct vertices \(S=\{i,j,k,l\}\), write the first-transition matching polynomial in independent edge variables as

\[
B_S=z_{ij}z_{kl}+z_{ik}z_{jl}+z_{il}z_{jk}.
\tag{9}
\]

It is an irreducible homogeneous quadratic polynomial: its Hessian on the six displayed variables has rank six, whereas a product of two linear forms has Hessian rank at most two.

At duplication index one, the complete two-transition polynomial for an independent pair \(\{u,v\}\) is

\[
Q_{\mathrm{old}}\,B_{N(u)}B_{N(v)},
\tag{10}
\]

where \(Q_{\mathrm{old}}\) is the monomial of surviving old edges. This formula represents the weighted formal sum of reduced graphs before evaluating their Martin invariant.

For the twin source \(N(6)=N(7)=Q\), equation (10) has the repeated irreducible factor \(B_Q^2\). In \(G_{35}\), all neighbor sets are distinct. Hence each independent-pair target has two nonassociate irreducible matching factors. The [exact structural certificate](twin-convolution-obstruction.json) records the four representative target pairs and their distinct neighbor sets.

A permutation of the independent edge variables, and multiplication by a monomial, preserve the multiplicities of nonmonomial irreducible factors. They therefore cannot identify the source polynomial with any target polynomial in (10). Summing or reindexing its coefficients does not alter this obstruction.

This is a proof against a universal scalar-convolution-plus-relabeling identity, not a finite-prefix test of the Martin conjecture. The Martin functional is not injective on these formal graph polynomials. The desired equality may hold after applying it, precisely because graph-dependent relations can identify different formal sums.

## Next mathematical target

The twin source has now been reduced to the concrete positive spectral contraction (4), and its scalar kernel has the explicit factorial Legendre spectrum (5). A successful comparison with a \(G_{35}\) double-transition sum must do more than cancel a gamma prefactor or regroup equal edge monomials. It must supply an exterior-dependent Martin relation, an additional transition/recoupling identity, or an analytic integration identity that turns the target into the same spectral contraction.

The existing parameter-kernel obstruction rules out Gamma-one pointwise matching. The Franel obstruction rules out a global single integer-affine factorial weight. The matching-polynomial obstruction rules out an identity of the universal reduced-graph coefficient sums under relabeling. These leave the genuinely nontermwise, graph-dependent route open.

Only new scalar identities and structural certificates were evaluated here. The quadrature check uses \(r\leq3\); the recurrence certificate is a polynomial identity for arbitrary \(n,k\). No original graph Martin prefix was extended, and no signed graph was assigned a combinatorial invariant.
