# Logarithmic residue of the split triangle cluster

Research date: 2026-11-15. This derives the leading collision asymptotic for the split attachment pattern \(AB,BC,AD\), with all regions retained. The coefficient is the tetrahedron period multiplied by the normalized radial factor two. The proof gives an \(o(\log(1/\epsilon))\) remainder; it does not claim a bounded remainder.

## Kernel and statement

Use

\[
g(u)=|u|^{-2},\qquad d\mu(u)=\frac{d^4u}{\pi^2}.
\]

Fix distinct points \(B,D\), both different from \(0\), and a unit vector \(e\). Put \(A=0\), \(C=\epsilon e\), and consider

\[
\begin{aligned}
\mathcal S_\epsilon
=\int d\mu(x)d\mu(y)d\mu(z)\,
&g(x)g(x-B)\,
g(y-B)g(y-\epsilon e)\,
g(z)g(z-D)\\
&{}\times g(x-y)g(y-z)g(z-x).
\end{aligned}
\tag{1}
\]

The three internal vertices carry the pairs \(AB,BC,AD\), respectively. Define

\[
P_\triangle
=\int d\mu(u)d\mu(v)\,
g(u)g(v)g(u-v)g(u-\omega)g(v-\omega),
\qquad |\omega|=1.
\tag{2}
\]

This is the period of the decompleted tetrahedron \(K_4\), with the edge \(0\omega\) contributing the constant one. The supplied source records \(P_\triangle=6\zeta(3)\) in precisely this normalization.

**Proposition.** As \(\epsilon\downarrow0\),

\[
\boxed{\quad
\mathcal S_\epsilon
=2P_\triangle\,g(B)^2g(D)\log(1/\epsilon)
+o(\log(1/\epsilon)).
\quad}
\tag{3}
\]

In particular, the coefficient is

\[
\frac{12\zeta(3)}{|B|^4|D|^2}>0.
\]

The factor two refers to a cutoff in length \(\epsilon\). Equivalently, the coefficient of \(\log(1/\epsilon^2)\) is \(P_\triangle g(B)^2g(D)\).

## Exact homogeneous shell residue

Let

\[
K_0(x,y,z)=
g(x)g(y)g(z)g(x-y)g(y-z)g(z-x),
\qquad
\rho=\max(|x|,|y|,|z|).
\]

For any \(0<r_0<r_1\),

\[
\int_{r_0<\rho<r_1} K_0\,d\mu(x)d\mu(y)d\mu(z)
=2P_\triangle\log(r_1/r_0).
\tag{4}
\]

To prove this exactly, write \(y=r\omega\), \(x=ru\), \(z=rv\), where \(|\omega|=1\). Homogeneity gives the radial measure \(dr/r\), and

\[
\rho=r\,m(u,v),\qquad m(u,v)=\max(1,|u|,|v|).
\]

For every fixed \(u,v,\omega\), the radial interval is

\[
\frac{r_0}{m(u,v)}<r<\frac{r_1}{m(u,v)},
\]

whose \(dr/r\) integral is \(\log(r_1/r_0)\), independent of \(u,v\). The remaining \(u,v\) integral is (2), and

\[
\frac{\operatorname{area}(S^3)}{\pi^2}=2.
\]

Tonelli's theorem applies because the integrand is nonnegative and \(P_\triangle\) is finite. This proves (4), including the normalization of the projective angular residue.

## Exact cutoff bubble

For \(0<\epsilon<R\),

\[
\boxed{\quad
\int_{|y|<R}d\mu(y)\,g(y)g(y-\epsilon e)
=1+2\log(R/\epsilon).
\quad}
\tag{5}
\]

The spherical mean of the harmonic propagator is

\[
\frac1{\operatorname{area}(S^3)}
\int_{S^3}g(r\omega-\epsilon e)\,d\omega
=\frac1{\max(r^2,\epsilon^2)}.
\]

For \(r<\epsilon\), this is the mean-value property in the ball centered at zero; for \(r>\epsilon\), the same spherical potential is rotationally symmetric and harmonic as a function of the interior point, so it equals its value at zero. Radial integration consequently gives

\[
2\int_0^R\frac{r\,dr}{\max(r^2,\epsilon^2)}
=2\int_0^\epsilon\frac{r\,dr}{\epsilon^2}
+2\int_\epsilon^R\frac{dr}{r},
\]

which is (5). In particular, the inner region below the displacement scale is retained rather than discarded.

## Squeeze for the shifted local kernel

Define

\[
K_\epsilon(x,y,z)=
g(x)g(y-\epsilon e)g(z)
g(x-y)g(y-z)g(z-x),
\]

and for fixed \(\delta>0\),

\[
I_\epsilon(\delta)=
\int_{\rho<\delta}K_\epsilon\,d\mu(x)d\mu(y)d\mu(z).
\]

For fixed nonzero \(y\), scaling and rotation in (2) give the exact identity

\[
\int d\mu(x)d\mu(z)\,
g(x)g(z)g(x-y)g(z-y)g(x-z)
=\frac{P_\triangle}{|y|^2}.
\tag{6}
\]

Extending the \(x,z\) integrations to all space therefore yields

\[
I_\epsilon(\delta)
\leq P_\triangle\bigl[1+2\log(\delta/\epsilon)\bigr]
\qquad(0<\epsilon<\delta).
\tag{7}
\]

For a matching lower bound, let

\[
P_M=\int_{|u|,|v|<M}d\mu(u)d\mu(v)\,
g(u)g(v)g(u-v)g(u-\omega)g(v-\omega),
\qquad M>1.
\]

Rotation makes \(P_M\) independent of \(\omega\), and monotone convergence gives \(P_M\uparrow P_\triangle\).

Restrict the local integration to

\[
|y|<\delta/M,\qquad |x|,|z|<M|y|.
\]

This region lies inside \(\rho<\delta\). Its \(x,z\) integral is \(P_M/|y|^2\), so (5) gives

\[
I_\epsilon(\delta)
\geq P_M\bigl[1+2\log(\delta/(M\epsilon))\bigr]
\qquad(0<\epsilon<\delta/M).
\tag{8}
\]

For fixed \(M\), divide (7)–(8) by \(\log(1/\epsilon)\) and let \(\epsilon\downarrow0\). Then let \(M\to\infty\). The result is

\[
\boxed{\quad
\lim_{\epsilon\downarrow0}
\frac{I_\epsilon(\delta)}{\log(1/\epsilon)}
=2P_\triangle.
\quad}
\tag{9}
\]

This proves the coefficient without a sector-power-counting assertion or an assumed exchange of a collision limit with a divergent integral. The upper bound also proves finiteness of the entire local region for every positive \(\epsilon\).

## Exterior region

For fixed sufficiently small \(\delta>0\), the contribution to (1) from \(\rho\geq\delta\) is uniformly \(O(1)\) as \(\epsilon\downarrow0\). The [exterior-bound lemma](triangle-outside-bound.md) supplies the complete estimate.

Its useful domination step is as follows. On \(|x|\geq\delta\), integrate \(y,z\) first. This is a positive seven-propagator, two-vertex integral, with Schwinger form \(U/\mathcal F_\epsilon^3\). The external-distance polynomial \(\mathcal F_\epsilon\) has nonnegative coefficients. For small \(\epsilon\), replacing its anchor \(\epsilon e\) by \(0\) changes every nonzero limiting external squared distance by a factor at least \(1/4\); distances that vanish in the limit add nonnegative terms. Thus the conditional integral is bounded by \(64\) times its coalesced value. The same argument applies on \(|z|\geq\delta\). On \(|y|\geq\delta\), the shifted propagator is directly bounded by \(4g(y)\).

The remaining coalesced integral on \(\rho\geq\delta\) is finite. The companion lemma controls its finite collisions and infinity using bounded-bubble estimates and integrable shell bounds. Hence no additional logarithm is hidden outside the shrinking-origin analysis.

## Freezing the nonsingular spokes

Write the remaining three propagators as

\[
h(x,y,z)=g(x-B)g(y-B)g(z-D),
\qquad h(0,0,0)=g(B)^2g(D).
\]

Choose \(\delta\) smaller than a fixed fraction of \(|B|\), \(|D|\), and \(|B-D|\). On \(\rho\leq\delta\), the function \(h\) is positive and smooth. Let \(m_\delta\) and \(M_\delta\) be its minimum and maximum on that closed region; then

\[
m_\delta,M_\delta\longrightarrow g(B)^2g(D)
\qquad(\delta\downarrow0).
\]

Positivity, (9), and the exterior bound imply

\[
2P_\triangle m_\delta
\leq \liminf_{\epsilon\downarrow0}
\frac{\mathcal S_\epsilon}{\log(1/\epsilon)}
\leq \limsup_{\epsilon\downarrow0}
\frac{\mathcal S_\epsilon}{\log(1/\epsilon)}
\leq2P_\triangle M_\delta.
\]

Letting \(\delta\downarrow0\) proves (3).

## Source and scope

The period normalization and \(P(K_4)=6\zeta(3)\) are given in the [supplied Schnetz source](../input/arxiv-2505.02578v1/source/main.tex), equation with source label “PG” and the paragraph following its parametric formula. The shell, cutoff-bubble, and squeeze calculations are derived above.

The result concerns this split collision pattern with \(B,D,0\) distinct. It does not identify the asymptotic of an aligned pattern with marginal proper subclusters. The proof establishes the leading logarithmic coefficient and an \(o(\log(1/\epsilon))\) remainder; a sharper bounded remainder would require additional estimates not used here.
