# Binary DCI family and primitive unit closure

Research date: 2026-11-15. The new primary source is [He–Jiang, arXiv:2506.20095v3](https://arxiv.org/abs/2506.20095v3), published as [JHEP 01 (2026) 088](https://doi.org/10.1007/JHEP01%282026%29088). Version 3, dated 31 March 2026, corrects ancillary data. This exploration uses its final graph-map assignments.

The main derived result is an all-loop closure criterion: among the paper's **canonical** binary DCI integrands, a monomial closure on the same four boundary vertices gives an admissible unit-edge graph if and only if the word is strictly alternating. The closure is unique and is the completed zigzag. The proof below does not assume conjectural period independence.

An exact finite classification of the noncanonical mapped graph representatives also finds no counterexample. It retains two equal-period pairs of admissible graphs and supplies all-index Martin certificates for both: one by the three-vertex-cut product identity, the other by an explicit ordinary twist.

## Covariant integrand recurrence

Let \(q_{ij}=x_{ij}^2\). Work with the covariant integrand whose four external vertices \(1,2,3,4\) have net degree one, the convention used for the source's position diagrams. An edge of weight \(e\) contributes \(q_{ij}^{-e}\); negative weights are numerator factors.

The canonical construction starts with the word \(1\), represented by the four-star with internal vertex 5. Subsequent letters obey the source's Section 3.2 rule: \(0\) means inverse boxing at vertex 1; \(1\) means multiplication by \(u=q_{12}q_{34}/(q_{13}q_{24})\) followed by inverse boxing at vertex 4. Words start with \(1\) and contain no \(11\).

The rules have the following exact edge form, with a fresh internal vertex \(z\):

* On \(0\), replace the old boundary label \(1\) by \(z\), add \(z1,z2,z4\) with weight one, and subtract one from the weight of edge \(24\).
* On \(1\), replace the old boundary label \(4\) by \(z\), add \(z4,z1,z2\) with weight one, and subtract one from the weight of edge \(12\).

The first rule is multiplication by \(q_{24}/(q_{1z}q_{2z}q_{4z})\) after relabelling. For the second, the cross-ratio factor becomes \(q_{12}q_{3z}/(q_{13}q_{2z})\), while inverse boxing multiplies by \(q_{13}/(q_{4z}q_{1z}q_{3z})\); their product is \(q_{12}/(q_{4z}q_{1z}q_{2z})\). Thus the simplified second rule includes the cross-ratio normalization exactly.

Every internal vertex has net degree four after each operation, while each boundary vertex retains net degree one. No positive boundary-to-boundary edge is created by either rule.

## Numerator invariant

**Proposition.** Complete the canonical integrand by adding the six unit edges of \(K_4\) on the boundary. The total multiplicity of its remaining negative edges is exactly the number of overlapping occurrences of \(00\) in the word.

**Proof.** Consider successive runs of zeros after the initial \(1\). Immediately after a run \(0^a\), the current boundary edge \(24\) has weight \(-a\). If the next letter is \(1\), relabelling \(4\) transports this negative edge to \(2z\), and the new positive edge \(2z\) cancels one unit, leaving weight \(-(a-1)\). The operation also creates the boundary edge \(12\) with weight \(-1\).

The next letter must be \(0\). Its relabelling of \(1\) transports the negative \(12\) edge to \(2z'\), where the newly added positive edge cancels it. The new zero run then starts with boundary edge \(24\) of weight \(-1\).

Any negative edge \(2z\) left by a completed zero run is permanent: vertex 2 is never relabelled, \(z\) is internal, and later positive edges involve fresh vertices. If the final word ends with a zero run of length \(a\), \(K_4\) completion cancels one unit of its weight \(-a\), leaving multiplicity \(a-1\). If it ends with \(1\), completion cancels the current \(12\) edge of weight \(-1\). Each run therefore contributes \(a-1\), precisely its number of \(00\) occurrences. The initial one-letter word has none. \(\square\)

The exact [recurrence script](binary_canonical_closure.py) illustrates this invariant for every permitted word through length ten and records the [result](binary-canonical-closure.json). The all-loop conclusion comes from the induction above, not from that finite range.

## Every monomial closure on the same boundary

**Theorem.** For a canonical word of length \(L\), there exists a monomial boundary kernel producing a positive simple four-regular graph on its existing \(L+4\) vertices if and only if the word is strictly alternating. In that case the kernel is uniquely the six unit edges of \(K_4\).

**Proof.** A closure must supply net degree three at each boundary vertex. Write its edge weights as \(k_{ij}\). The four degree equations imply equality on opposite pairs:

$$
k_{12}=k_{34}=a,\qquad
k_{14}=k_{23}=b,\qquad
k_{13}=k_{24}=c,\qquad a+b+c=3.
$$

If a completed zero run has length at least two, the numerator invariant leaves a negative edge involving an internal vertex, which no boundary kernel can cancel.

If every such defect is in the final zero run, the current boundary edge \(24\) has weight at most \(-2\). Removing its numerator requires \(c\geq2\), but the opposite edge \(13\) had weight zero and would then have multiplicity at least two. A simple unit graph is impossible.

Thus an admissible word has no \(00\). Together with the defining exclusion of \(11\), it must be strictly alternating. Conversely, an alternating word longer than one has exactly one boundary edge of weight \(-1\), either \(12\) or \(24\), and no other negative edge. Its opposite edge has weight zero, forcing the corresponding closure weight to equal one. The other two opposite-pair weights must lie in \(\{0,1\}\) and sum to two, so both equal one. For the one-letter word all three weights must equal one directly. \(\square\)

The restriction to simplicity loses no admissible graph here: these completions have at least five vertices, and cyclic 6-edge-connectivity excludes parallel edges in that range.

To identify the positive graph explicitly, label the successive internal vertices \(5,6,\ldots,L+4\). Its cyclic order is

$$
\begin{cases}
(5,6,\ldots,L+4,1,4,3,2),&L\text{ odd},\\
(5,6,\ldots,L+4,4,1,3,2),&L\text{ even}.
\end{cases}
$$

The recurrence gives exactly the edges at cyclic distances one and two, so the graph is \(C^{L+4}_{1,2}\). It is primitive. Indeed, a nontrivial vertex subset forming one cyclic interval has six edges to its complement when both sides contain at least two vertices. With at least three intervals, the cycle edges alone give at least six. With exactly two intervals, there are four cycle edges crossing, and at least two distance-two edges also cross: otherwise membership would be 2-periodic, forcing the excluded four-vertex alternating cycle. Singleton cuts have size four.

Odd-length direct closures may be nonplanar, which is permitted in the research problem. The source's preferred planar construction with an additional vertex is a different closure and must retain that change of graph size.

## The rational ladder ratio does not survive

The source's ladder word is \(10^{L-1}\), and its alternating word yields the zigzag with \(\phi^4\) loop number \(L+2\). Their established period formulas give

$$
\frac{P_{\rm ladder}(L)}{P_{\rm zigzag}(L+2)}
=
\begin{cases}
(L+2)/4,&L\text{ even},\\
(L+2)/\bigl(4(1-2^{-2L})\bigr),&L\text{ odd}.
\end{cases}
$$

For \(L=1,2\), the two words already coincide. For every \(L\geq3\), the ladder word contains \(00\), so the theorem excludes every same-boundary monomial primitive unit closure of its canonical integrand. The attractive rational proportionality therefore compares an admissible zigzag with a numerator-bearing canonical representative, not two distinct admissible graphs.

This conclusion concerns canonical representatives. A binary function can have other graph representatives, so those must be assessed separately.

## Exact mapped representative classification

The corrected [fmap.m](https://arxiv.org/src/2506.20095v3/anc/fmap.m) contains repeated assignments. The [classifier](binary-admissibility.py) uses the **last** integrand and graph-map assignments, as their effective Wolfram definitions require. It parses 1,307 listed records at source loop orders \(4\) through \(9\), retaining the 12 numerator-free simple graphs and checking all nontrivial cuts. This scope is the supplied mapped records, not every graph or every possible representation of a binary function.

Let \(Z_\ell\) denote the completed zigzag of \(\phi^4\) loop order \(\ell\). The admissible records are:

| Source loop \(L\) | Final map index | Graph or three-vertex-cut factorization |
| --- | --- | --- |
| 4 | 2 | \(Z_6=P_{6,1}\) |
| 5 | 7 | \(Z_4Z_4\) |
| 6 | 16 | \(Z_8=P_{8,1}\) |
| 7 | 162 | \(Z_4Z_6\) |
| 8 | 1609 | \(Z_{10}=P_{10,1}\) |
| 8 | 1976 | \(P_{10,33}\), source tag ternary |
| 8 | 2442 | \(Z_4^3\) |
| 8 | 2528 | \(P_{10,19}\), source tag ternary |
| 8 | 2544 | \(Z_4^3\) |
| 9 | 5092 | \(Z_4Z_8\) |
| 9 | 35230 | \(Z_6^2\) |
| 9 | 36948 | \(Z_4P_{8,3}\), source includes a ternary factor |

Products denote the established three-vertex-cut graph factorization, not disconnected graphs. The [exact result](binary-admissibility.json) records edge lists, census isomorphisms, complete factorization trees, source hashes, and certificates.

The two \(Z_4^3\) representatives have equal period \(8000\zeta(5)^3\) and equal full Martin sequence \(M(Z_4^{[r]})^3\); their first term is \(14^3=2744\).

The ternary pair is retained rather than dismissed because of its source label. The old version-locked period census gives the same exact symbolic period formula for \(P_{10,19}\) and \(P_{10,33}\). A direct ordinary-twist certificate relates final-map graph 1976 to graph 2528: take cut \(\{3,5,9,11\}\), side \(\{1,6,7,10,12\}\), and double transposition \((3\,5)(9\,11)\). The vertex relabelling after the twist is recorded in the result. The established twist theorem proves equality for every Martin index. Published Martin data additionally give

$$
M_1(P_{10,19})=M_1(P_{10,33})=2750,\qquad
M_2(P_{10,19})=M_2(P_{10,33})=2464898490\cdot2^{18}.
$$

No new Martin computation was needed. These finite values support the identification; the twist certificate proves the infinite identity.

## Consequence and remaining scope

No exact equal-period or rational-proportional pair with differing Martin data was obtained from this source after enforcing graph admissibility. The canonical all-loop ladder-versus-zigzag mechanism is excluded structurally. The two identified equal-period pairs surviving in the mapped graph data have existing all-index product or twist explanations.

This is not a theorem that no further rational relations exist among these real periods: general independence of zeta products has not been assumed. Nor does the canonical closure theorem cover arbitrary noncanonical representations, extra exterior vertices, or integral identities that remove numerator factors. Those remain possible routes requiring new explicit constructions.
