# Scalar Gamma move lattice

Research date: 2026-11-15. This is an exact algebraic exploration of which Gamma counters the signed star and reflection moves can generate. The local integral formulas are those in [the signed move note](signed-period-move.md) and [the safe reflection note](signed-reflection-closure.md). An integer linear combination of local counters is not an executable path on one graph.

**Subsequent endpoint restriction:** the [Gamma saddle obstruction](gamma-asymptotic-obstruction.md) excludes the denominator-sixteen counter below from primitive uniform graph endpoints at every size because its zero-limit is not one. The denominator-ten charge-zero family is excluded by the separate rationality argument recorded below. These exclusions use the proposed transfer theorem; they do not invalidate any formal local-move decomposition in this note. The [stratum filter](scalar-periodic-filter.md) records both the finite exclusion through denominator eighty in the stated Gauss relation module and the remaining larger-denominator formal possibility.

The later [scalar Gamma rigidity theorem](scalar-gamma-rigidity.md) strengthens this to every nonzero complementary rational scalar counter in a direct homogeneous certificate between primitive uniform endpoints. The formal move lattice is therefore strictly larger than the counter set realizable between those endpoints, conditional on the transfer and saddle premises.

## Charge convention

Put \(D=4qt\), \(h=2qt\), and write

\[
F(t)=\prod_{j=1}^{2q-1}\Gamma(jt)^{e_j}.
\]

All the local counters satisfy \(e_{2q-j}=-e_j\), with \(e_q=0\). Let \(b_j=E_j-E_{2q-j}\) for \(1\leq j<q\), with the conventions \(b_q=0\) and \(b_{2q-j}=-b_j\). The lower counter coordinates determine the full counter. Define

\[
C(e)=\sum_{j=1}^{q-1}(q-j)e_j,
\qquad
\sum_{j=1}^{2q-1}j e_j=-2C(e).
\]

A star insertion with positive selected triangle arguments \(a,b,c\), where \(a+b+c=2q\), contributes \(S(a,b,c)=b_a+b_b+b_c\). Its charge is \(q\), and it increases the vertex count by one. Contraction reverses both effects. A four-star reflection with \(\sum_i w_i=4q\) contributes \(R(w)=\sum_i b_{w_i}\), which has charge zero. Twists contribute zero. Consequently \(C(e)=q\Delta n\) for any path, and same-size endpoints require \(C(e)=0\).

## Integral basis

For \(1\leq j\leq q-2\), consider the valid star triples

\[
S_j=S(1,j,2q-1-j)=b_1+b_j-b_{j+1},
\qquad
S_*=S(1,q-1,q)=b_1+b_{q-1}.
\]

Their differences are

\[
d_j=S_j-S_*=b_j-b_{j+1}-b_{q-1}.
\tag{1}
\]

These form an integral basis of \(\ker C\). In the quotient by their span, equation (1) gives \(b_j=(q-j)b_{q-1}\). The quotient is therefore infinite cyclic, and its coordinate is exactly \(C\). There is no torsion or additional congruence condition. Explicitly, a zero-charge counter has the unique decomposition

\[
e=\sum_{j=1}^{q-2}c_jd_j,
\qquad
c_j=\sum_{i=1}^{j}e_i.
\tag{2}
\]

Each basis vector is also a single admissible local reflection counter:

\[
d_j=R(j,\ 2q-j-1,\ q+1,\ q).
\tag{3}
\]

All four arguments in (3) are positive and below \(2q\), and their sum is \(4q\). Thus complement antisymmetry and zero charge are the only additive integer constraints on the abstract same-size move-counter lattice. A further obstruction to a uniform-endpoint certificate must involve graph incidence, the ability to arrange a sequence of moves, or another nonadditive condition.

## Denominator sixteen candidate

The proposed counter at \(q=16\) has lower coordinates

\[
e=(-1,1,0,2,0,1,-1,-4,-1,1,0,2,0,1,-1).
\]

Its basis coefficients (2) are

\[
(-1,0,0,2,2,3,2,-2,-3,-2,-2,0,0,1).
\]

There is a much shorter reflection decomposition:

\[
e=R(2,6,25,31)+2R(4,12,24,24)+R(10,14,17,23).
\tag{4}
\]

Every quadruple has sum \(64\) and arguments strictly between \(0\) and \(32\). Four is the minimum number of abstract reflections: the full counter has \(\ell^1\)-norm \(32\), while one reflection contributes at most \(8\). This count allows any sign of a reflection, since reversing a reflection is represented by complementing its arguments.

The same counter is the sum of the star counters with selected triangles

\[
(2,14,16),\quad(4,4,24),\quad(6,12,14),\quad(10,10,12),
\]

minus those with selected triangles

\[
(1,10,21),\quad(7,11,14),\quad(8,8,16),\quad(8,9,15).
\tag{5}
\]

The negative terms in (5) mean contractions of the corresponding complementary stars; they are not instructions to subtract a triangle from an arbitrary graph. All triples are positive and sum to \(32\).

Eight is the minimum number of abstract star operations. Equal vertex count forces equally many insertions and contractions. Exact enumeration of all \(85\) distinct star counters finds no expression using one, two, or three of each. The respective sets of positive sums have \(85\), \(3,280\), and \(75,311\) elements. Formula (5) realizes four of each. These exact calculations are in [the script](move_lattice.py) and [its result](move-lattice.json):

    uv run python research/martin-sequence-completeness/work/move_lattice.py

## Local graph realization and endpoint obstacle

There is no obstruction to placing any one positive reflection quadruple into a convergent weighted graph. Given \(0<w_i<2q\) with \(\sum_iw_i=4q\), use a five-vertex complete graph with center-to-leaf weights \(w_i\) and leaf-to-leaf weights

\[
x_{ij}=\frac{4q-w_i-w_j}{2}.
\]

Every vertex has degree \(4q\), and every edge lies strictly between zero and \(2q\). Every nontrivial cut in a five-vertex graph isolates a pair on one side, so its weight is \(8q-2x>4q\). This proves strict convergence. Scaling all weights by \(t\) gives the required homogeneous family, and the signed reflection theorem applies. The leaf weights may require a finer rational lattice. This construction supplies one local site; it does not place the four sites from (4) along a common path between unweighted four-regular graphs.

A useful arithmetic restriction applies to attempts starting from uniform endpoints. Suppose all edge coefficients lie in \(g\mathbb Z\) and \(4q\in2g\mathbb Z\). A compensated twist preserves that lattice even though its formula contains a factor \(1/2\). If \(A\) is its interior side and \(d_i\) are its boundary degrees, then

\[
\sum_i d_i=4q|A|-2w(E(A))\in2g\mathbb Z.
\]

Hence \((d_1-d_2+d_3-d_4)/2\) and the other compensation are in \(g\mathbb Z\). Reflection also preserves the lattice, provided its half-degree \(2q\) is in it. A contraction preserves it as well. Beginning with all original edge coefficients equal to \(q\), these operations alone cannot create the nonmultiples of \(q\) required by (4). A star insertion with a finer split is necessary. In particular the \(q=16\) candidate contains the \(\Gamma(31t)\) term and requires some intermediate local argument with odd integer coefficient.

This is a restriction on how a certificate could start, not a prohibition: the authorized signed insertion class permits arbitrary positive selected triangle splits. No uniform-endpoint graph certificate, period counterexample, or distinct Martin term is established here.

## Shorter denominator-ten mechanism

A subsequent scalar calculation supplied two charge-zero physical-unit counters at \(q=10\):

\[
A=(2,-3,0,-4,0,6,0,7,-8),\qquad
B=(1,-4,0,8,0,-2,-10,6,1).
\]

Their integer span has index five in its saturation. The shorter saturated basis is

\[
C=(2A+B)/5=(1,-2,0,0,0,2,-2,4,-3),
\]
\[
E=(A-2B)/5=(0,1,0,-4,0,2,4,-1,-2).
\tag{6}
\]

Here the letter \(E\) avoids confusion with the dimension \(D\); the machine-readable calculation calls this second vector `D`. The first two coordinates of \(aC+bE\) are \((a,-2a+b)\), so integrality forces \(a,b\) to be integers. Thus \(C,E\) form the saturated basis. Both have lower \(\ell^1\)-norm \(14\), and these are the shortest nonzero vectors in this two-dimensional integer span. An exact finite check suffices: a putative norm below \(14\) must have \(|a|<14\) from its first coordinate and \(4|b|<14\) from its fourth coordinate.

Their physical multiplier can be checked directly without extracting fifth roots. Set

\[
G_j=\frac{\Gamma(j/10)}{\Gamma(1-j/10)}.
\]

Gamma duplication gives

\[
L_1:=\frac{G_1}{G_2G_4}=2^{3/5},
\qquad
L_2:=\frac{G_2}{G_3G_4}=2^{1/5}.
\]

Using \(\Gamma(2-j/10)=(1-j/10)\Gamma(1-j/10)\), the physical Gamma products for (6) reduce respectively to

\[
F_C(1/10)=\frac14 L_1^4L_2^{-2}=1,
\qquad
F_E(1/10)=\frac14 L_1^2L_2^4=1.
\tag{7}
\]

The factors \(1/4\) are exact rational recurrence products \(\prod_{j=1}^{9}(1-j/10)^{-e_j}\). These cancellations use duplication as well as integer recurrence, unlike the restricted rational-pair mechanism at denominator sixteen.

The minimal reflection decompositions are

\[
C=R(1,10,11,18)+R(6,6,10,18)+2R(8,8,11,13),
\]
\[
E=R(2,11,11,16)+R(6,6,12,16)+2R(7,7,10,16).
\tag{8}
\]

All reflection quadruples sum to \(40\), with every argument strictly between \(0\) and \(20\). Each full counter has \(\ell^1\)-norm \(28\), which requires at least four reflections. Thus (8) is optimal in the formal reflection lattice.

The minimal star decompositions use three insertions and three contractions. For \(C\), their selected triangle triples are respectively

\[
(1,1,18),(1,8,11),(6,6,8)
\quad\text{and}\quad
(1,7,12),(1,7,12),(2,9,9).
\]

For \(E\), they are

\[
(2,2,16),(6,7,7),(6,7,7)
\quad\text{and}\quad
(2,9,9),(4,4,12),(4,8,8).
\]

The full \(\ell^1\)-norm bound requires at least five stars, and zero charge forces an even number, proving that six is minimal. These statements concern local counters only. The finer-insertion requirement and the missing uniform-endpoint graph path remain as above.

The [denominator-ten script](move_lattice_q10.py) records the exact recurrence products, decompositions, and bounded shortest-vector calculation in [its result](move-lattice-q10.json):

    uv run python research/martin-sequence-completeness/work/move_lattice_q10.py

### Uniform endpoint exclusion

The subsequent arithmetic obstruction in [the scalar Gamma note](scalar-gamma-charge.md) excludes every nonzero counter in the \(C,E\) span from a chain between primitive uniformly weighted graph endpoints, conditional on the proposed Gamma-period transfer and Mellin-pole theorem. This supersedes the earlier description of these two denominator-ten counters as viable uniform-endpoint candidates; the formal identities and minimal local-counter decompositions above remain valid.

Briefly, put \(U=\Gamma(1/5)/\Gamma(4/5)\) and \(V=\Gamma(2/5)/\Gamma(3/5)\). For the counter \(aC+bE\), rationality of the Martin ratios at indices two and four would force both \(U^xV^y\) and \(U^{-y}V^x\) to be rational, where

\[
x=-6a-8b,\qquad y=8a-6b,\qquad x^2+y^2=100(a^2+b^2).
\]

For \((a,b)\ne(0,0)\), this forces \(U,V\) to be algebraic. Gamma reflection would then make both \(\Gamma(1/5)\) and \(\Gamma(2/5)\) algebraic over \(\overline{\mathbb Q}(\pi)\), contradicting the Grinspan–Vasilev algebraic-independence theorem cited in the scalar note. The obstruction concerns the entire common uniform-endpoint certificate; it does not invalidate any individual weighted reflection or its local Gamma factor.
