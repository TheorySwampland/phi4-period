# Strict period order at rank three on six elements

Research date: 2026-11-15. This supplies the missing analytic comparison in the [coefficient-one rank-three classification](rank3-matroid-classification.md). All six convergent classes have different periods. The proof uses a strict inequality after two elementary integrations; it does not compare numerical approximations or assume an independence statement about special constants.

## Polynomial convention

Write \(x_{ijk}=x_ix_jx_k\), and let \(e_3(x_1,\ldots,x_6)\) be the elementary symmetric cubic. For a collection \(H\) of forbidden triples, put

\[
\Psi_H=e_3-\sum_{B\in H}x_B,
\qquad
P_H=\left.\int_{\mathbb R_{>0}^{5}}\Psi_H^{-2}
\prod_{i\ne j}dx_i\right|_{x_j=1}.
\]

Homogeneity of degree three in six variables makes this projective integral independent of the gauge variable \(x_j\). Use the following representatives:

\[
\begin{aligned}
H_0&=\varnothing,\\
H_1&=\{123\},\\
H_D&=\{123,456\},\\
H_I&=\{123,145\},\\
H_3&=\{123,145,246\},\\
H_4&=\{123,145,246,356\}.
\end{aligned}
\tag{1}
\]

Here \(D\) denotes two disjoint forbidden triples, and \(I\) two intersecting ones. The classification establishes that these exhaust the convergent coefficient-one rank-three matroid basis polynomials on six elements, up to relabeling.

## Comparison supplied by inclusion

If \(H\subsetneq H'\), then

\[
\Psi_H(x)>\Psi_{H'}(x)\qquad(x>0).
\]

Whenever the periods are finite, this gives \(P_H<P_{H'}\). Therefore the only comparison needed for a total order is between \(H_D\) and \(H_I\).

Finiteness can also be anchored directly at \(H_4\). Label the edges of \(K_4\) as

\[
1=AB,\quad2=AC,\quad3=BC,\quad
4=AD,\quad5=BD,\quad6=CD.
\]

Its four triangles are precisely \(H_4\), so \(\Psi_{H_4}\) is its spanning-tree polynomial. The self-duality of \(K_4\), or the complementary-variable inversion, identifies its projective period with the convergent Symanzik period of the primitive \(K_5\) decompletion. Thus \(P_{H_4}<\infty\). The inclusions in (1) give finiteness of \(P_{H_0},P_{H_1},P_{H_I},P_{H_3}\). The integrated comparison below then proves finiteness of \(P_{H_D}\) as well.

## Two-variable integral

For \(a,b,c,d>0\), Tonelli's theorem and an elementary integral give

\[
\begin{aligned}
\int_0^\infty\!\int_0^\infty
\frac{dx\,dy}{(axy+bx+cy+d)^2}
&=\int_0^\infty\frac{dy}{(ay+b)(cy+d)}\\
&=T(ad,bc),
\end{aligned}
\]

where

\[
T(L,K)=\frac{\log(L/K)}{L-K}
=\int_0^1\frac{dt}{tL+(1-t)K}.
\tag{2}
\]

At \(L=K\), the removable value is \(1/L\). The integral representation shows that \(T(L,K)\) is strictly decreasing in \(K>0\) for every fixed \(L>0\).

## The disjoint-pair inequality

Set \(x=x_1\), \(y=x_6\), and retain the four variables \(x_2,x_3,x_4,x_5\). Define

\[
A=x_2x_3,\qquad B=x_4x_5,\qquad
U=(x_2+x_3)(x_4+x_5),
\]

and let \(s_1,s_3\) be the elementary symmetric polynomials of degrees one and three in those four retained variables. Their elementary symmetric quadratic is \(U+A+B\). Consequently

\[
e_3=s_1xy+(U+A+B)(x+y)+s_3.
\]

For the intersecting deletion pattern,

\[
\Psi_{H_I}=s_1xy+Ux+(U+A+B)y+s_3.
\tag{3}
\]

For the disjoint deletion pattern,

\[
\Psi_{H_D}=s_1xy+(U+B)x+(U+A)y+s_3.
\tag{4}
\]

Choose the projective gauge \(x_5=1\), so \(x,y\) are both integrated over \((0,\infty)\). For every fixed positive \(x_2,x_3,x_4\), the two double integrals have the same first parameter

\[
L=s_1s_3>0.
\]

Their second parameters are

\[
K_I=U(U+A+B),\qquad
K_D=(U+A)(U+B)=K_I+AB>K_I.
\]

Equation (2) therefore gives the pointwise strict inequality

\[
\int_0^\infty\!\int_0^\infty\Psi_{H_D}^{-2}\,dx\,dy
<
\int_0^\infty\!\int_0^\infty\Psi_{H_I}^{-2}\,dx\,dy.
\]

All original integrands are positive, so Tonelli applies without assuming finiteness in advance. Since the right-hand period is already finite, integrating the displayed comparison over the three retained variables proves both finiteness and

\[
\boxed{P_{H_D}<P_{H_I}.}
\tag{5}
\]

For an explicit positive difference certificate, subtract the two representations in (2):

\[
T(L,K_I)-T(L,K_D)
=AB\int_0^1
\frac{1-t}
{[tL+(1-t)K_I][tL+(1-t)K_D]}\,dt>0.
\tag{6}
\]

The inequality remains strict after integration because its integrand is continuous and strictly positive on any compact positive box of retained variables and any compact subinterval of \(0<t<1\).

## Complete strict order

Combining (5) with the inclusions

\[
H_0\subsetneq H_1\subsetneq H_D,
\qquad
H_1\subsetneq H_I\subsetneq H_3\subsetneq H_4
\]

gives the exact total order

\[
\boxed{
P_{H_0}<P_{H_1}<P_{H_D}<P_{H_I}<P_{H_3}<P_{H_4}.
}
\tag{7}
\]

Together with the finite classification, this excludes equal periods between distinct isomorphism classes of convergent coefficient-one rank-three matroid basis polynomials on six elements. Isomorphic basis polynomials have identical periods and normalized sequences by relabeling. Thus the weighted countermodel cannot shed its coefficient weights within this entire small matroid class.

## Positive Mellin parameter

The comparison is valid for every positive real Mellin parameter. For \(s>0\), integration in \(x\) by the beta integral gives

\[
\int_0^\infty\!\int_0^\infty
\frac{x^{s-1}y^{s-1}}{(axy+bx+cy+d)^{2s}}\,dx\,dy
=\mathrm B(s,s)\int_0^\infty
\frac{y^{s-1}}{[(ay+b)(cy+d)]^s}\,dy.
\]

Put \(y=(b/a)t\), followed by \(t=z/(1-z)\). The result is

\[
T_s(L,K)=\mathrm B(s,s)\int_0^1
\frac{z^{s-1}(1-z)^{s-1}}{[(1-z)L+zK]^s}\,dz,
\qquad L=ad,\quad K=bc.
\tag{8}
\]

This is strictly decreasing in \(K\) for every \(s>0\). The retained-variable factors in the full projective Mellin integral are common and positive. Thus \(I_{H_D}(s)<I_{H_I}(s)\) for every positive \(s\). Monomial inclusion supplies the remaining comparisons, giving

\[
I_{H_0}(s)<I_{H_1}(s)<I_{H_D}(s)<I_{H_I}(s)
<I_{H_3}(s)<I_{H_4}(s)\qquad(s>0).
\]

The \(K_4\) Mellin family is finite throughout \(s>0\); Tonelli and these comparisons give finiteness of all other families. Since the six-variable normalization \(\Gamma(2s)/\Gamma(s)^6\) is common and positive, the corresponding normalized \(J\) families have the same strict order.

The conclusion is restricted to rank three on six elements. It does not establish single-period injectivity for larger unweighted matroids or for all primitive graphs. No explicit special-function evaluation of any of the six periods is needed for the exclusion.
