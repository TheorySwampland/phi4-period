# Rational-prefactor scalar rigidity

Research date: 2026-11-15. This extends [scalar gamma rigidity](scalar-gamma-rigidity.md) to an additional rational function of the dimension parameter. It covers the scalar factors produced when integer shifts of gamma arguments are reduced by recurrence, provided the remaining slopes have the stated complementary form. The proof uses the proposed endpoint Mellin-pole and graph-saddle results and remains pending independent review. It does not assert that an arbitrary integration-by-parts reduction satisfies these hypotheses.

## Statement

Let \(G_i\) be primitive completed four-regular graphs, with \(m_i=2|V(G_i)|-4\) and \(S=m_2-m_1\). Suppose their homogeneous completed periods satisfy

\[
J_2(k)=R(k)g(k)J_1(k)\qquad(k=1,2,\ldots),
\tag{1}
\]

where \(R\in\mathbb Q(s)\) is nonzero and

\[
g(s)=\prod_{j=1}^{2q-1}\Gamma(js/q)^{E_j},\qquad
E_j=-E_{2q-j},\quad E_q=0,\quad
\sum_j jE_j=-qS.
\tag{2}
\]

The rational function is finite and nonzero at every positive integer by (1). The case \(q=1\) has empty gamma counter and is included as the rational-only case.

**Theorem.** Under these hypotheses and the stated analytic premises, every \(E_j=0\), \(S=0\), and \(R(s)\equiv1\). The endpoint graph sizes, full homogeneous period families, and complete Martin sequences agree.

No condition \(R(1)g(1)=1\) is needed. The proof uses positive-integer samples, not an assumed analytic continuation of a formal regularized intermediate graph.

For an actual identity of this form, the size-charge balance is already forced by the leading positive saddle and Stirling growth. The limit of \(\log(J_2(k)/J_1(k))/(k\log k)\) is \(-S\), whereas the gamma quotient contributes \(q^{-1}\sum jE_j\) and a rational prefactor contributes zero. In particular, a rational-only multiplier between arbitrary endpoint sizes first forces \(S=0\), so that case does not need equal sizes as an extra hypothesis.

## Polynomial moment transfer

The following elementary lemma extends the compact moment step to a rational prefactor.

**Lemma.** Let \(\mu_A,\mu_B\) be finite measures supported in a common interval \([0,T]\), with Mellin functions

\[
A(s)=\int t^{s-1}\,d\mu_A(t),\qquad
B(s)=\int t^{s-1}\,d\mu_B(t)
\]

holomorphic for \(\Re s>0\). If polynomials \(P,Q\) satisfy \(Q(k)A(k)=P(k)B(k)\) for every positive integer \(k\), then the same identity holds throughout that half-plane.

**Proof.** Put \(N=\max(\deg P,\deg Q)\) and \(D=t\partial_t+1\). The linear functional

\[
\Lambda(\phi)=\int Q(D)\phi\,d\mu_A-
\int P(D)\phi\,d\mu_B
\]

is continuous on \(C^N[0,T]\). Since \(D(t^n)=(n+1)t^n\), the integer-sample hypothesis says it vanishes on every polynomial. Polynomials are dense in this norm: approximate the \(N\)-th derivative uniformly by a polynomial, integrate \(N\) times, and match the lower derivatives at zero. Hence \(\Lambda\) vanishes on all of \(C^N[0,T]\).

For \(\Re s>N+1\), the function \(t^{s-1}\), with its continuous extension at zero, belongs to \(C^N[0,T]\). It is an eigenfunction of \(D\) with eigenvalue \(s\). Thus \(Q(s)A(s)=P(s)B(s)\) there, and holomorphy extends the identity to \(\Re s>0\). ∎

Apply this lemma using the [Dirichlet auxiliary construction](gamma-period-transfer.md). After removing the endpoint Schwinger factors, (1) becomes

\[
I_2(k)=R(k)g(k)\Gamma(k)^S I_1(k).
\]

Append argument-one gamma factors to the numerator or denominator according to the sign of \(S\). The charge condition in (2) makes the augmented argument sums equal. Positive simplex integrals \(B_u,B_v\) then give

\[
I_2(k)B_v(k)=R(k)I_1(k)B_u(k).
\]

Each side without \(R\) is the Mellin integral of a positive coercive product function. Pushing its finite inverse-weighted measure forward under the reciprocal function gives the compact measures in the lemma. Cross-multiplication by the denominator of \(R\) proves the full meromorphic identity

\[
J_2(s)=R(s)g(s)J_1(s).
\tag{3}
\]

Only the endpoint graph Laurent integrals require the proposed pole interpolation. It follows that

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
=\frac{R(-r)}{R(0)}\frac{g(-r)}{g(0)}.
\tag{4}
\]

Complementarity makes \(g(0)\) and every \(g(-r)\) finite and nonzero after taking the gamma pole slopes. Since the endpoint interpolation values are nonzero, \(R\) is finite and nonzero at zero and all negative integers. Also \(R(0)>0\).

## Saddle restriction on the rational factor

Gamma reflection gives

\[
\frac{g(-r)}{g(0)}g(r)=C_g(r),
\]

where \(C_g\) is the same nonzero periodic divisibility factor as in [the saddle obstruction](gamma-asymptotic-obstruction.md). Hence

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
\frac{J_2(r)}{J_1(r)}
=\frac{R(r)R(-r)}{R(0)}C_g(r).
\tag{5}
\]

The graph saddle formula gives a finite strictly positive limit on the left, for equal or different graph sizes. If \(d\) is the numerator degree minus denominator degree of \(R\), its rational factor on the right grows as a nonzero constant times \(r^{2d}\). Taking any residue class modulo \(q\) forces \(d=0\).

Write \(R(\infty)=c>0\), using positivity of (3) on the positive real axis. The rational factor in (5) tends to \(c^2/R(0)>0\). Thus \(C_g\) has a limit and must be constant. On a coprime residue class its value is a sign; positivity makes it one. Therefore

\[
C_g(r)=1,\qquad g(0)=1,
\]

and (4) simplifies to

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
=\frac{R(-r)}{R(0)g(r)}.
\tag{6}
\]

## Lucas identity with a rational correction

Let \(a_{i,r}\) denote the normalized graph constant term. Its support-cube argument gives the Lucas congruences. The ratio to which they apply is now

\[
H_r:=\frac{a_{1,r}}{a_{2,r}}
=(r!)^Sg(r)\frac{R(0)}{R(-r)}.
\tag{7}
\]

For each fixed \(h\geq1\), use \(r=qhp+1\) and sufficiently large primes \(p\equiv1\pmod q\). The exact gamma blocks from [scalar gamma rigidity](scalar-gamma-rigidity.md) still apply. In addition, reduction of a rational function modulo \(p\) gives

\[
R(-qhp-1)\equiv R(-1)\pmod p
\]

after excluding finitely many primes. Combining the prime-block calculation with \(H_{qhp+1}\equiv H_{qh}H_1\) gives

\[
\prod_j(b_j)_{jh}^{E_j}
=g(qh)\frac{R(0)}{R(-qh)},\qquad
b_j=\{j/q\},
\tag{8}
\]

as an exact rational identity for every \(h\geq1\). The passage from congruence to equality uses infinitely many primes in the progression, as in the previous theorem. No congruence involving a nonrational gamma value is taken.

The ratio at consecutive \(h\) yields the rational-function identity

\[
L(h):=\prod_j
\left[\frac{(jh+b_j)_j}{(jh)_j}\right]^{E_j}
=\frac{R(-qh)}{R(-q(h+1))}.
\tag{9}
\]

## Shift-divisor obstruction

Every finite zero and pole of \(L(h)\) lies in the half-open interval \((-1,0]\). This follows directly from \(0<b_j<1\): denominator roots are \(-k/j\), \(0\leq k<j\), and numerator roots are \(-(b_j+k)/j\).

For any nonzero rational function \(U\), the divisor of \(U(h)/U(h+1)\) has total order zero on each orbit under integer translation. Indeed, if \(v(z)\) is the order of \(U\) at \(z\), its quotient has order \(v(z)-v(z+1)\), and the finite orbit sum telescopes. Each such orbit has at most one point in \((-1,0]\). Consequently a rational shift quotient all of whose finite divisor is supported in that interval must have no finite divisor at all.

Apply this fact to \(U(h)=R(-qh)\) in (9). The gamma quotient \(L\) has no finite zero or pole. If the counter were nonzero, its largest index \(N\) would satisfy \(q<N<2q\). As in the preceding scalar theorem, the denominator root \(-1/N\in(-1/q,-1/(2q))\) is uncancelled: no smaller denominator argument has that root, and every shifted numerator root lies outside this gap. This contradiction forces every \(E_j=0\).

The charge then gives \(S=0\), and (9) makes \(R(-qh)\) a rational function of period one in \(h\). Such a function is constant: a finite pole would generate infinitely many translated poles, and a nonconstant polynomial cannot be periodic. Write \(R=C\). Equation (7) now gives \(a_{1,r}=a_{2,r}\) for every \(r\). Their leading torus saddle constants agree, so their positive Laplace integral ratio tends to one. But (3) with equal sizes says that ratio is constantly \(C\). Hence \(C=1\), completing the proof. ∎

For the rational-only case, the gamma block is empty and the charge already gives \(S=0\); the Lucas relation directly makes \(R\) constant, with the same final normalization. The intermediate periodic-factor argument is then read with \(g=C_g=1\).

## Algebraic exponential normalization

The argument also identifies the effect of an exponential normalization of the type produced by gamma multiplication formulas. Suppose the multiplier is

\[
F(s)=C A^s R(s)g(s),\qquad C,A>0,
\]

where the remaining factors satisfy the preceding hypotheses. Neither \(A\) nor \(C\) needs to be assumed rational or algebraic.

Positive moment transfer still applies: absorb \(A^s\) by rescaling the reciprocal moment variable, and absorb \(C\) into the finite measure. At negative integer index \(q\), the normalized gamma value \(g(-q)/g(0)\) is a nonzero rational factorial ratio. Pole interpolation therefore forces \(A^q\in\mathbb Q\), since the endpoint Martin ratio and \(R(-q)/R(0)\) are rational. Thus the arithmetic condition needed below follows from the graph endpoints. In the product of positive- and negative-index interpolation factors, the two powers of \(A\) cancel. The same saddle argument gives degree zero for \(R\) and \(C_g=1\).

The normalized graph coefficient ratio is now

\[
H_r=(r!)^S A^r g(r)\frac{R(0)}{R(-r)}.
\]

Use \(H_{qhp+1}/H_1\) in the prime-block argument. Its additional factor \(A^{qhp}\) is rational and congruent to \(A^{qh}\) modulo every sufficiently large prime, by Fermat applied to \(A^q\). It cancels the corresponding factor in \(H_{qh}\). Thus the same exact equation (8), rational shift obstruction, and zero-counter conclusion follow. This calculation never reduces an isolated nonrational \(A\), \(C\), or \(g(1)\) modulo a prime.

After removing the counter and rational dependence, write \(F(s)=D A^s\) with \(D>0\). Pole interpolation gives

\[
M(G_2^{[r]})/M(G_1^{[r]})=A^{-r},
\qquad a_{2,r}/a_{1,r}=A^{-r}.
\]

The first index shows \(A\in\mathbb Q_{>0}\). The leading coefficient saddles have the same amplitude and minima related by \(\lambda_2=\lambda_1/A\). Hence the positive Laplace ratio is asymptotic to \(A^s\), forcing \(D=1\). The only remaining multiplier is therefore \(A^s\).

The [first small-Mellin correction](small-mellin-normalization.md) now removes this last exponential without assuming physical equality. Both equal-size graph families have logarithmic derivative \((m-2)\gamma\) at zero, because their Newton vertex coefficients are one. Therefore \(J_2=A^sJ_1\) forces \(\log A=0\). The complete multiplier is one, and the endpoint Martin sequences agree.

This is still a conditional certificate result for the displayed multiplier class. It does not assert that arbitrary rational shifts of gamma arguments reduce to that class, or that an isolated numerical-period equality supplies the required dimensional family.

## Integer-shift application and limit

An integer affine shift reduces by recurrence:

\[
\Gamma(cs+n)=(cs)_n\Gamma(cs)\qquad(n\geq0),
\]

with the corresponding reciprocal finite product for negative \(n\). Thus a scalar identity with rational coefficient and factors \(\Gamma(cs+n)\), where \(c\in\mathbb Q\), \(n\in\mathbb Z\), falls under this theorem if the reduced positive slopes have the complementary and size-charge properties (2). A rational integration-by-parts coefficient cannot repair a forbidden gamma multiplier in that class.

The hypotheses do not cover arbitrary shifted gamma arguments, arbitrary slope patterns, an additive relation among several endpoint integrals, or a formal identity known only after taking a regulator residue. Mixed-sign slopes require the separate analytic test in [regularized scalar gamma](regularized-scalar-gamma.md); their integer samples alone can conceal trigonometric factors. None of these restrictions establishes the unrestricted period-equality converse.
