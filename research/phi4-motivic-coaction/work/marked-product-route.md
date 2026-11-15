# Enlarging the canonical marked product family

Status: new canonical product inclusions using [the proved two-sum lemma](product-route.md), plus a correction to the graph identification in the preceding batch. The general coaction conjecture remains unresolved. The new deductions await independent review.

Prepared 2026-11-15 after rereading `ENTRY.md` in full.

The later [completed triangle product](triangle-product-route.md) removes this note's fixed-decompletion two-copy restriction and proves \(\mathcal A_Z[J]\subseteq V\) with arbitrary powers. The matching obstruction below remains a limitation of the earlier construction, not of the expanded family.

## Result

Let $Z_n=C_{n+2}^{1,2}\setminus\{0\}$ be the standard $n$-loop zigzag decompletion, for $n\geq3$, and let

$$
\mathcal A_Z=\mathbb Q[I_{Z_n}^{\mathfrak m}:n\geq3].
$$

Every monomial in these canonical amplitudes is itself a canonical primitive $\phi^4$ amplitude, including the unit supplied by the double-edge graph. Hence

$$
\mathcal A_Z\subseteq V.
\tag{1}
$$

Let $C_{6,3}$ denote the completed graph in the version-locked Panzer–Schnetz ancillary data, and fix

$$
H=C_{6,3}\setminus\{1\},\qquad J=I_H^{\mathfrak m}.
$$

This graph has an eligible trivalent–trivalent edge, even though it has no pair of vertex-disjoint eligible edges. A further consequence is

$$
\mathcal A_Z\cdot\operatorname{span}_{\mathbb Q}\{1,J,J^2\}\subseteq V.
\tag{2}
$$

In particular, the product corresponding to $P_3P_{6,3}$ in the finite MZV certificate is directly represented by an eight-loop canonical primitive amplitude. It does not require a signed linear relation, completion invariance, or a canonical evaluation in MZVs.

The source correction is essential: the triangle-free completed graph $K_{4,4}$ is $P_{6,4}$, not $P_{6,3}$. Its decompletion is $K_{3,4}$. The previous product note's statement tying $K_{3,4}$ to the $P_3P_{6,3}$ obstruction has been corrected.

## Version-locked graph evidence

The [arXiv source archive for 1603.04289v2](https://arxiv.org/src/1603.04289v2) contains the ancillary member `anc/Periods`, omitted from the initial source-only input collection. Its completed edge lists for $P_{3,1},P_{4,1},P_{5,1},P_{6,3},P_{6,4}$ have been extracted into [marked-product-source.json](marked-product-source.json), with source and SHA-256 provenance. No analytic evaluation from that file is used as a canonical motivic identity.

The local paper also explicitly identifies $P_{6,4}$ with $K_{4,4}$ and records the analytic relation $P_{6,4}=12P_4P_3-16P_{6,3}$ at [source lines 1288–1294](../input/arxiv-1603.04289v2/source/coaction.tex).

The completed edge set for $C_{6,3}$ is

$$
\{12,13,14,17,23,24,28,35,36,45,46,57,58,67,68,78\}.
$$

Deleting vertex 1 gives

$$
E(H)=\{23,24,28,35,36,45,46,57,58,67,68,78\}.
\tag{3}
$$

The trivalent vertices are $2,3,4,7$. The induced edges among them are $23,24$, so either is eligible for the two-sum. A tetrahedron marked along one edge has a disjoint unused eligible edge. Applying the two-sum lemma to $H$, marked at $23$, and the tetrahedron gives a graph with edge set

$$
\{24,28,35,36,45,46,57,58,67,68,78,
29,2\,10,39,3\,10,9\,10\}.
\tag{4}
$$

It has nine vertices, sixteen edges, loop number eight, four trivalent vertices and all other vertices four-valent. The graph two-sum primitivity proof in [product-route.md](product-route.md) applies, and the canonical period is exactly $I_{K_4}^{\mathfrak m}J$.

The script [marked_product.py](marked_product.py) reproduces the marked-edge profiles of every decompletion of the five extracted completed graphs, constructs (4), and constructs the eleven-loop graph representing $J^2$. Its exact combinatorial output is retained in [marked-product.json](marked-product.json). Run `uv run python research/phi4-motivic-coaction/work/marked_product.py`.

Every decompletion of $C_{6,3}$ has eligible-edge matching number one. Every decompletion of $C_{6,4}=K_{4,4}$ has matching number zero. These statements are both transparent from the small edge lists and reproduced by the script.

## An infinite doubly marked family

Let $N=n+2\geq5$. The completed zigzag $C_N^{1,2}$ has vertex set $\mathbb Z/N\mathbb Z$ and edges joining vertices of cyclic distance one or two. It is simple and four-regular. After deleting 0, its four trivalent vertices are

$$
1,2,N-2,N-1,
$$

and the edges $(1,2)$ and $(N-2,N-1)$ are present and vertex-disjoint. Thus $Z_n$ is doubly marked.

A short cut argument verifies that this chosen graph is in the primitive class. Any vertex subset $S$ of the completed graph with $2\leq|S|\leq N-2$ has edge boundary at least six. Indeed, the distance-one cycle contributes an even positive number of crossing edges. If it contributes exactly two, $S$ is a cyclic interval; because both it and its complement have at least two vertices, the distance-two edges contribute four more. If the first cycle contributes at least four and the distance-two edges contribute at least two, the bound is immediate. The only remaining possibility is zero distance-two crossing edges. This is impossible for odd $N$; for even $N$, it forces $S$ to be a parity class, and the distance-one contribution is $N\geq6$.

It follows that the induced graph on such $S$ has at most $2|S|-3$ edges. In the decompletion, this gives the strict logarithmic power-counting inequality for every proper connected vertex-supported subgraph. A proper subgraph supported on all remaining vertices has fewer edges than the whole graph and also satisfies the strict inequality. Disconnected subgraphs satisfy it componentwise. Finally,

$$
|E(Z_n)|=2n,\qquad |V(Z_n)|=n+1,\qquad h(Z_n)=n.
$$

The two-sum lemma therefore applies at every stage. Joining doubly marked graphs along one mark each leaves their unused marks eligible and vertex-disjoint. This proves (1). It enlarges the earlier $K_4,W_4$ subalgebra to the whole chosen zigzag series.

The numerical zigzag evaluations are discussed in the supplied Panzer–Schnetz source, but are unnecessary for this argument. In particular, (1) is a statement about canonical graph amplitudes even before identifying any of them with a motivic odd zeta value.

## The matching constraint

For a nontrivial primitive graph in this class, the four-valent bound and logarithmic condition give four trivalent vertices, with other vertices four-valent; see [the graph route](graph-route.md). Let $T(H)$ be the graph induced by those four trivalent vertices and let $\nu(H)\in\{0,1,2\}$ be its matching number. An eligible two-sum consumes the endpoints of its selected edges: those vertices become four-valent.

The new trivalent graph is the disjoint union

$$
T(H_1\oplus_2H_2)
=\big(T(H_1)\setminus V(e_1)\big)
\sqcup\big(T(H_2)\setminus V(e_2)\big).
\tag{5}
$$

No cross-edge joins these two remaining vertex sets. Each set has only two vertices. Choosing $e_i$ within a maximum matching maximizes the number of surviving marks, and gives

$$
\nu(H_1\oplus_2H_2)=\nu(H_1)+\nu(H_2)-2,
\qquad\nu(H_i)\geq1.
\tag{6}
$$

Thus two doubly marked factors leave two marks; a doubly and a singly marked factor leave one; two singly marked factors leave none. An iterated product assembled only through these eligible two-sums can contain at most two singly marked factors alongside any number of doubly marked factors. More than two singly marked factors would require a negative value in the telescoping bound from (6). This is an obstruction to this construction, not an all-loop nonmembership theorem for their product in $V$.

Formula (2) follows by first assembling any finite zigzag monomial into a doubly marked graph and then attaching at most two copies of $H$. If the monomial is the unit, use $H$ itself or the direct two-sum of two copies of $H$. More generally, if $\mathcal A_2$ is the algebra generated by all canonical doubly marked amplitudes and $S_1$ is the linear span of canonical singly marked amplitudes, then the same construction proves

$$
\mathcal A_2+\mathcal A_2 S_1+\mathcal A_2 S_1^2\subseteq V,
$$

where $S_1^2$ denotes the linear span of pairwise products. It does not prove that $V$ or this displayed space is an algebra.

## Consequence for the finite MZV certificate

Fix the canonical representatives corresponding to the standard zigzags for $P_3,P_4,P_5,P_{6,1},P_{7,1}$ and the explicit graph (3) for $P_{6,3}$. Every product used in [the 16-dimensional tabulated MZV certificate](period-route.md) is then a canonical primitive amplitude or a canonical linear combination of them by the present construction:

* $P_3^2,P_3^3,P_3P_4,P_3P_5,P_4^2,P_3^2P_4$ are covered by (1).
* $P_3P_{6,3}$ is covered by (2), explicitly by (4).

Consequently an extra independent product-identity assumption is unnecessary for those particular selected representatives. What remains is to prove that their canonical framed amplitudes are the stated motivic MZV lifts, including the standalone generators $P_{7,2}$ and $P_{8,16}$ with the intended graph representatives. An analytic identity between different decompletions is not used to identify their canonical amplitudes here. The full MZV certificate remains conditional on these canonical evaluation statements.

## Why simple changes do not fix the triangle-free example

The actual unmarked example is $K_{3,4}$. Its four trivalent vertices lie in one bipartition class and have no edges between them. Every decompletion of its completed graph $K_{4,4}$ is again isomorphic to $K_{3,4}$, so changing the deleted vertex cannot produce an eligible mark, even if canonical completion invariance were available.

A Whitney twist requires a two-vertex separation. The graph $K_{3,4}$ is three-vertex-connected, so this operation has no nontrivial place to act. More generally, its three-connected graphic matroid determines its simple graph up to isomorphism; therefore edge-coordinate permutations preserving the Kirchhoff polynomial cannot supply a nonisomorphic marked representation. Ordinary planar duality is also unavailable because $K_{3,4}$ is nonplanar. These are obstructions only to these specific elementary transformations.

Gluing a tetrahedron to an arbitrary edge of $K_{3,4}$ produces a five-valent vertex: that edge has one trivalent and one four-valent endpoint, so the corresponding new degrees are four and five. The canonical product identity still exists for the unrestricted primitive graph, but that graph is outside the target $\phi^4$ class. Splitting the five-valent vertex into two vertices joined by a new edge would preserve $h$ while increasing $N$ by one, and therefore would break $N=2h$. Subdividing an existing edge would not change the original vertex's valence. A compensating signed parametric identity would be needed.

## The signed relation route

A targeted primary-source search located the historical origin of

$$
P_{6,4}+16P_{6,3}=12P_3P_4.
\tag{7}
$$

Broadhurst's [1985 report, *Massless scalar Feynman diagrams: five loops and beyond*](https://arxiv.org/abs/1604.08027), §6.3, equation (6.12), gives the equivalent relation $16\ell+m=12a\times b$. The derivation uses angular polynomial expansions, partial fractions and constrained infinite sums. Its final discussion asks for a derivation avoiding those difficult sums. Schnetz's later [*Calculation of the $\phi^4$ 6-loop non-zeta transcendental*](https://arxiv.org/abs/hep-th/9912149) evaluates the triangle-free example through contour integrals and MZV reduction. These supply analytic evaluations; the targeted search did not locate a direct rational Schwinger-parameter or Stokes certificate for (7).

A canonical version of (7) would be useful: it would place the unmarked amplitude in the span of marked amplitudes and allow products with the zigzag algebra to be handled by the construction above. However, the needed relative-cohomology transport of the analytic reductions has not been constructed. It is not legitimate to infer the canonical version from equality of its numerical evaluations.

The productive next step for this branch is therefore either an explicit parametric/Stokes realization of (7), or a direct motivic evaluation of the chosen six-loop graph amplitudes. Repeated graph completion or Whitney twists do not address the identified obstruction.
