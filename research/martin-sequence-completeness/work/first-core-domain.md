# Maximal signed domain of the remaining first cores

Research date: 2026-11-15. The particular \(K_{31,3}\) and \(K_{35,1}\) cores have a larger common ordinary convergence cone than the universal first-core pair-sum cone. Its exact description is

\[
\boxed{\quad r-a>0,\qquad 2r-b>0,\qquad 2r-c>0,
\qquad r=a+b+c.\quad}
\tag{1}
\]

The sum of the three displayed forms is \(4r\), so (1) already implies \(r>0\). At fixed \(r=1\), its closure is the triangle with vertices

\[
(-3,2,2),\qquad(1,-2,2),\qquad(1,2,-2).
\tag{2}
\]

This result concerns ordinary signed position-space integrals in fixed integer dimension \(D=4r\). It does not assign combinatorial Martin invariants to negative multiplicities.

## Exact cut proof

Every vertex of either core has weighted degree \(4r\). By the strict completed-cut criterion in [signed period moves](signed-period-move.md), convergence is equivalent to

\[
w(\partial S)-4r>0
\]

for every shore with \(2\leq|S|\leq7\). Singleton cuts are fixed by regularity. The [script](first_core_domain.py) computes these linear forms directly from the version-locked original edge lists, taking one representative of each complementary pair of cuts.

Each graph has 246 such cuts and twelve distinct primitive linear forms. The [exact record](first-core-domain.json) retains every cut, its positive normalization factor, and the nonnegative rational decomposition of its primitive form into

\[
f_1=b+c=r-a,\quad f_2=2a+b+2c=2r-b,
\quad f_3=2a+2b+c=2r-c.
\tag{3}
\]

No decomposition is identically zero. Hence positivity of (3) implies every required strict cut inequality. Conversely, all three forms actually occur as cut forms in each graph, so no one of them can be discarded. This proves both sufficiency and necessity of (1), without a numerical linear program or a sample of exponent values.

For example, the following source shores witness the three facets in order:

\[
\{5,6,7,8,9,10\},\qquad
\{1,4,5,6,8,10\},\qquad
\{1,4,5,7,8,10\}.
\]

The target record supplies corresponding explicit shores. Their positive scale factors are retained, so these are certificates of the original cut inequalities, not only their projective normals.

## Analytic implication

The older universal domain required \(a,b,c<r\), equivalently the three pair sums positive. It is a strict subset of (1). For example,

\[
(a,b,c)=(-2,3/2,3/2),\qquad r=1,
\]

belongs to the new domain but violates two of the old pair-sum inequalities. Its signed integral nevertheless converges by the complete cut certificate.

At fixed \(r\), the complex tube with

\[
\Re(r-a)>0,\qquad\Re(2r-b)>0,\qquad\Re(2r-c)>0
\]

is connected and gives locally uniform absolute convergence. Thus a genuine first-core identity established on any open real portion of this larger domain extends throughout it by holomorphy. It can then be used on the positive parameter region required by the existing reconstruction. This adds admissible search chambers; it does not prove the identity on one of them.

The thresholds \(b,c<2r\) are consistent with the [logarithmic exterior collision](first-core-collision.md): a \(\log^3|z|\) singularity is locally integrable against \(|z|^{-2b}d^{4r}z\) exactly below \(b=2r\). The facet \(a<r\) is the remaining infinity or paired-boundary constraint. This comparison motivated the exact facet calculation; no collision coefficient was assumed in its proof.

An interior locus such as \(a=-r\), \(b+c=2r\), has vanishing original-plus-matching edge weights and can simplify support while preserving convergence. It is only codimension one, so an identity on that locus alone would not imply the full two-parameter identity. A useful certificate needs an open chamber or a separate justified continuation mechanism away from the locus.

The two cones coincide exactly, so this necessary-domain test gives no counterexample to the surviving pointwise candidate. Its positive contribution is the explicit enlarged region available for a future signed certificate or analytic recoupling. No orbit expansion or Martin coefficient was computed.

Reproduction command:

    uv run --with networkx research/martin-sequence-completeness/work/first_core_domain.py
