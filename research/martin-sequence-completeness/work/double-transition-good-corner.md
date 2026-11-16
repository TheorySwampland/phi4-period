# Common good unit corners for all exceptional double cores

Research date: 2026-11-15. Every source-template, target-template, and relative parameter-frame case for the \(P_{8,31}/P_{8,35}\) double-transition cores has a full-rank common set of good unit corners. There are 4,032 successful cases and no failures. The same eight corners work uniformly, and they contain an explicit unimodular five-corner basis. This is endpoint feasibility geometry for the [corner-mixture Gamma rigidity theorem](corner-mixture-gamma-rigidity.md), not a proof that the two exceptional periods or sequences are equal.

## Unit corner convention

The parameters are

\[
a+b+c=d+e+f=r,\qquad x=(r,a,b,d,e).
\]

At \(r=1\), a unit corner chooses one of \(a,b,c\) and one of \(d,e,f\) to be one, with the other four parameters zero. Represent the corner by a cell in a \(3\times3\) grid with row labels \(a,b,c\) and column labels \(d,e,f\).

A corner graph has eight vertices and weighted degree four. It is called good when every completed edge cut has size at least four. Primitive connectivity is not required. This condition supplies a partition of every decompletion into two spanning trees, hence the positive unit-corner constant term needed for the Lucas argument. No corner period is asserted to converge.

The integer mask uses bit \(3i+j\) for row \(i\), column \(j\). The displayed row-major bit string starts with bit zero; thus mask 510 displays as \(011/111/111\), with only \((a,d)\) absent.

## Exact mask classification

The fourteen source independent-pair representatives are

\[
\{1,6\},\{1,8\},\{1,9\},\{1,10\},\{3,4\},\{3,5\},\{3,8\},
\{3,10\},\{4,5\},\{4,6\},\{5,9\},\{5,10\},\{6,7\},\{6,8\}.
\]

The four target representatives are

\[
\{1,6\},\{1,10\},\{2,4\},\{2,7\}.
\]

Their masks are:

| Endpoint template | Good mask | Good cells |
| --- | --- | --- |
| \(P_{8,31}\), every listed pair except \(\{3,4\}\) | 511 | all nine |
| \(P_{8,31}\), pair \(\{3,4\}\) | 510 | all except \((a,d)\) |
| \(P_{8,35}\), all four pairs | 511 | all nine |

Of the 162 unit corner graphs, 161 have minimum cut four. The only bad corner has minimum cut two. For source pair \(\{3,4\}\), setting \(a=d=1\) creates a triple edge \(12\): it consists of the old edge and the two selected matching edges. The cut around \(\{1,2\}\) therefore has size \(8-2\cdot3=2\). The record retains this exact cut witness.

Each target admits the 72 relative parameter maps obtained by independent permutations of its two triples and exchange of the triples. Its all-nine mask is unchanged by every such map. The complete case classification is therefore:

| Common mask | Cell graph | Cases | Parameter rank |
| --- | --- | --- | --- |
| 511 | \(K_{3,3}\) | 3,744 | 5 |
| 510 | \(K_{3,3}\) with one edge removed | 288 | 5 |
| Failure | none | 0 | — |

This covers \(14\cdot4\cdot72=4,032\) cases. The compressed result lists every case and an empty failure list, together with certificates for both observed masks and their canonical mask classes.

## Rank criterion and a universal basis

Map the five coordinates \(x\) to the six coordinates

\[
(a,b,r-a-b,d,e,r-d-e).
\]

This injects the parameter space into the hyperplane where the two triple sums agree. A corner becomes the unsigned incidence vector of its row-column edge. For a cell graph on all six row and column vertices, the incidence rank is \(6-c\), where \(c\) is the number of connected components, including isolated vertices. One sees this by changing the signs of the three column-vertex rows to obtain an oriented incidence matrix.

Thus the corner points span rank five precisely when the cell graph is connected. Both masks above satisfy this condition.

More strongly, the five common cells

\[
(a,e),\ (a,f),\ (b,d),\ (b,e),\ (c,d)
\]

work for every case. Their point matrix in \((r,a,b,d,e)\) is

\[
U=
\begin{pmatrix}
1&1&0&0&1\\
1&1&0&0&0\\
1&0&1&1&0\\
1&0&1&0&1\\
1&0&0&1&0
\end{pmatrix},
\qquad \det U=1.
\]

This is an integer lattice basis, not merely a rationally independent set. If a rational linear form takes integer values on these five points, its coefficients in the original five coordinates are integers.

The full-nine mask also has the elementary basis

\[
(a,d),\ (a,e),\ (a,f),\ (b,d),\ (c,d),
\]

whose point determinant is one. The universal basis \(U\) is the one that avoids the exceptional bad corner.

## Strict common mixture domain

For a fixed nontrivial cut, meaning that both sides contain at least two vertices, its excess above \(4r\) is a homogeneous linear form \(L(x)\). At every common good corner, \(L\geq0\).

The [two-transition reconstruction](two-transition-reconstruction.md) proves a strict central margin for every independent pair: assigning each removed vertex to a majority side of its four neighbors shows that a central double transition loses at most \(4r/3\) from a nontrivial original cut of at least \(6r\). Thus the central cut is at least \(14r/3>4r\).

If a cut margin vanished at all five basis points, it would vanish identically, contrary to this central strictness. Consequently a positive mixture

\[
x=\sum_{i=1}^5t_iU_i,\qquad t_i>0,
\]

has strictly positive nontrivial cut margin on both endpoints. In fact each corner cut excess is a nonnegative even integer, and at least one is nonzero, so

\[
L(x)\geq2\min_i t_i>0.
\]

Every nonzero supported edge form is likewise positive on this cone: its nonnegative integer values at the five basis points cannot all vanish. The resulting ordinary convergence domain is open in the five-dimensional homogeneous parameter space; its \(r=1\) section is open in the four-dimensional physical parameter slice.

For an application that should contain the central point in its positive image, use all eight universal corners rather than only five. At \(r=1\), the central point is the strictly positive mixture with weights

\[
\begin{array}{c|ccc}
 &d&e&f\\
\hline
a&0&1/6&1/6\\
b&1/6&1/12&1/12\\
c&1/6&1/12&1/12
\end{array}.
\]

Each row and column sums to \(1/3\). Every positive mixture of these eight corners is strictly cut-convergent by the same argument, and their rank-five image contains an open neighborhood of the central point. This supplies a common colored cone for every one of the 4,032 endpoint/frame cases.

The rank-five criterion proposed for the task therefore requires no amendment. The unit-corner connectivity, full-rank image, and strict positive-mixture domain all hold here.

## Exact positive endpoint domain

The same masks determine the positive-parameter convergence domains of these templates.

For every mask-511 template, any positive pair of triples is a strictly positive mixture of all nine corners: use cell weights

\[
t_{ij}=\frac{\alpha_i\delta_j}{r},
\qquad \alpha=(a,b,c),\quad\delta=(d,e,f).
\]

The preceding cut argument makes every nontrivial cut strict. Thus all thirteen mask-511 source templates and all four target templates converge throughout the positive product cone.

For the exceptional source pair \(\{3,4\}\), the edge \(12\) has weight \(r+a+d\). Its two-vertex cut is

\[
6r-2(a+d),
\]

so strict convergence requires \(a+d<r\). This is also sufficient. Given positive triples with \(a+d<r\), choose

\[
\max(0,a-f)<\xi<\min(a,e).
\]

The interval is nonempty because \(a<e+f\). Set \(t_{ae}=\xi\), \(t_{af}=a-\xi\). The remaining three column sums are \(d,e-\xi,f-a+\xi\), all positive, with total \(b+c\). Split each column between rows \(b,c\) in proportions \(b/(b+c)\) and \(c/(b+c)\). This gives strictly positive weights on all eight permitted cells. Their mixture has the desired parameters and strictly positive nontrivial cut margins.

Therefore the exceptional template's exact domain within the positive product cone is

\[
\boxed{a+d<r.}
\]

This domain deduction uses the already computed masks and the displayed cut witness; it requires no further graph-cut enumeration. In particular every target frame remains convergent on this common eight-corner cone.

## Artifact and scope

The [script](double_transition_good_corner.py) enumerates only the new unit-corner graphs and their cuts. It does not evaluate a Martin-sequence prefix or resume any weighted-graph orbit. It first computes 18 template masks, then applies the 72 exact corner permutations algebraically.

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_good_corner.py

The [compressed record](double-transition-good-corner.json.gz) includes every corner's minimum-cut witness, all 4,032 cases, the frame maps, the distinct masks, and the five-point certificates. The [summary](double-transition-good-corner-summary.json) includes every template mask and the universal basis and positive central mixture. The scan took about 0.05 seconds.

These results verify the corner-positivity and domain geometry premises of the any-color Gamma argument. Genuine pointwise transfer, the prescribed Gamma structure and bounds, and the saddle/interpolation premises remain those of that theorem. A numerical period equality alone is not promoted to such an identity.
