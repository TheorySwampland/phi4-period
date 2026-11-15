# Monotonicity and the single-period obstruction

Research date: 2026-11-15. The unnormalized graph Mellin integral is completely monotone, but the dimensionally normalized period family is not, except for the unit graph. An exact weighted basis-polynomial countermodel shows that complete monotonicity, square form, real stability, full lattice, and Martin integrality together still do not make the physical evaluation injective outside the graph class. No sign-ordering theorem for arbitrary pairs of unweighted graphic basis polynomials is proved here.

## Complete monotonicity of the Mellin integral

For a primitive completed four-regular graph, write

\[
L(x)=\frac{\Psi(x,1)^2}{\prod_e x_e},\qquad
I(s)=\int_{\mathbb R^d}L(e^y)^{-s}\,dy.
\]

The positive first Martin invariant supplies two complementary spanning-tree monomials \(U,V\) of \(\Psi\), with \(UV=\prod_e x_e\). Since their coefficients are one,

\[
L(x)\geq\frac{(U+V)^2}{UV}\geq4.
\tag{1}
\]

Consequently

\[
(-1)^k I^{(k)}(s)
=\int (\log L(e^y))^kL(e^y)^{-s}\,dy>0
\qquad(s>0,\ k\geq0).
\tag{2}
\]

Differentiation is justified by bounding a fixed logarithm power times \(L^{-s}\) by a constant times \(L^{-s/2}\), whose integral converges. Thus \(I\) is completely monotone. Equivalently, it is the Laplace transform of the positive measure obtained by pushing Lebesgue measure forward under \(y\mapsto\log L(e^y)\), supported in \([\log4,\infty)\).

This property concerns each individual family. The difference of two such positive measures can have both signs, and equality of one Laplace value does not determine either measure.

## The normalized family is not completely monotone

Let \(m=2|V(G)|-4\) and

\[
J(s)=\frac{\Gamma(2s)}{\Gamma(s)^m}I(s).
\]

For \(s\geq1\), equation (1) gives \(I(s)\leq4^{1-s}I(1)\). Stirling's formula therefore yields

\[
\log J(s)\leq-(m-2)s\log s+O(s).
\tag{3}
\]

If \(m>2\), this positive function decays faster than every exponential. A nonzero completely monotone function cannot do that: by the [Bernstein–Hausdorff–Widder representation](https://link.springer.com/article/10.1007/s13324-025-01136-9), it is a positive Laplace transform. Some bounded interval \([0,B]\) has positive finite measure, giving the lower bound \(c e^{-Bs}\) for a fixed \(c>0\), contrary to (3).

In fact \(J\) cannot be globally log-convex either. A finite convex function \(\log J\) has an affine supporting lower bound at any interior point, again contradicting (3). The doubled-triangle unit has \(m=2\) and \(J(s)=1\), so it is the expected exception.

Thus complete monotonicity of \(J\) itself is not a possible general graph-specific route to the converse. Complete monotonicity of \(I\) remains true but needs additional information comparing two graph measures.

The later [small-Mellin normalization](small-mellin-normalization.md) gives an even more direct obstruction: \(J'(0+)/J(0)=(m-2)\gamma>0\) for every nonunit graph. Thus \(J\) initially increases from its finite value at zero, contradicting complete monotonicity. This uses the Newton vertex coefficients being one and does not require the Laplace representation theorem. The large-\(s\) argument above also excludes global log-convexity.

## A valid ordering criterion

For two polynomials on the same positive projective domain, if

\[
\Psi_1(x)\leq\Psi_2(x)\qquad(x>0),
\]

then \(I_1(s)\geq I_2(s)\) for every \(s>0\). If the polynomials are not identical, their difference is positive on a nonempty open set, so every inequality of integrals is strict. Hence equality at \(s=1\) forces identical polynomials within any such pointwise-ordered pair. Coefficientwise ordering, including inclusion of basis supports with unit coefficients, is a sufficient special case.

No argument here establishes that arbitrary graphic basis polynomials can be put into this order. A condition allowing the difference of measures to change sign once would also be insufficient by itself: one zero of a Laplace transform is compatible with a nonzero signed measure.

## Exact square-form countermodel

The [weighted basis construction](weighted-basis-countermodel.md) supplies

\[
\begin{aligned}
\Psi_1={}&3(x_1x_2+x_1x_3+x_1x_4)
+x_2x_3+x_2x_4+x_3x_4,\\
\Psi_2={}&2x_1x_2+2x_1x_3+6x_1x_4
+x_2x_3+x_2x_4+x_3x_4.
\end{aligned}
\]

Both are positive integer homogeneous multiaffine polynomials of degree two in four variables, with the basis support of \(U_{2,4}\). Their convergent squared periods are exactly equal:

\[
P(\Psi_1)=P(\Psi_2)
=\frac4{3\sqrt3}\operatorname{Cl}_2(\pi/3),
\]

whereas their normalized first Martin-type terms are 9 and 10. The construction proves integrality at every replication index, not merely those checked in its exact record. It also preserves full exponent lattice and real stability. A common matroid two-sum raises the example to degree three in six variables, with first terms 27 and 30.

These are weighted basis polynomials, not ordinary coefficient-one matroid basis enumerators or graphic Kirchhoff polynomials. Therefore they do not refute the specified graph conjecture. They do show that a proof must use more than the listed general analytic and arithmetic properties; the unit-coefficient and graphic restrictions have not been eliminated.

## Explicit behavior of the countermodel family

For a general positive quadratic

\[
\Psi=a x_1x_2+b x_1x_3+c x_1x_4
+d x_2x_3+e x_2x_4+f x_3x_4,
\]

put \(A=af\), \(B=be\), \(C=cd\). In logarithmic coordinates with \(x_4=1\), the invertible linear substitutions

\[
u_0=\tfrac12\log(x_1x_2/x_3),\quad
v_0=\tfrac12\log(x_1x_3/x_2),\quad
w_0=\tfrac12\log(x_1/(x_2x_3))
\]

have absolute Jacobian \(dy=2\,du_0\,dv_0\,dw_0\). Translating the three coordinates absorbs the ratios \(a/f,b/e,c/d\), and gives

\[
I_{A,B,C}(s)=2\int_{\mathbb R^3}
\left[2\sqrt A\cosh u+2\sqrt B\cosh v+2\sqrt C\cosh w\right]^{-2s}
\,du\,dv\,dw.
\tag{4}
\]

Its minimum Laurent value is

\[
\lambda=4(\sqrt A+\sqrt B+\sqrt C)^2.
\]

The two countermodel triples are \((3,3,3)\) and \((2,2,6)\), giving

\[
\lambda_1=108,
\qquad\lambda_2=56+32\sqrt3>108.
\tag{5}
\]

The elementary Laplace principle gives \(s^{-1}\log I_i(s)\to-\log\lambda_i\). Hence \(I_1(s)>I_2(s)\) for all sufficiently large \(s\), and the full Mellin families differ without needing the proposed pole interpolation.

They also have the same Hepp constant but opposite ordering near zero. Rescale \((u,v,w)\) by \(1/s\) in (4). The limiting support function is \(2\max(|u|,|v|,|w|)\), and

\[
I_{A,B,C}(s)=\frac{12}{s^3}
-\frac{4\log(ABC)}{s^2}+o(s^{-2}).
\tag{6}
\]

To justify both coefficients, the integral of \(e^{-2\max|u_i|}\) is six, with an equal contribution of one from each of its six dominant-coordinate cones. The external Jacobian factor is two. Away from cone boundaries, the dominant squared coefficient is respectively \(A,B,C\), each on two cones. Bounded log-sum corrections and dominated convergence give the first derivative of the rescaled integral at zero, namely \(-4\log(ABC)\).

Thus

\[
I_1(s)-I_2(s)
=-\frac{4\log(9/8)}{s^2}+o(s^{-2})<0
\]

for sufficiently small positive \(s\), even though the ordering is reversed for large \(s\) and the functions agree exactly at \(s=1\). This is a concrete sign-variation obstruction within the weighted, real-stable, squared-multiaffine class. The unresolved requirement is a restriction specific enough to the unweighted graphic subclass to exclude such behavior there.
