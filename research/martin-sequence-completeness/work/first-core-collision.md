# Origin collision of the two first-core exteriors

Research date: 2026-11-15. Scope: the fixed exteriors \(F_{31}^{(r)}\) and \(F_{35}^{(r)}\) in [first-core-exterior.md](first-core-exterior.md), in integer dimension \(D=4r\geq2\), with \(z=\epsilon e\), \(|e|=1\), and \(\epsilon\downarrow0\). The computation is purely structural and examines exactly thirty-two internal subsets for each graph.

Both exteriors have the same unique chain of three nonempty marginal collision clusters. Its successive quotients are a bubble, a tetrahedron, and a bubble. This proves matching cubic logarithmic growth and gives the same explicit positive contribution to its leading coefficient. A complete uniform estimate identifying that contribution with the *entire* leading coefficient has not been supplied here. In particular, this note does not assert equality of the two exteriors.

## Exact cluster certificate

For an internal subset \(I\), let \(E_I\) count the edges whose endpoints lie in \(I\cup\{0,z\}\). There is no direct \(0z\) edge. Scaling all vertices of \(I\), together with the separation \(z\), by \(\epsilon\) gives the factor

\[
\epsilon^{2r d(I)},\qquad d(I)=2|I|-E_I.
\]

The [script](first_core_collision.py) reads the previously checked edge lists directly from [first-core-exterior.json](first-core-exterior.json). The [result](first-core-collision.json) preserves all sixty-four subset records, the quotient edge multisets, and the other-region convergence margins.

| Exterior | Nonempty marginal subsets \(d(I)=0\), in inclusion order |
| --- | --- |
| \(31\) | \(\{Y\}\subset\{X,Y,U,W\}\subset\{X,Y,U,V,W\}\) |
| \(35\) | \(\{A\}\subset\{A,C,H,E\}\subset\{A,B,C,H,E\}\) |

There are no subsets with negative defect. Including the empty subset, the defect distributions are

\[
\begin{array}{c|rrrr}
&d=0&d=1&d=2&d=3\\ \hline
31&4&16&12&0\\
35&4&14&8&6.
\end{array}
\]

For completeness, the same subset list also checks the regions needed to control this collision:

* A cluster attached only to \(0\), only to \(z\), or only to the fixed point \(1\) has defect at least one.
* A free internal collision with \(|I|\geq2\) has defect \(2(|I|-1)-E_{\mathrm{internal}}(I)\geq1\).
* A subset escaping to infinity has decay defect \(E_{\mathrm{incident}}(I)-2|I|\geq1\).

Thus the only marginal scale variables are those of the displayed fused-origin chain. The different defect histograms are not themselves evidence that the exteriors differ; no invariance claim is made for those counts.

## Quotient residue

Fuse the two colliding external points to a root \(R\). Contract each preceding marginal cluster when passing to the next one. The exact quotient edge lists are:

| Stage | Exterior \(31\) | Exterior \(35\) |
| --- | --- | --- |
| Inner | Two parallel edges \(RY\) | Two parallel edges \(RA\) |
| Middle | \(K_4\) on \(R,X,U,W\) | \(K_4\) on \(R,C,H,E\) |
| Outer | Two parallel edges \(RV\) | Two parallel edges \(RB\) |

The fixed edges to the point \(1\) approach unit factors on this flag, because \(|1|=1\).

Write

\[
\kappa_r=\frac{|S^{D-1}|}{\pi^{D/2}}=\frac{2}{\Gamma(2r)}
\]

and define the convergent tetrahedron projective integral

\[
\mathcal K_r=
\int d\mu_D(u)d\mu_D(v)\,
g_r(0,u)g_r(0,v)g_r(u,v)
g_r(u,\omega)g_r(v,\omega),
\qquad |\omega|=1.
\]

It is the uniformly weighted completed \(K_5\) period in dimension \(4r\). At \(r=1\), the established evaluation is \(\mathcal K_1=6\zeta(3)\).

The bubble shell has residue \(\kappa_r\): its radial measure is \(\kappa_r\,d\rho/\rho\). The tetrahedron shell has residue \(\kappa_r\mathcal K_r\), by fixing one internal radius and integrating the other two vertices projectively. The integral defining \(\mathcal K_r\) converges, so the projective cutoff can be removed monotonically.

Consequently the residue product along the unique flag is

\[
\mathcal R_r=\kappa_r^3\mathcal K_r.
\tag{1}
\]

This number is exactly the same for both graphs.

## Positive cubic contribution

Put \(L=\log(1/\epsilon)\). A complete lower-bound argument gives

\[
\boxed{\qquad
\liminf_{\epsilon\downarrow0}
\frac{F_{j}^{(r)}(\epsilon e)}{L^3}
\ \geq\ \frac{\kappa_r^3\mathcal K_r}{6},
\qquad j=31,35.
\qquad}
\tag{2}
\]

To prove it, retain only configurations with three strongly separated scales: the inner single vertex has radius \(\rho_1\), a chosen middle tetrahedron vertex has radius \(\rho_2\), and the remaining outer vertex has radius \(\rho_3\). Use \(U\) as the middle pivot for graph \(31\), and \(E\) for graph \(35\).

First restrict the two middle projective variables to a compact domain that avoids their collision divisors and has all relevant distances between \(1/M\) and \(M\). Its positive integral \(\mathcal K_{r,M}\) increases to \(\mathcal K_r\) as \(M\to\infty\). Restrict the radial scales by

\[
M\epsilon<\rho_1,\qquad
M^2\rho_1<\rho_2,\qquad
M^2\rho_2<\rho_3,\qquad
\rho_3<\delta.
\]

On this domain every edge crossing two scales has, uniformly in the retained angles, the factor of its corresponding quotient edge up to a multiplicative error tending to one as \(M\to\infty\). The edges to \(1\) have an additional error tending to one as \(\delta\to0\). The shift by \(\epsilon e\) is negligible on the inner shell for the same reason.

The angular and projective factors are therefore bounded below by a factor tending to \(\kappa_r^3\mathcal K_{r,M}\). The three ordered logarithmic scales have volume

\[
\frac{(L-O(\log M)-O(|\log\delta|))_+^3}{3!}.
\]

Take \(\epsilon\to0\) with \(M,\delta\) fixed, then remove the projective cutoff and let \(\delta\to0\). Positivity permits discarding the complementary regions and gives (2).

In four dimensions this lower coefficient is

\[
\frac{2^3\cdot6\zeta(3)}6=8\zeta(3).
\tag{3}
\]

No numerical integral has been used to obtain it.

## Logarithmic degree

The cluster certificate also gives

\[
F_j^{(r)}(\epsilon e)=O_r((1+L)^3).
\tag{4}
\]

Here is the sector argument for the logarithmic degree, distinct from an exact coefficient estimate. Partition the finite configuration space into finitely many nested collision sectors, obtained by ordering the pairwise distance scales and anchoring a cluster at a marked point when it meets that point. Tree relative coordinates give a radial scale for each nested cluster. A pinned internal cluster contributes the exponent \(2r\,d(I)\); a free cluster contributes \(2r(2(|I|-1)-E_{\mathrm{internal}}(I))\).

Every strictly positive exponent sums geometrically over its dyadic scale and contributes a bound independent of \(L\). A zero exponent contributes at most one logarithmic scale sum between \(\epsilon\) and a fixed radius. A sector can contain at most the three zero-exponent clusters listed above. Below the separation scale \(\epsilon\), clusters see \(0\) and \(z\) separately and have strictly positive defects. The infinity sectors have strictly positive decay defects as well. Summing the finitely many sector types gives (4).

Together, (2) and (4) establish cubic logarithmic growth in the two-sided order sense

\[
F_j^{(r)}(\epsilon e)=\Theta_r(L^3).
\]

The coarse sector bounds retain all regions but use inequalities, so they do not identify the constant in (4) with the lower coefficient in (2).

## Exact coefficient target and remaining estimate

The unique-flag calculation suggests the sharper common asymptotic

\[
F_{31}^{(r)}(\epsilon e),F_{35}^{(r)}(\epsilon e)
\stackrel{?}{=}
\frac{\kappa_r^3\mathcal K_r}{6}L^3+o(L^3).
\tag{5}
\]

Equation (5) is deliberately left as a target, rather than asserted from the matching flags. To complete it, one must show that the complementary projective tails of the middle tetrahedron and the regions where successive scales are not well separated contribute \(o(L^3)\), uniformly as the cutoff is removed.

The explicit exterior formulas make a possible proof concrete. For graph \(31\), use \(R=|U|\), and in the logarithmic window \(R=\epsilon^t\), \(0<t<1\), the three factors have the expected limits

\[
\frac{T_r(0,\epsilon e,U)}{g_r(U)L}\to\kappa_r(1-t),\qquad
\frac{T_r(1,\epsilon e,U)}L\to\kappa_r t,
\]

while the remaining two-loop kernel divided by \(g_r(U)\) tends to \(\mathcal K_r\). For graph \(35\), the first two-loop block carries the two bubble logarithms and the second block tends to the same projective tetrahedron. Uniform domination in these windows, including their endpoints, would turn the formal integral \(\int_0^1t(1-t)\,dt=1/6\) into (5).

No such uniform endpoint estimate is silently included in the structural certificate. Matching the top flag therefore supplies no decisive mismatch, and it does not settle the pointwise exterior identity. The lower logarithmic coefficients or the full recoupling remain necessary targets.

## Reproducibility

The structural command is

    uv run research/martin-sequence-completeness/work/first_core_collision.py

It enumerates only the two sets of thirty-two subsets and their quotient edge lists, and completes in well under one second on the current machine. It performs no Martin-prefix calculation or quadrature. The input and root report were not modified.
