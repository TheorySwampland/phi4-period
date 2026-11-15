# Uniform bound outside the shrinking triangle cluster

Research date: 2026-11-15. This proves the uniform outside-region bound needed for the split-pattern triangle collision. It does not compute the logarithmic residue, which is handled in the companion cluster argument.

Write \(g(u)=|u|^{-2}\) and \(d\mu(u)=d^4u/\pi^2\). Fix distinct \(B,D\in\mathbb R^4\setminus\{0\}\), a unit vector \(e\), and

\[
F_\epsilon(x,y,z)=
g(x)g(x-B)g(y-B)g(y-\epsilon e)g(z)g(z-D)
g(x-y)g(y-z)g(z-x).
\]

Let \(\rho=\max(|x|,|y|,|z|)\).

**Lemma.** For every fixed \(\delta>0\), there are \(\epsilon_0>0\) and \(C_\delta<\infty\) such that

\[
\int_{\rho\geq\delta}F_\epsilon\,d\mu(x)d\mu(y)d\mu(z)
\leq C_\delta
\qquad(0<\epsilon<\epsilon_0).
\tag{1}
\]

The proof retains all collisions at \(0,B,D\), all relative internal collisions, and infinity.

## Positive parameter comparison

We use two elementary two-integration-vertex comparisons. For a scalar network with \(E\) unit propagators and two integrated points in four dimensions, Schwinger parameters and Gaussian integration give

\[
T(\xi)=\Gamma(E-4)
\int_{\sum\alpha_e=1,\ \alpha_e>0}
\frac{U(\alpha)^{E-6}}{\mathcal F(\alpha;\xi)^{E-4}}\,d\alpha,
\qquad E=5\ \text{or}\ 7.
\tag{2}
\]

Here \(U\) is the determinant of the \(2\times2\) internal quadratic-form matrix, and

\[
\mathcal F(\alpha;\xi)=\sum_{i<j}C_{ij}(\alpha)|\xi_i-\xi_j|^2,
\qquad C_{ij}(\alpha)\geq0.
\tag{3}
\]

For clarity, positivity in (3) does not require an unproved cancellation statement. The internal matrix has the form

\[
A=\begin{pmatrix}a&-t\\-t&b\end{pmatrix},
\qquad
A^{-1}=\frac1{ab-t^2}
\begin{pmatrix}b&t\\t&a\end{pmatrix},
\]

with \(a,b>t\geq0\). Its inverse has nonnegative entries. Eliminating the two internal variables from the weighted graph Laplacian therefore leaves an external Laplacian with nonpositive off-diagonal entries and zero row sums. Its quadratic form is a sum of squared external distances with nonnegative effective conductances. Multiplication by \(U=\det A\) gives (3).

Formula (2) follows by first writing each propagator as \(\int_0^\infty e^{-\alpha q}\,d\alpha\), integrating the two Gaussian variables, and then scaling all parameters by a common positive factor. Its scale integral is \(\Gamma(E-4)\). All manipulations are valid by Tonelli for nonnegative integrands, including as extended integrals before convergence is established.

Consequently, if external squared distances obey

\[
|\xi_i-\xi_j|^2\geq c|\xi_i'-\xi_j'|^2
\]

for all pairs, then

\[
T(\xi)\leq c^{-(E-4)}T(\xi').
\tag{4}
\]

Pairs whose reference distance is zero cause no difficulty.

## Anchored triangle bounds

Define

\[
K_{a,b,c}(x,y,z)=
g(x-a)g(y-b)g(z-c)g(x-y)g(y-z)g(z-x).
\]

Let

\[
P_\triangle=
\int g(u)g(v)g(\omega-u)g(\omega-v)g(u-v)
\,d\mu(u)d\mu(v)<\infty,
\qquad |\omega|=1.
\]

This is the finite tetrahedron period; its numerical value is not needed here. Scaling and rotation give

\[
\int g(u)g(v)g(X-u)g(X-v)g(u-v)
\,d\mu(u)d\mu(v)=\frac{P_\triangle}{|X|^2}.
\tag{5}
\]

### Bounded region with distinct anchors

If \(a,b,c\) are not all equal, relabel the three internal vertices so that \(a\ne b\). The path \(a-x-y-b\) gives

\[
|a-b|\leq|a-x|+|x-y|+|y-b|.
\]

At least one of its three propagator lengths is at least \(|a-b|/3\). Therefore \(K_{a,b,c}\) is bounded by \(9/|a-b|^2\) times the sum of the three five-edge kernels obtained by deleting one of those path edges.

Each resulting kernel is integrable on a bounded region. The elementary truncated bubble estimate is

\[
\int_{|u|\leq R}g(u-s)g(u-t)\,d^4u
\leq C_R\left(1+\log_+\frac{R'}{|s-t|}\right)
\tag{6}
\]

for bounded \(s,t\). Splitting into balls smaller than \(|s-t|/2\) around the two centers, followed by larger annuli, proves (6); the latter contribute \(\int dr/r\).

If the deleted edge is \(xy\), integrate \(x\) and \(y\) separately using (6). The remaining \(z\)-integral is bounded by

\[
C\int_{|z|\leq R}g(z-c)
\left(1+\log_+\frac{R'}{|z-a|}\right)
\left(1+\log_+\frac{R'}{|z-b|}\right)\,d^4z<\infty.
\]

This follows directly from Hölder with exponents \(3/2,6,6\): the propagator belongs to \(L^{3/2}\) locally and each logarithm belongs to every finite \(L^p\).

If the deleted edge is \(xa\), integrate the now unanchored variable \(x\) using (6). The remaining factor

\[
g(y-z)\left(1+\log_+\frac{R'}{|y-z|}\right)
\]

is bounded on the domain by \(C_R|y-z|^{-3}\). The full-space estimate

\[
\int_{\mathbb R^4}|y-b|^{-2}|y-z|^{-3}\,d^4y
\leq C|z-b|^{-1}
\tag{7}
\]

follows by translation, scaling, and splitting neighborhoods of its two singularities and infinity. The corresponding unit-scale integral is finite because the local powers are \(2,3<4\), while the total power at infinity is \(5>4\). The remaining integral of \(g(z-c)|z-b|^{-1}\) is finite by Hölder with exponents \(3/2,3\). Deleting \(yb\) is symmetric.

Thus every anchored triangle with anchors not all equal is integrable on every bounded region, including when two anchors coincide.

### Equal anchors away from their common point

For \(K_{0,0,0}\), on \(\delta\leq\rho\leq R\), at least one variable has norm between \(\delta\) and \(R\). Fix that variable and integrate the other two over all space. Equation (5) gives an upper bound by a finite constant times

\[
\int_{\delta\leq|X|\leq R}|X|^{-4}\,d^4X.
\]

This is finite for fixed \(\delta,R\). The only excluded logarithmic collision is the simultaneous origin cluster.

### Uniform shell bound at infinity

Fix bounded anchors \(a,b,c\) and take \(R\) larger than twice their norms. On the shell \(R\leq\rho\leq2R\), at least one variable, say \(x\), has \(R\leq|x|\leq2R\). The \(y,z\) integral has five propagators and external points \(x,b,c\). Its two nonzero reference distances after replacing \(b,c\) by \(0,0\) are \(|x|^2\). Since

\[
|x-b|^2,\ |x-c|^2\geq |x|^2/4,
\]

the \(E=5\) comparison (4) bounds this conditional integral by \(4P_\triangle/|x|^2\). Also \(g(x-a)\leq4g(x)\). Integrating \(x\) over the fixed-ratio shell and summing the three possible largest variables proves

\[
\int_{R\leq\rho\leq2R}K_{a,b,c}\,d\mu^3\leq C,
\tag{8}
\]

uniformly in large \(R\).

## The collapsed integral is finite off the origin cluster

Let \(F_0\) be obtained from \(F_\epsilon\) by replacing \(\epsilon e\) by \(0\). For fixed \(A\ne0\), the exact identity

\[
g(u)g(u-A)=
\frac{g(u)+g(u-A)}{|u|^2+|u-A|^2}
\]

and the inequalities

\[
|u|^2+|u-A|^2\geq|u|^2,\qquad
|u|^2+|u-A|^2\geq |A|^2/2
\]

give

\[
g(u)g(u-A)\leq
\frac{C_A}{1+|u|^2}\,[g(u)+g(u-A)].
\tag{9}
\]

Apply (9) to the pairs at \(x,y,z\), using \(A=B,B,D\), respectively. It bounds \(F_0\) by a constant times

\[
\prod_{u\in\{x,y,z\}}(1+|u|^2)^{-1}
\sum_{\substack{a\in\{0,B\}\\b\in\{0,B\}\\c\in\{0,D\}}}
K_{a,b,c}.
\tag{10}
\]

Because \(0,B,D\) are distinct, the only term with all anchors equal is \(K_{0,0,0}\). On any bounded domain with \(\rho\geq\delta\), the preceding bounded-region arguments prove integrability of every term of (10), including all collisions at \(B,D\).

On a large shell \(R\leq\rho\leq2R\), the product in (10) is at most \((1+R^2)^{-1}\). Equation (8) therefore bounds the shell integral by \(C/(1+R^2)\). Summing dyadic shells proves

\[
\int_{\rho\geq\delta}F_0\,d\mu^3<\infty.
\tag{11}
\]

This includes anisotropic infinity regions and collisions of internal vertices at a moving large center, since the conditional integrals used in (8) were over the entire remaining spaces.

## Uniformity in the moving anchor

Cover \(\{\rho\geq\delta\}\) by the three sectors \(|x|\geq\delta\), \(|y|\geq\delta\), and \(|z|\geq\delta\). Overlap is harmless because all integrands are nonnegative.

On \(|y|\geq\delta\), taking \(\epsilon<\delta/2\) gives \(g(y-\epsilon e)\leq4g(y)\), so the sector integral is bounded by four times (11).

On \(|x|\geq\delta\), keep \(x\) fixed and integrate \(y,z\) first. Apart from the fixed factor \(g(x)g(x-B)\), this is the seven-propagator two-vertex network with external points \(x,B,D,0,\epsilon e\). If

\[
\epsilon<\tfrac12\min(\delta,|B|,|D|),
\]

every squared external distance is at least one quarter of its value after replacing \(\epsilon e\) by \(0\); unchanged and zero reference distances satisfy the same inequality. The \(E=7\) comparison (4) therefore gives

\[
\int F_\epsilon(x,y,z)\,d\mu(y)d\mu(z)
\leq4^3\int F_0(x,y,z)\,d\mu(y)d\mu(z).
\]

Integrating over \(|x|\geq\delta\) is finite by (11). The \(|z|\geq\delta\) sector is handled identically, now integrating \(x,y\) first; its moving-anchor distances are again separated from the fixed largest variable and from \(B,D\).

Summing the three bounds proves (1). No coefficient of the logarithmic cluster asymptotic is used in this proof.
