# A bounded exact test of determinantal periods

Research date: 2026-11-15. The weighted countermodel does not satisfy the real rank-two Gram-determinant condition. This note tests that stronger condition using integer columns and an exact logarithmic period formula. One bounded scan of \(1\leq u\leq v\leq1000\), \(\gcd(u,v)=1\), finds no rationally proportional periods at distinct reduced ratios. This is a finite exclusion, not a general injectivity theorem for determinantal or graphic polynomials.

## Determinantal family

Take the integer columns

\[
v_1=(1,0),\quad v_2=(0,1),\quad
v_3=(1,1),\quad v_4=(-u,v),\qquad u,v>0.
\]

The polynomial

\[
\Psi_{u,v}(x)=\det\left(\sum_{i=1}^4x_i v_i v_i^{\mathsf T}\right)
\]

is the determinant of

\[
\begin{pmatrix}
x_1+x_3+u^2x_4&x_3-uvx_4\\
x_3-uvx_4&x_2+x_3+v^2x_4
\end{pmatrix}.
\]

Its squared-minor expansion is

\[
\Psi_{u,v}=x_{12}+x_{13}+v^2x_{14}
+x_{23}+u^2x_{24}+(u+v)^2x_{34}.
\tag{1}
\]

The opposite-pair products are \((u+v)^2,u^2,v^2\). They satisfy the degenerate triangle relation, equivalently the real Dodgson-square condition \(\Delta=0\), discussed in [the countermodel limitation](weighted-basis-countermodel.md).

All six coefficients are positive integers for integer \(u,v\), the support is \(U_{2,4}\), and the period is ordinarily convergent. The normalized Martin-type sequence is integral at every index by the uniform-squarefree argument in the same note.

## Entropy formula

Set \(x_4=1\), and integrate first \(x_1\), then \(x_2\). The resulting one-dimensional integral is

\[
P(u,v)=\int_0^\infty
\frac{\log\!\left(
\frac{(z+u^2)(z+v^2)}{(u+v)^2z}
\right)}{(z-uv)^2}\,dz.
\tag{2}
\]

The apparent singularity at \(z=uv\) is removable: the logarithm is

\[
\log\!\left(1+\frac{(z-uv)^2}{(u+v)^2z}\right),
\]

so the integrand tends to \(1/[uv(u+v)^2]\). At zero and infinity it is respectively \(O(|\log z|)\) and \(O(\log z/z^2)\). No regulator or finite-part prescription is used.

Put \(a=u/v\), \(z=uvt\), and \(c=a/(1+a)^2\). Then

\[
P(u,v)=\frac{K(a)}{uv},\qquad
K(a)=\int_0^\infty
\frac{\log(1+c(t-1)^2/t)}{(t-1)^2}\,dt.
\]

Differentiation under the integral, first on compact subintervals of \(a>0\), gives

\[
K'(a)=c'(a)\int_0^\infty\frac{dt}{t+c(t-1)^2}
=-\frac{2\log a}{(1+a)^2}.
\]

The factorization \(t+c(t-1)^2=c(t+a)(t+1/a)\) evaluates the rational integral. Since \(0<c\leq1/4\), the integrand is bounded by the integrable case \(c=1/4\). Dominated convergence yields \(K(a)\to0\) as \(a\downarrow0\). Therefore

\[
K(a)=2\log(1+a)-\frac{2a}{1+a}\log a,
\]

and

\[
\boxed{
P(u,v)=\frac{2[(u+v)\log(u+v)-u\log u-v\log v]}
{uv(u+v)}.
}
\tag{3}
\]

For example, \(P(1,1)=2\log2\). Swapping \(u,v\) changes nothing, and scaling both by \(k\) multiplies the period by \(k^{-2}\). The scan removes these trivial equivalences by requiring \(u\leq v\) and \(\gcd(u,v)=1\).

## Exact arithmetic reduction

For every prime \(p\), define

\[
E_p(u,v)=(u+v)v_p(u+v)-u v_p(u)-v v_p(v).
\tag{4}
\]

The numerator of (3), apart from its factor two, is \(\sum_p E_p\log p\). Logarithms of distinct primes are linearly independent over \(\mathbb Q\): clearing denominators and exponentiating reduces this to unique factorization.

Consequently, two periods in (3) are rationally proportional if and only if their finite integer vectors \(E_p\) are rationally proportional. Their entropy expressions are positive, so only a positive proportionality factor is relevant. Divide each vector by the positive gcd of its nonzero entries, retaining all signs. Equality of these normalized integer vectors is an exact collision criterion.

## Bounded result

The [script](determinantal_period_scan.py) performs one exhaustive scan of

\[
1\leq u\leq v\leq1000,\qquad\gcd(u,v)=1.
\]

It factors integers only up to 2000 and uses no numerical logarithms or period evaluations. The [exact record](determinantal-period-scan.json) reports:

| Quantity | Result |
| --- | ---: |
| Reduced ratios examined | 304,192 |
| Distinct normalized prime vectors | 304,192 |
| Collisions | 0 |
| Numerical logarithm evaluations | 0 |

The record includes sample vectors and a digest of the ordered inputs and normalized vectors. No larger scan was run.

Thus this mechanism does not produce a determinantal strengthening of the weighted countermodel within the specified bound. No conclusion is drawn for larger ratios or other determinantal families.

## Scaling and a hypothetical collision

Scaling one variable by an integer \(k>0\) changes

\[
P\longmapsto P/k,\qquad M_r\longmapsto k^rM_r.
\]

It preserves integer polynomial coefficients and a determinant representation by an integer linear pencil of rank-one positive semidefinite matrices. In column language the scaled column is \(\sqrt{k}\,v_i\); preserving this particular **integer-column** representation requires square \(k\). Thus an arbitrary positive rational period ratio can be equalized in the integer-PSD-pencil form, but integer columns require the corresponding square-scaling qualification. For example, if \(P_1/P_2=a/b\), scaling a variable in the first polynomial by \(a\) and in the second by \(b\) equalizes their periods.

A collision at distinct reduced ratios would give different full normalized sequences after any such equalizing positive rescalings. For an opposite-product triple \((A,B,C)\), its first three terms recover the elementary symmetric functions:

\[
M_1=s_1,\qquad
M_2=4s_1^2+8s_2,\qquad
M_3=36s_1^3+216s_1s_2+432s_3.
\]

Proportional unordered triples \(\{u^2,v^2,(u+v)^2\}\) determine the ratio \(u:v\) up to interchange, since \(u+v\) is the unique largest positive square root. Hence distinct coprime ratios cannot acquire identical full sequences merely by diagonal element rescaling. This explains why the exact proportionality search is a meaningful test, despite its negative bounded outcome.

Reproduce the bounded scan with:

    uv run research/martin-sequence-completeness/work/determinantal_period_scan.py
