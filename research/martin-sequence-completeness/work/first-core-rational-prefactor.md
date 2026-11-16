# Rational prefactors in a first-core Gamma identity

Research date: 2026-11-15. An additional rational function of the transition parameters cannot change the [first-core Gamma normal form](first-core-gamma-normal-form.md). Positive interior Lucas digits avoid every possible rational-prefactor singularity at a corner. A rational shift-divisor argument then removes fractional Gamma coefficients, and a graph saddle amplitude comparison forces the rational prefactor to be one.

This is a proposed theorem conditional on the same endpoint interpolation and graph-saddle premises as [multivariate core Gamma rigidity](multivariate-core-gamma-rigidity.md). The transfer step uses the existing polynomial moment lemma separately on each positive integer ray; it does not assume an unproved multivariate differential-operator transfer theorem.

## Statement

Let \(J_\nu(x)\), \(x=(a,b,c)\), be the homogeneous periods of two standard first-transition cores with vertex counts \(n_\nu\). Put

\[
r=a+b+c,\qquad m_\nu=2n_\nu-4,
\qquad\delta=m_2-m_1.
\]

Suppose a genuine pointwise identity supplies the positive integer-dimensional samples

\[
J_2(x)=R(x)g(x)J_1(x),\qquad
R\in\mathbb Q(a,b,c)\setminus\{0\},
\qquad g(x)=\prod_L\Gamma(L(x))^{E_L}.
\tag{1}
\]

The finite integral Gamma counter has rational homogeneous arguments with coefficients in \([0,2]\), excluding \(0,2r\), and satisfies

\[
E_{2r-L}=-E_L,
\qquad \sum_LE_LL=-\delta r.
\tag{2}
\]

Use the usual strict endpoint convergence, positive Dirichlet auxiliary construction, negative-index interpolation, and coefficient/integral saddle results on every positive integer parameter ray. The rational function is not assumed regular at any coordinate corner or at the origin. Intermediate identities known only after a regulator residue are not supplied by these hypotheses.

**Theorem.** Every noninteger coefficient of the reduced Gamma counter disappears, and \(R\equiv1\). The signed first-core domain then gives

\[
\boxed{
R(a,b,c)=1,\qquad
g(a,b,c)=\mathcal U_r(a,b,c)^{n_2-n_1},
}
\]

\[
\mathcal U_r=
\frac{\Gamma(a+b)\Gamma(a+c)\Gamma(b+c)}
{\Gamma(r+a)\Gamma(r+b)\Gamma(r+c)}.
\tag{3}
\]

In particular, equal-size endpoints have multiplier one. No physical constancy or prescribed physical value is assumed.

## Transfer and rational normalization on a ray

Fix \(u\in\mathbb Z_{>0}^3\). The expanded core \(K_\nu(u)\) is primitive of degree \(2h\), where \(h=2r(u)\) is even. Its decompletion edge count is \(r(u)m_\nu\), so the difference between the two counts is

\[
S=r(u)\delta.
\]

Write \(R_u(t)=R(tu)\) and \(g_u(t)=g(tu)\). After removing the common \(\Gamma(ht)\) Schwinger factor, the period identity has an extra \(\Gamma(t)^S\). The size charge in (2) balances the augmented Gamma argument sums. Positive Dirichlet auxiliaries therefore put both sides, apart from \(R_u\), into the compact-measure Mellin form used in [rational-prefactor scalar rigidity](rational-prefactor-rigidity.md#polynomial-moment-transfer).

Cross-multiply the numerator and denominator of \(R_u(t)\), and apply that note's polynomial Euler-operator lemma. It yields the meromorphic identity along this ray from its positive integer samples. The argument is independent of whether \(h=2\); the equal \(\Gamma(ht)\) factors canceled before the moment step.

Complementarity makes

\[
g_{u,0}=\lim_{t\to0}g_u(t)=\prod_LL(u)^{-E_L}
\]

finite and positive. The endpoint interpolation at zero and at negative integers forces \(R_u\) to be finite and nonzero there. For a generic direction \(u\), its value at zero is the ratio of the lowest-degree homogeneous parts of a numerator and denominator for \(R\). Their degrees must agree. Consequently

\[
R_0(x):=\lim_{t\to0}R(tx)
\]

is a nonzero homogeneous rational function of degree zero on a dense open set. This is a directional limit, not a claimed value of \(R\) at the origin.

Negative-index interpolation and reflection give

\[
\frac{M(K_2(u)^{[j]})}{M(K_1(u)^{[j]})}
\frac{J_2(ju)}{J_1(ju)}
=\frac{R_u(j)R_u(-j)}{R_u(0)}C_{g,u}(j),
\tag{4}
\]

where \(C_{g,u}\) is the periodic complementary-Gamma divisibility factor. The left side has a finite strictly positive graph-saddle limit. If the rational degree of \(R_u\) at infinity were nonzero, its product in (4) would grow or vanish as a nonzero power of \(j\). Thus that degree is zero. The rational factor has a positive limit, so the periodic factor is constant. At indices clearing every Gamma denominator it equals \(g_{u,0}\). Hence

\[
C_{g,u}(j)=g_{u,0},
\qquad
\frac{M(K_2(x))}{M(K_1(x))}
=\frac{R(-x)}{R_0(x)}\frac{g_0(x)}{g(x)}
\tag{5}
\]

at generic positive integer vectors \(x\), where \(g_0(x)=\prod_LL(x)^{-E_L}\). The higher-degree periodic constant is not set to one.

## Positive low digits bypass the corner

Let \(A_\nu\) be the colored constant terms of the multivariate proof. Its exact factorial normalization turns (5) into

\[
H(x):=\frac{A_1(x)}{A_2(x)}=Q(x)G(x),
\qquad Q(x)=\frac{R_0(x)}{R(-x)},
\]

\[
G(x)=\left[\prod_{j=1}^3\Gamma(1+x_j)^\delta\right]
\prod_L\Gamma(1+L(x))^{E_L}.
\tag{6}
\]

The effective Gamma counter in \(G\) has zero argument charge. Clear the coefficient denominators by \(q\) and write \(L=N\cdot x/q\). Fix a coordinate \(i\) and choose a generic positive integer low digit

\[
v=e_i+qk,\qquad k\in\mathbb Z_{>0}^3,
\]

at which \(Q\) is finite and nonzero. Such choices exist by Zariski density. Then \(G(v)=H(v)/Q(v)\) is rational. In particular, no value or regularity of \(Q\) at \(e_i\) is required.

For fixed positive integer \(h\), and sufficiently large primes \(p\equiv1\pmod q\), Frobenius with the fixed low digit gives

\[
H(pqh+v)\equiv H(qh)H(v)\pmod p.
\tag{7}
\]

Only finitely many primes are excluded by the fixed coefficient denominators and nonzero constant terms. The support of the low-digit Laurent polynomial is fixed, so its only coordinatewise multiple of a sufficiently large \(p\) is the zero exponent.

Rational reduction gives \(Q(pqh+v)\equiv Q(v)\). Moreover \(L(v)=L(e_i)+N\cdot k\): the integer shift does not change the prime-block parameter

\[
b_{N,i}=
\begin{cases}
\{N_i/q\},&N_i/q\notin\mathbb Z,\\
1,&N_i/q\in\mathbb Z.
\end{cases}
\]

The same complete-block calculation as in the multivariate theorem gives

\[
\frac{(1+L(v))_{pN\cdot h}}{p^{N\cdot h}}
\equiv(-1)^{N\cdot h}(b_{N,i})_{N\cdot h}\pmod p.
\]

The effective charge cancels all powers of \(p\) and signs. The added integer forms \(x_j\) contribute factorials that cancel their counterparts in \(G(qh)\). Canceling the fixed rational \(H(v)\) in (7), and using infinitely many primes in the progression, gives the exact identity

\[
\boxed{
\prod_N
\left[\frac{(b_{N,i})_{N\cdot h}}{(1)_{N\cdot h}}\right]^{E_N}
=Q(qh).
}
\tag{8}
\]

It holds on a Zariski-dense set of positive integer \(h\) avoiding any rational indeterminacy. Compared with a boundary low digit, the positive digit removes the unknown corner constant as well as the potential corner singularity.

## Rational shift-divisor obstruction

Divide (8) at \(h+e_j\) by its value at \(h\). This is a rational-function identity:

\[
\prod_N
\left[
\frac{(N\cdot h+b_{N,i})_{N_j}}
     {(N\cdot h+1)_{N_j}}
\right]^{E_N}
=\frac{U(h+e_j)}{U(h)},\qquad U(h)=Q(qh).
\tag{9}
\]

Fix a primitive homogeneous normal \(V\) and write \(N=tV\). When \(V_j>0\), every finite zero or pole contributed by this direction lies on a hyperplane

\[
V\cdot h=c,\qquad -V_j\leq c<0.
\]

Indeed the denominator roots are \(-(1+s)/t\), \(0\leq s<tV_j\), and the numerator roots are \(-(b_{N,i}+s)/t\). When \(b_{N,i}=1\) the factors cancel; when \(V_j=0\) their length is zero.

For a rational shift quotient, divisor multiplicities sum to zero on every translation orbit. This follows by telescoping the finitely supported divisor of \(U\). Translation by \(e_j\) shifts the displayed offsets by \(V_j\), and the half-open strip \([-V_j,0)\) contains at most one member of each orbit. Every divisor coefficient on the left of (9) must therefore be zero. Nonlinear irreducible factors of \(U\) cannot change this conclusion: translation preserves degree, so their orbits never enter a linear-hyperplane orbit.

The left side is consequently a nonzero constant. Its numerator and denominator have identical leading terms under dilation of \(h\), so that constant is one. The largest-selected-denominator root argument from [multivariate core rigidity](multivariate-core-gamma-rigidity.md#largest-denominator-root) now applies unchanged: if a coordinate coefficient is noninteger, its largest surviving scalar multiple produces the uncancelled denominator root \(V\cdot h=-1/T\). Hence every noninteger coefficient disappears.

All remaining \(b_{N,i}\) equal one, so (8) directly forces \(Q\equiv1\). Therefore

\[
R(-x)=R_0(x).
\]

Since \(R_0\) is homogeneous of degree zero, it is even under simultaneous sign reversal. Thus \(R=R_0\): the rational prefactor is constant along every ray. This alone does not make it constant across parameter directions; the next step is essential.

## The saddle amplitude removes the rational factor

Fix a generic positive integer ray \(u\) again, and abbreviate \(g_u\) by \(g\), \(g_{u,0}\) by \(g_0\), and \(R(u)\) by \(C\). Along this ray the rational factor is the constant \(C\). Equation (5) gives

\[
\frac{M(K_2(u)^{[j]})}{M(K_1(u)^{[j]})}
=\frac{g_0}{g(j)}.
\]

Let \(a_{\nu,j}\) be the ordinary unit-edge constant-term sequence of the fixed expanded graph \(K_\nu(u)\). Its normalization gives

\[
\frac{a_{1,j}}{a_{2,j}}=(j!)^S\frac{g(j)}{g_0}.
\tag{10}
\]

Write \(g(t)=\prod_\lambda\Gamma(\lambda t)^{E_\lambda}\). Complementarity and charge give

\[
\sum_\lambda E_\lambda=0,\qquad
\sum_\lambda\lambda E_\lambda=-S,
\qquad g_0=\prod_\lambda\lambda^{-E_\lambda}.
\]

Stirling's formula in (10) yields, for a positive constant \(B\),

\[
\frac{a_{1,j}}{a_{2,j}}
\sim B^j\frac{(2\pi j)^{S/2}}{\sqrt{g_0}}.
\tag{11}
\]

If \(D_\nu\) is the determinant of the positive saddle Hessian of the corresponding graph Laurent polynomial, the coefficient saddle formula gives the same ratio with amplitude

\[
(2\pi j)^{S/2}\sqrt{D_2/D_1}.
\]

Comparison forces \(D_1/D_2=g_0\). But the coefficient/integral saddle product used in (4) gives

\[
\lim_{j\to\infty}
\frac{M(K_2(u)^{[j]})}{M(K_1(u)^{[j]})}
\frac{J_2(ju)}{J_1(ju)}
=\frac{D_1}{D_2}=g_0.
\]

Its exact value from (1) and (10) is \(Cg_0\). Thus \(C=1\). This holds for generic positive integer directions, a Zariski-dense set, so \(R\equiv1\) as a rational function.

The remaining factor is exactly the pure homogeneous complementary integer Gamma quotient. The [signed first-core domain and size-charge argument](first-core-gamma-normal-form.md) therefore apply without modification and give (3). ∎

## Finite color extension

The proof up to \(R\equiv1\) is independent of the number of color variables. For the [finite corner-mixture families](corner-mixture-gamma-rigidity.md), replace \((a,b,c)\) by \((x_1,\ldots,x_k)\), use \(v=e_i+qk_0\) with a generic positive integer vector \(k_0\), and retain the same full-cone argument bounds, complement, size charge, and analytic premises. The raywise moment transfer, rational shift-divisor argument, and saddle amplitude comparison are unchanged. Thus an additional \(R\in\mathbb Q(x_1,\ldots,x_k)\) is identically one, and the remaining Gamma factor is in the integer-coefficient class.

Consequently the [common-good-corner obstruction](independent-transition-good-martin.md) also excludes rational-prefactor complementary Gamma identities in all 4,032 double- and 25,920 triple-transition cases, under these premises. Once the rational factor has disappeared, the existing corner-scaling corollary applies directly, without physical constancy. This extension does not assert that an arbitrary rational or affine-Gamma identity has the required complementary reduced counter.

## Integer affine shifts and scope

For an integer \(s\), recurrence writes \(\Gamma(L+s)\) as \(\Gamma(L)\) times a rational function of \(L\), using a reciprocal finite product for negative \(s\). A finite identity containing such shifts therefore falls under this theorem when the resulting homogeneous Gamma counter has the positive full-cone, complementary, and size-charge properties in (2). Its combined rational prefactor must be one; equal-size first cores still have full multiplier one.

This does not say that arbitrary affine Gamma products satisfy those reduced-counter conditions. Noninteger constant shifts, additive relations, a nonhomogeneous normalization outside the displayed multiplier class, and regulator-residue identities need separate arguments. The theorem also does not infer a homogeneous identity from equality of physical period values.

No numerical scan, Gamma-value conjecture, corner regularity assumption for \(R\), or multivariate moment-density theorem is used. The new ingredients are positive interior Lucas digits, the translation-orbit divisor obstruction, and the final saddle amplitude normalization.
