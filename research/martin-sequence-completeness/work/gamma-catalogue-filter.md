# Published Martin data as a gamma-certificate filter

Research date: 2026-11-15. This is an exact arithmetic filter for the newly identified scalar gamma potentials. It evaluates no new Martin terms and uses no numerical period approximation. The conclusions concern the finite catalogue range and its full product closure, not all graphs. A later [saddle obstruction](gamma-asymptotic-obstruction.md) excludes the two particular potentials below at every size; the first-value size separation remains an additional finite-range result.

## Source and coverage

The supplied Panzer–Yeats source, §8, identifies Martin4.txt as its ancillary table of Martin invariants of three-vertex-cut-irreducible primitive \(\phi^4\) graphs through eleven loops. The [version-locked data](source/martin4-2304.05299v2.txt.gz) was extracted from the arXiv source archive; its member name and exact digest are recorded in [the provenance](source/martin4-2304.05299v2-provenance.json).

There are 10,119 graph records with both \(M(G)\) and \(M(G^{[2]})\), including the doubled-triangle unit. The [filter script](gamma_catalogue_filter.py) parses only positive integer products and powers from these assignments. Its initial plain-integer parser rejected the factored second terms; the final parser retains their exact factors and reads all records.

Use grade \(g=|V|-3=\ell-1\). The source data covers \(g\leq10\). The script closes the signatures

\[
(g,M_1,M_2)
\]

under multiplication of \(M_1,M_2\) and addition of grade, up to grade ten. It deliberately permits every formal product, including products whose factors might lack the necessary triangles. This is an overapproximation of realizable graph products.

Every admissible graph in the range either is in the irreducible catalogue or splits recursively at a three-vertex cut into such factors. The [triangle factorization](product-gluing.md) preserves admissibility and gives exact multiplicativity. Thus the enlarged signature set contains every admissible graph in the range; its extra formal products cannot invalidate an exclusion.

## Product closure

The exact counts are:

| Grade \(g\) | Source signatures | Signatures after all formal products |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 1 | 1 |
| 4 | 1 | 2 |
| 5 | 4 | 5 |
| 6 | 9 | 12 |
| 7 | 29 | 35 |
| 8 | 129 | 146 |
| 9 | 776 | 825 |
| 10 | 6,030 | 6,225 |

There are 7,253 signatures in total.

**First-value size separation.** No first Martin value occurs in two different grade sets. Consequently, within this catalogue and all its grade-bounded products, \(M_1\) alone determines the number of vertices.

This is a finite-range fact derived from the author data. It is not a general size-recovery theorem from one term. The general size-recovery result uses the complete sequence's asymptotic growth.

## Unequal-size gamma potential

The paired denominator-ten potential in [the scalar gamma analysis](scalar-gamma-charge.md), which initially survived the rationality and parity tests, has physical multiplier one, vertex change \(-1\), first Martin ratio one, and required second ratio

\[
\frac{637}{117612}.
\]

It cannot connect any two admissible graphs through eleven loops, because its required first-value equality already contradicts the size separation above. The same argument excludes every nonzero integer multiple of this potential within the range.

More generally, the [first-Martin constraint](gamma-period-transfer.md) says that a physical-unit homogeneous scalar gamma certificate preserves \(M_1\). Therefore **no vertex-changing certificate in that specified class** can have both endpoints in this range, regardless of its rational denominator.

## Same-size denominator-sixteen potential

The paired denominator-sixteen potential has first Martin ratio one and second ratio

\[
\rho=\frac{1925}{168912}.
\]

Among every pair of signatures of the same grade and same first Martin value, the smallest possible ratio of the smaller second term to the larger is exactly

\[
L=\frac{203742243}{263453998}>\rho.
\]

The witness occurs at grade ten and \(M_1=11664\), with second terms

\[
92292145716658176,\qquad119340665023758336.
\]

Since \(0<\rho<1\), every positive power \(\rho^t\) is at most \(\rho<L\). Negative powers are covered by reversing the endpoint order. Thus no nonzero integer multiple of this potential can connect any two admissible endpoints through eleven loops.

The [exact result](gamma-catalogue-filter.json) records every grade count, all cross-grade first-value checks, the rational lower-bound witness, and the source digest. No higher sequence computation is needed for these exclusions.

## Remaining scope

This finite filter alone does not exclude higher-loop realizations. The later saddle theorem excludes the two specific potentials at all sizes, because their zero-limits are not one. The still stronger [scalar gamma rigidity theorem](scalar-gamma-rigidity.md) now forces every actual homogeneous rational scalar counter in the stated local move class to vanish. The finite first-value size separation above remains an independent fact about the exact catalogue. Nonhomogeneous analytic transformations and period equalities not represented by that move class remain outside these conclusions.
