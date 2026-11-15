# First small-Mellin correction from vertex coefficients

Research date: 2026-11-15. This gives an elementary coefficient-sensitive refinement of the tropical limit. For ordinary graph polynomials the first subleading term vanishes. It closes the exponential-normalization remainder in [rational-prefactor rigidity](rational-prefactor-rigidity.md), without assuming equality at the physical point. The derivation is a proposed result pending independent review; no novelty claim is made.

## Laurent integral

Let

\[
F(x)=\sum_{a\in A}c_a x^a,\qquad c_a>0,
\qquad
I_F(s)=\int_{\mathbb R^d}F(e^y)^{-s}\,dy,
\]

where the origin lies inside the full-dimensional Newton polytope. Write

\[
h(u)=\max_{a\in A}\langle a,u\rangle,
\qquad H_F=\int_{\mathbb R^d}e^{-h(u)}\,du.
\]

For almost every \(u\), the maximizing exponent is a unique Newton vertex \(v(u)\). Let \(C_v\) be its open normal cone and put

\[
H_v=\int_{C_v}e^{-h(u)}\,du.
\]

**Proposition.** As \(s\downarrow0\),

\[
s^d I_F(s)
=H_F-s\sum_{v\text{ vertex}}H_v\log c_v+o(s).
\tag{1}
\]

Only the coefficients at Newton vertices occur in this first correction.

**Proof.** Substitute \(y=u/s\) and set

\[
\delta_s(u)=
\log\sum_{a\in A}c_a
\exp\!\left(\frac{\langle a,u\rangle-h(u)}s\right).
\]

Then

\[
s^d I_F(s)=\int e^{-h(u)}e^{-s\delta_s(u)}\,du.
\]

The quantity \(\delta_s\) is bounded above and below by constants independent of \(s,u\): an exponent attaining the maximum gives the lower bound \(\log\min c_a\), and \(\log\sum c_a\) is an upper bound. At almost every \(u\), uniqueness of the maximizing vertex gives \(\delta_s(u)\to\log c_{v(u)}\). Thus

\[
\frac{e^{-s\delta_s(u)}-1}{s}
\longrightarrow-\log c_{v(u)}.
\]

For \(0<s\leq1\), the absolute value is bounded by a constant independent of \(u\). Since \(e^{-h}\) is integrable, dominated convergence proves (1). ∎

If all Newton vertex coefficients equal one, the result is

\[
I_F(s)=H_Fs^{-d}+o(s^{1-d}).
\tag{2}
\]

This proves a zero first correction directly from the positive integral. Meromorphic continuation, when available, identifies it as the vanishing coefficient of the pole of order \(d-1\).

## Graph normalization

For a unit-coefficient graph Kirchhoff polynomial \(\Psi\), every vertex coefficient of

\[
F=\frac{\Psi^2}{\prod x_e}
\]

is one. Indeed, an exposed vertex of the Newton polytope of \(\Psi^2\) is twice an exposed spanning-tree-complement monomial. The only pair producing that exposed exponent consists of two copies of the same monomial, each with coefficient one. Dehomogenizing one edge preserves this property.

For a primitive completed four-regular graph, \(d=m-1\). Combining (2) with the gamma expansion gives

\[
J_G(s)=\frac{\Gamma(2s)}{\Gamma(s)^m}I_G(s)
=\frac{H_G}{2}
\left[1+(m-2)\gamma s+o(s)\right],
\tag{3}
\]

where \(\gamma\) is Euler's constant. Thus the one-sided logarithmic derivative at zero is

\[
\left.\frac{d}{ds}\log J_G(s)\right|_{0+}
=(m-2)\gamma.
\tag{4}
\]

The proposed interpolation theorem identifies this with the ordinary derivative of the holomorphic continuation. The integral proof of the one-sided formula itself does not require that theorem.

The same calculation for a primitive \(2h\)-regular graph uses \(F=\Psi^h/\prod x_e^{h-1}\) and gives

\[
J_Q(s)=\frac{H_Q}{h}
\left[1+(m-h)\gamma s+o(s)\right].
\tag{5}
\]

Parallel edges cause no problem when kept as distinct variables: each spanning-tree monomial still has coefficient one.

## Exponential multiplier

The exponential-normalization corollary in [rational-prefactor rigidity](rational-prefactor-rigidity.md) reduces the specified family of multipliers to

\[
J_2(s)=A^sJ_1(s),\qquad A>0,
\]

with equal graph sizes. Formula (4) gives identical logarithmic derivatives at zero for the two endpoints. Differentiating this identity there therefore yields \(\log A=0\). Hence

\[
\boxed{A=1.}
\]

No equality at \(s=1\) is needed. Thus rational prefactors, the stated complementary gamma factors, and arbitrary positive exponential normalizations all collapse to multiplier one under that theorem's hypotheses. The rational-power condition used in its prime calculation is itself forced by the normalized Martin ratio at an index clearing the gamma denominators. The restriction to the stated multiplier class remains material.

## Weighted-polynomial distinction

For the weighted quadratic countermodel, the log-coordinate expression is

\[
F=[2\sqrt A\cosh u+2\sqrt B\cosh v+2\sqrt C\cosh w]^2,
\qquad dy=2\,du\,dv\,dw.
\]

Applying (1) in these coordinates with the stated volume factor gives the coefficient \(-4\log(ABC)\) recorded in [the monotonicity note](monotonicity-limit.md). Its vertex coefficients need not be one. Thus those weighted examples do not share the graph normalization (3), despite retaining convergence, square form, stability, and integer normalized coefficient sequences.

This distinguishes an additional graph-polynomial constraint; it does not prove that matching (3), matching a single period, or matching finitely many expansion coefficients determines the full Martin sequence.
