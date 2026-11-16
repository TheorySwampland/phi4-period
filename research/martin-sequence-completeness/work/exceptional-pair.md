# Exceptional eight-loop pair reduction

Research date: 2026-11-15. This note records the original reduction of the two exceptional pairs. The all-index identity for \(P_{8,30},P_{8,36}\) was subsequently proved by the [star–triangle certificate](star-triangle-certificate.md); \(P_{8,31},P_{8,35}\) remains unresolved. The local replacements, parameter-dependent Martin sum, and restricted obstructions below remain valid. None of these calculations is an additional check of a finite Martin-sequence prefix.

## Source

The version-locked edge lists are in [the Panzer–Schnetz ancillary file](source/periods-1603.04289v2.txt), at the four corresponding Period records. The supplied [Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex), lines 2494–2507, explicitly treats equality of the full sequences as conjectural. Its finite evidence extends through \(r=8\), with further modular evidence described there. The five-twist paper does not resolve these pairs.

## Exact first transition formula

Let \(G\) be a simple four-regular graph, let \(u\) have ordered neighbors \(1,2,3,4\), and let \(r=a+b+c\). Define \(K_{G,u}(a,b,c)\) by deleting \(u\), giving each surviving old edge multiplicity \(r\), and adding the following edge multiplicities:

\[
\begin{array}{c|c}
\text{edge pair}&\text{added multiplicity}\\
\hline
12,\ 34&a\\
13,\ 24&b\\
14,\ 23&c
\end{array}
\]

The resulting graph is \(4r\)-regular. The exact source transition-matrix formula, equation with source label eq:Martin-multi-expansion, specializes to

\[
M(G^{[r]})
=(r!)^4
\sum_{\substack{a,b,c\geq0\\a+b+c=r}}
\frac{M(K_{G,u}(a,b,c))}{(a!b!c!)^2}.
\tag{1}
\]

To see why these are all summands, a loopless transition at \(u\) is a symmetric \(4\times4\) matrix with zero diagonal and every row sum \(r\). The equations force opposite entries to agree, giving exactly the three displayed parameters. The transition multiplicity is the product of the four row factorials divided by the factorial of each of the six off-diagonal edge multiplicities, namely \((r!)^4/(a!b!c!)^2\).

This reduces either exceptional all-index identity to equality of two explicit triangular factorial sums of weighted nine-vertex Martin invariants. The choice of \(u\) is free on either side.

Because the kernel in (1) is symmetric in \(a,b,c\), a stronger sufficient identity would be equality of the symmetrized weighted cores

\[
\sum_{\sigma\in S_3}
M(K_{G_1,u_1}(a_{\sigma(1)},a_{\sigma(2)},a_{\sigma(3)}))
=
\sum_{\sigma\in S_3}
M(K_{G_2,u_2}(a_{\sigma(1)},a_{\sigma(2)},a_{\sigma(3)}))
\tag{2}
\]

for every nonnegative integer triple, with \((a_1,a_2,a_3)=(a,b,c)\). Formula (2) is a concrete possible target, not an established identity. Formula (1) alone does not imply (2).

## Summand isomorphism obstruction

The [script](exceptional_pair.py) constructs the weighted core with every edge multiplicity represented as a linear form in \(a,b,c\); an old edge contributes the vector \((1,1,1)\). For each exceptional pair it examines all \(10\times10\) choices of removed vertices and all six relative parameter permutations, using exact colored-edge graph isomorphism.

There is no isomorphism between the two weighted cores in either pair. Thus a single-vertex expansion cannot prove either exceptional identity merely by relabeling each summand and permuting its three transition parameters. This does not exclude a weighted twist, a nontrivial summation transformation, or cancellation between different summands.

## Independent simultaneous transition

For an independent vertex set \(U\), all transitions at vertices of \(U\) can be performed simultaneously. Every removed vertex has its own triple \((a_u,b_u,c_u)\), with \(a_u+b_u+c_u=r\), and the exact formula is

\[
M(G^{[r]})
=(r!)^{4|U|}
\sum_{\substack{a_u+b_u+c_u=r\\u\in U}}
\frac{M(K_{G,U}((a_u,b_u,c_u)_{u\in U}))}
{\prod_{u\in U}(a_u!b_u!c_u!)^2}.
\tag{3}
\]

Independence ensures that removing one vertex does not change the incident half-edges at another removed vertex. Hence the factors and transitions commute without an additional condition.

The script examines all independent sets of sizes two and three on each side. To exclude termwise isomorphism under permutations of removed vertices and independent permutations within their triples, it uses the exact integer specialization

\[
r=101,\qquad
(5,13,83),\quad(17,29,55),\quad(7,31,63).
\]

Any identity of the parameter graphs under such a relabeling would survive this specialization. The integer multiset of edge multiplicities already distinguishes every candidate, so no graph-isomorphism check survives this filter. This is a symbolic-identity obstruction obtained from exact integers, not numerical evidence about period values.

| Pair | Number of removed vertices | Independent-set counts on the two sides | Matching edge-multiplicity multisets |
| --- | --- | --- | --- |
| \(30,36\) | 2 | \(25,25\) | 0 |
| \(31,35\) | 2 | \(25,25\) | 0 |
| \(30,36\) | 3 | \(16,15\) | 0 |
| \(31,35\) | 3 | \(17,16\) | 0 |

The graphs \(P_{8,35}\) and \(P_{8,36}\) have no independent set of size four, whereas \(P_{8,30}\) has one and \(P_{8,31}\) has four. Consequently simultaneous independent-vertex removal cannot be paired on both sides beyond size three. These obstructions apply only to the indicated permutation-based identification of summands. General changes of summation variables remain possible.

The complete results are in [exceptional-pair.json](exceptional-pair.json), reproducible with

    uv run --with networkx research/martin-sequence-completeness/work/exceptional_pair.py

## Local graph replacement

The [geometry exploration](exceptional-geometry.md) gives explicit three-edge replacements and vertex maps between each pair. Both pairs have a common seventeen-edge core after relabeling, but no two-edge replacement suffices.

For \(P_{8,30}\), one particularly small replacement is

\[
\{13,38,9\,10\}\longmapsto\{18,39,3\,10\}.
\]

It moves the two incident edges of vertex \(3\) from the pair \(1,8\) to the pair \(9,10\), while exchanging the direct edge between those pairs. Its other neighbors \(2,6\) remain fixed. This five-vertex replacement is not a universal Martin identity: the geometry note gives two admissible completed graphs related by exactly this pattern with Martin invariants \(78\) and \(86\). Any successful proof for the exceptional pair must use its particular common core.

The matching-replacement descriptions instead expose six boundary terminals. The common core is nonplanar, and deleting one interior vertex never makes all six terminals cofacial. Thus ordinary planar six-terminal grove duality is not directly available on this template.

## Remaining target

For the still-open \(31/35\) pair, a useful target is a nontrivial identity between the weighted-core invariants in (2), or a transformation of the factorial sums in (1) or (3). A proof cannot rely only on graph relabeling of these cores, on a universal five-vertex edge slide, or on direct cofacial planar duality of the common six-terminal core: each of those restricted routes has the explicit obstruction above. The later \(30/36\) certificate uses additional weighted graph moves and does not contradict these obstructions.
