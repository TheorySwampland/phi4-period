# Compressed weighted-duality eligibility

Research date: 2026-11-15. None of the 3,114 saved source anchors has a planar decompletion whose surviving exponents satisfy \(0<\alpha_e<2r\) on an open chamber inside \(a,b,c>0\). This blocks the proposed compressed weighted-duality generator on this particular anchor set. It is a static eligibility obstruction, not an orbit computation or a verdict on weighted duality elsewhere.

## Generator and scanned state

For a completed weighted graph of degree \(4r\), the proposed move deletes a vertex to obtain a planar graph \(H\), replaces each dual edge exponent by \(\beta_e=2r-\alpha_e\), and adds a completion vertex with edge forms \(4r-\sum_{e\ni v}\beta_e\). Completion edges may be signed. Its proposed period factor is

\[
\frac{P_{\mathrm{new}}}{P_{\mathrm{old}}}
=
\prod_{e\in E(H)}\frac{\Gamma(\alpha_e)}{\Gamma(2r-\alpha_e)}.
\]

Parallel dual edges must contribute separate gamma arguments even when their weights are aggregated in the completed graph. The new script implements this representation and one planar embedding per eligible support. The absence of eligible supports means that no dual output is constructed here; the constructor, completion cut checks, and target comparison are not exercised by this scan. The analytic justification is separate from this eligibility result.

The source is the side-zero subset of [the retained one-saturated closure](one-saturated-closure.json.gz): the original 2,604 signed states and the 510 processed ten-vertex states retained at the earlier alternating-exposure checkpoint. There is one nine-vertex graph and 3,113 ten-vertex graphs, giving 31,139 vertex deletions. The later 3,073-state lower extension and the eleven-vertex frontier are outside this scan.

## Exact result

The first pass requires both \(\alpha_e\) and \(2r-\alpha_e\) to have nonnegative coefficient triples and be nonzero. This is equivalent to their strict positivity throughout \(a,b,c>0\).

| First-pass category | Decompletions |
| --- | ---: |
| Positive throughout the full cone | 3,582 |
| Of these, nonplanar | 3,582 |
| Rejected by coefficientwise positivity | 27,557 |

A second pass examines only the rejected candidates. It first excludes any candidate with an argument form that is nonpositive everywhere on the positive cone. For the remaining mixed forms, exact rational polygon clipping on \(a+b+c=1\) tests simultaneous strict positivity of every \(\alpha_e\) and \(2r-\alpha_e\).

| Second-pass category | Decompletions |
| --- | ---: |
| Single nonpositive argument obstruction | 26,375 |
| Joint strict positivity polygon infeasible | 215 |
| Feasible on an open positive chamber | 967 |
| Of these, nonplanar | 967 |

Thus all 4,549 decompletions satisfying the generator's positivity hypothesis somewhere in the open positive cone have nonplanar support. The other 26,590 fail its positivity hypothesis. There is no eligible planar support, dual output, new state, or target match to test.

Planarity is a support property on an open chamber, so the negative result does not depend on selecting a particular embedding. Special parameter faces where edge forms vanish, cones allowing an original parameter to be negative, and other source states are not covered.

The first scan takes 1.12 seconds and the chamber completion 0.45 seconds. Both exhaust their lists naturally, far below the initial 60-second budget. No saved orbit move is replayed and no new orbit is expanded.

## Structural interpretation

The [direct insertion support lemma](planar-decompletion-obstruction.md) supplies a related obstruction. If an initial graph has no planar decompletion, a single three-star insertion cannot create a planar decompletion by deleting an old vertex: eliminate the surviving degree-three star, or suppress its degree-two remnant, to obtain a planar supergraph of an old decompletion.

Deleting the new center cannot help when at most two triangle edges are saturated. Those removed old edges share a common endpoint; deleting that endpoint from the purported planar residual graph would contain a planar old decompletion. Only a whole-triangle insertion can evade this direct-insertion argument. The lemma does not automatically extend across subsequent twists or reflections; the static scan supplies the actual result for the stored anchors.

## Record

* [Full-cone scan and dual constructor](compressed_weighted_duality.py), with [its result](compressed-weighted-duality.json.gz).
* [Exact chamber completion script](compressed_weighted_duality_chamber.py), with [its result](compressed-weighted-duality-chamber.json.gz).
* [Direct insertion support obstruction](planar-decompletion-obstruction.md).

The archives retain the source hash, exact counts, positivity scope, and stopping status. The chamber archive also records the coefficientwise nonpositive argument witnesses and their frequencies. Reproduction uses `uv run --with networkx --with pynauty` followed by the relevant script path from the repository root.
