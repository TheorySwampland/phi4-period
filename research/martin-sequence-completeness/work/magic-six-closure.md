# Six loop magic closure and the exceptional eight loop pair

Research date: 2026-11-15. The eight seeds in equation (50) of [He–Jiang–Liu–Zhang, arXiv:2502.08871v2](https://arxiv.org/html/2502.08871v2) have been extracted and matched to the exact completed integrands used in its period relation (57). Every standard closure has a negative edge weight. More strongly, all numerator-free, simple, four-regular closures of these seeds using a monomial kernel on the same four boundary vertices have been classified: the only resulting isomorphism type is \(P_{8,3}\), from the last seed. Neither \(P_{8,31}\) nor \(P_{8,35}\) occurs.

This is a combinatorial scope result for the specified relation. It supplies no new numerical period equality and does not exclude other identities that first eliminate numerator factors.

## Exact source and extraction

The six-loop figures are the author-source files magic61.pdf through magic68.pdf, in their displayed order. Their solid planar networks are momentum diagrams. The dual position graph has four boundary vertices \(1,2,3,4\), six internal vertices corresponding to bounded faces, and the dashed lines give numerator edges between regions.

The exact completed integrands are independently available as boxed monomials in the primary [Periods_6loop_Correlator.nb](https://arxiv.org/src/2308.07219v2/anc/Periods_6loop_Correlator.nb), accompanying [Brown–Heslop–Wen–Xie, arXiv:2308.07219v2](https://arxiv.org/abs/2308.07219v2), the reference cited by the 2025 paper for these periods. Only derived graph data and source hashes are retained here; the author archives remain in a local reading cache.

The [reproducer](magic_six_closure.py) parses the 26 notebook integrands without evaluating notebook code, verifies net weighted degree four at every vertex, extracts the eight PDF vector graphs, and matches each standard closure to a notebook entry by signed-graph isomorphism. The [result](magic-six-closure.json) records complete numerator and denominator edge lists, explicit isomorphisms, automorphism orders, and source hashes.

With \(q_{ij}=x_{ij}^2\), the retained numerator factors are:

| Figure seed | Completed \(f\)-graph index | Numerator edges in the notebook labelling | Automorphism order |
| --- | --- | --- | --- |
| 61 | 25 | \(47,68\) | 1 |
| 62 | 17 | \(46,58,79\) | 2 |
| 63 | 8 | \(24\) | 2 |
| 64 | 2 | \(18,2\,10,46,47\) | 2 |
| 65 | 1 | \(19,2\,10,36,58\) | 4 |
| 66 | 23 | \(24,36\) | 2 |
| 67 | 6 | \(24,29,46,58\) | 2 |
| 68 | 14 | \(46\) | 4 |

For example, \(2\,10\) means the pair \(\{2,10\}\), not an edge multiplicity. Every listed numerator edge has multiplicity one. The automorphism orders agree with the normalization factors in (57), so the indexing is not inferred merely from the number of numerator factors.

## Standard period relation

Let \(p_i\) denote the period of one labelled completed integrand, so the paper's permutation-summed convention is \(\mathcal P(f_i)=10!\,p_i/|\operatorname{Aut}(f_i)|\). Equation (57) therefore becomes

$$
-4p_{25}-4p_{17}+2p_8+2p_2+2p_1+2p_{23}-2p_6+p_{14}
=-3432\zeta(13).
$$

None of the eight \(p_i\) on the left is the direct period of an admissible unweighted graph. Among all 26 completed integrands in the cited notebook, only number 26 has no numerator; exact graph isomorphism identifies it with \(P_{8,1}=C^{10}_{1,2}\), whose known period is \(1716\zeta(13)\). Thus the right side is \(-2P_{8,1}\), not \(-P_{8,1}\).

Deleting a vertex does not repair a reduced net-four weighted graph with a negative edge. If a negative edge survives deletion, the decompletion still has a numerator. If every negative edge is incident to the deleted vertex \(v\), choose an endpoint \(w\) of one such edge with weight \(e_{vw}<0\). Once \(v\) is deleted, all remaining weights are positive and the ordinary degree at \(w\) is \(4-e_{vw}>4\). Such a graph cannot be a decompletion of a unit-edge four-regular graph. This rules out treating a choice of the vertex at infinity as an admissibility fix for any row of the table.

## All boundary closures without added vertices

The standard closure is not the only possible exterior monomial. To cover that possibility, keep all ten vertices and allow any monomial kernel involving only the four boundary coordinates.

Six seeds, namely 61, 62, 64, 65, 66, and 67, have numerator edges involving an internal vertex. Such a factor cannot be cancelled by a kernel depending only on boundary coordinates. The two remaining seeds are 63 and 68.

In the dual position representation before external normalization, their boundary degrees are

$$
(a,b,a,b)=(1,3,1,3)\quad\text{for seed 63},
\qquad
(a,b,a,b)=(2,3,2,3)\quad\text{for seed 68}.
$$

Their normalized DCI integrands have external numerator \(q_{13}^{a}q_{24}^{b}\). Write a candidate boundary kernel as \(\prod_{i<j}q_{ij}^{-k_{ij}}\). To make every completed vertex have conformal degree four, its four boundary degrees must be four. Solving those four linear equations gives

$$
k_{12}=k_{34}=A,\qquad
k_{14}=k_{23}=B,\qquad
k_{13}=k_{24}=C,\qquad A+B+C=4.
$$

For the completed graph to be simple and numerator-free, the new cross-boundary edge weights \(A,B\) and the residual diagonal weights \(C-a,C-b\) must all lie in \(\{0,1\}\).

For seed 63 this is impossible: \(C-1\) and \(C-3\) differ by two and cannot both belong to \(\{0,1\}\). Notice that its absence of dashed numerator lines in the drawing was insufficient; its external degrees already obstruct a simple unit closure.

For seed 68, the constraints force \(C=3\) and \(A+B=1\). There are exactly two possibilities, \((A,B)=(1,0)\) or \((0,1)\). Label the six internal faces \(A,\ldots,F\) in the upper and lower rows of the rectangular grid. Its position-space denominator edges are

$$
\begin{aligned}
\{&1A,1D,2A,2B,2C,3C,3F,4D,4E,4F,\\
&AB,AD,BC,BE,CF,DE,EF\}.
\end{aligned}
$$

Here the face letters are vertex labels, unrelated to the kernel exponents \(A,B\) above. The two closures add respectively

$$
\{13,12,34\},\qquad \{13,14,23\}.
$$

Both are simple four-regular graphs. Exact finite cut enumeration gives minimum nontrivial cut size six, and exact catalogue isomorphisms identify both with \(P_{8,3}\). The full vertex maps are in the result file.

This exhausts all monomial boundary kernels producing a positive simple ten-vertex graph from any of the eight seeds. Boundary relabelling does not change the resulting isomorphism classification.

## Relation to the exceptional target

The catalogue representatives of \(P_{8,31}\) and \(P_{8,35}\) are both nonplanar and neither has a planar decompletion; the result file records the finite planarity calculation. More decisively, the complete boundary-kernel classification above produces neither graph. Thus neither the standard integrated relation (57) nor a different monomial closure on the same four boundary vertices directly provides the sought equality \(P_{8,31}=P_{8,35}\).

Additional exterior vertices, non-monomial kernels, cancellations among weighted terms after other transformations, or identities that integrate away numerator factors are outside this classification. They require a new explicit construction, rather than reading a two-term primitive equality out of the published six-loop relation.

## Reproduction

Use locally cached copies of the two version-locked source files:

    uv run research/martin-sequence-completeness/work/magic_six_closure.py --notebook <Periods_6loop_Correlator.nb> --archive <2502.08871v2-source-tar>

The notebook hash is da466b91c2d4bf4d0f4e24243ef2bcef6fbd180285a490686bfb6e15263b11ba and the source-archive hash is c70dd027421412c43eb3e1b53bbc2567073f8efa7dd78286907d1b91e6008465. The script uses only finite graph extraction, signed isomorphism, degree, cut, and planarity operations. It neither evaluates Feynman periods numerically nor extrapolates a Martin prefix.
