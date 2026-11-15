# A saddle obstruction to scalar gamma certificates

Research date: 2026-11-15. This strengthens the endpoint restrictions from [gamma-period transfer](gamma-period-transfer.md). It excludes both previously surviving scalar candidates at every graph size, not just in the published catalogue. It uses the proposed graph saddle and Mellin-pole arguments, whose independent review remains pending. No general completeness theorem or graph counterexample is claimed.

The later [scalar gamma rigidity theorem](scalar-gamma-rigidity.md) combines this result with graph Lucas congruences and forces the entire complementary scalar counter to vanish, at every rational denominator and across all endpoint sizes. The periodic obstruction proved here is an essential step of that stronger theorem.

## The periodic factor

Let a homogeneous convergent star/twist/reflection certificate connect two admissible four-regular graphs \(G_1,G_2\), with possibly different vertex counts. Every original edge has exponent \(s\) in dimension \(4s\). Suppose its multiplier is

\[
J_2(s)=F(s)J_1(s),\qquad
F(s)=\prod_{j=1}^{q-1}
\left[\frac{\Gamma(js/q)}{\Gamma((2q-j)s/q)}\right]^{e_j},
\qquad e_j\in\mathbb Z.
\tag{1}
\]

The identity is initially required at every positive integer dimension; the transfer theorem extends it meromorphically. Its different-size version gives

\[
R_r:=\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
=\frac{F(-r)}{F(0)}>0,
\qquad
F(0)=\prod_{j<q}\left(\frac{2q-j}{j}\right)^{e_j}.
\tag{2}
\]

Gamma reflection, including the slopes at its integer poles, yields the exact expression

\[
R_rF(r)=C(r),\qquad
C(r)=(-1)^{\sum_{j<q,\ q\nmid rj}e_j}
\prod_{\substack{j<q\\q\mid rj}}
\left(\frac{2q-j}{j}\right)^{e_j}.
\tag{3}
\]

This depends only on \(r\bmod q\), so it is periodic. Positivity of the graph endpoints forces its displayed sign to be positive. If \(r\) is coprime to \(q\), there are no pole arguments and \(C(r)=1\). If \(q\mid r\), then \(C(r)=F(0)\).

## A graph ratio has a limit

Write \(n_i=|V(G_i)|\), \(m_i=2n_i-4\), and \(d_i=m_i-1\). Let \(\mathcal F_i\) be the graph Laurent polynomial, \(a_{i,r}=\operatorname{CT}\mathcal F_i^r\), and

\[
I_i(s)=\int_{\mathbb R^{d_i}}\mathcal F_i(e^y)^{-s}\,dy.
\]

Put \(\lambda_i=\min\mathcal F_i(e^y)\). At its unique positive minimum, let \(H_i\) be the positive definite Hessian of \(\log\mathcal F_i(e^y)\), in the standard logarithmic edge coordinates. The [graph bridge](graph-bridge.md) supplies the full difference lattice needed to rule out additional torus saddles of maximal modulus. The leading coefficient and Laplace estimates are

\[
\begin{aligned}
a_{i,r}&\sim
\frac{\lambda_i^r}{(2\pi r)^{d_i/2}\sqrt{\det H_i}},\\
I_i(r)&\sim
\frac{\lambda_i^{-r}(2\pi/r)^{d_i/2}}{\sqrt{\det H_i}}.
\end{aligned}
\tag{4}
\]

Use the exact normalizations

\[
M(G_i^{[r]})=\frac{(r!)^{m_i}}{(2r)!}a_{i,r},
\qquad
J_i(r)=\frac{\Gamma(2r)}{\Gamma(r)^{m_i}}I_i(r).
\]

Because \(F(r)=J_2(r)/J_1(r)\), they give

\[
R_rF(r)=
r^{m_2-m_1}\frac{a_{2,r}I_2(r)}{a_{1,r}I_1(r)}
\longrightarrow\frac{\det H_1}{\det H_2}>0.
\tag{5}
\]

The powers of \(r\) cancel because \(d_2-d_1=m_2-m_1\). This argument applies across different vertex counts as well as at a fixed size.

## Necessary condition

**Theorem.** Every certificate satisfying (1) between the specified primitive uniform endpoints must have

\[
C(r)=1\quad(r\geq1),\qquad F(0)=1.
\tag{6}
\]

**Proof.** Equation (5) says the sequence in (3) has a limit. A periodic sequence with a limit is constant. Its coprime residue classes have value one, proving both claims. ∎

In particular, the endpoint Hessian determinants agree. Equation (2) at zero also gives equality of their exact Hepp bounds, since \(J_i(0)=\mathcal H_i/2\). For every positive integer \(r\),

\[
M(G_2^{[r]})J_2(r)=M(G_1^{[r]})J_1(r).
\tag{7}
\]

At \(r=1\), this recovers the earlier class-specific invariant \(P(G)M(G)\). The argument does not assume that the physical multiplier \(F(1)\) is one.

The condition can be imposed before any graph search. For every divisor \(d\mid q\), (3) requires the corresponding nonpole exponent sum to be even and

\[
\prod_{\substack{j<q\\d\mid j}}
\left(\frac{2q-j}{j}\right)^{e_j}=1.
\tag{8}
\]

Möbius inversion on the divisor lattice makes the product constraints equivalent to one product identity in each exact \(\gcd(q,j)\) stratum. Prime valuations turn them into a finite integer linear system. These are necessary conditions, not a realization theorem.

The [exact stratum calculation](scalar-periodic-filter.md) finds no nonzero counter satisfying both these conditions and the recurrence-plus-Gauss-generated physical-unit relations for any denominator from 2 through 80, even without imposing the size charge. At denominator 16 the stratum conditions alone have full column rank. Conversely a dimension count proves that nonzero paired formal candidates satisfying these conditions exist at denominator 701. The later Lucas theorem excludes their graph realization through an additional graph-specific constraint.

## Consequence for the earlier candidates

The paired denominator-sixteen potential has

\[
F(0)=\frac{35035}{36363}\ne1.
\]

The unequal-size paired denominator-ten potential has

\[
F(0)=\frac{627}{1568}\ne1.
\]

Therefore neither can be the multiplier of an actual homogeneous convergent certificate between any two admissible uniformly weighted endpoints. Every nonzero integer multiple is excluded as well: its zero-limit is a nontrivial power of the same positive rational number. The [published-data filter](gamma-catalogue-filter.md) remains a valid separate finite-range calculation, but is no longer the strongest obstruction for these two potentials.

This excludes the graph realization of these formal move multisets. It does not invalidate their algebraic gamma identities or their local weighted realizations, and it does not exclude a different multiplier satisfying (6)–(8), a nonhomogeneous transformation, or a numerical period equality with no such certificate.
