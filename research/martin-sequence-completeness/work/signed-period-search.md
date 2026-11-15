# Signed-exponent period search

Research date: 2026-11-15. This exploration allows negative intermediate edge exponents while retaining strict positive star/triangle arguments. It searches for weighted-period certificates connecting \(K_{31,3}(a,b,c)\) and \(K_{35,1}(a,b,c)\). No such certificate was found in this bounded batch. The results and underlying analytic arguments remain subject to independent review.

## Analytic scope

The [signed period move](signed-period-move.md) proves that compensated weighted twists preserve the strict completed cut inequalities for arbitrary real edge exponents. A negative exponent gives a positive numerator factor at real Euclidean positions. Positive local star–triangle arguments also preserve cut convergence, even when a selected triangle exponent exceeds the original edge exponent and leaves a negative residual.

The search therefore treats the intermediate objects as convergent weighted position-space integrals. It assigns no combinatorial Martin invariant to a graph with a negative multiplicity. An endpoint period identity, followed by Barnes reconstruction and the integer-dimension criterion, would instead yield the desired original Martin identity.

All weights are homogeneous integer linear forms in \(a,b,c\), with regular degree \(D=4(a+b+c)\). Each selected star and triangle form is coefficientwise nonnegative, nonzero, and hence strictly positive throughout \(a,b,c>0\). Background edges may have arbitrary signed coefficient triples. The cut-preservation theorem, rather than edge positivity, justifies the intermediate period domain.

## Gamma potential

For a triangle-to-star insertion, the recorded multiplier is

\[
\frac{\Gamma(\beta_{12})\Gamma(\beta_{13})\Gamma(\beta_{23})}
{\Gamma(\alpha_1)\Gamma(\alpha_2)\Gamma(\alpha_3)}.
\]

The potential adds the three \(\beta\) forms and subtracts the three \(\alpha\) forms. Contraction reverses the potential, and a twist leaves it unchanged. Thus the stored convention is

\[
\mathcal P(\text{state})
=\left(\prod_L\Gamma(L)^{e_L}\right)\mathcal P(\text{initial core}).
\]

For the earlier nonnegative seed paths, this is the negative of the factorial counter used in the Martin search. The homogeneous gamma uniqueness argument in [signed period move](signed-period-move.md) makes graph-only canonical deduplication sound within this class.

## Search result

The [script](signed_star_period.py) supports two insertion classes:

* **Whole triangle:** select all three existing positive bundles when they sum to \(D/2\).
* **Two saturated bundles:** select two existing positive bundles in full and choose the third exponent so the selected sum is \(D/2\). The residual third edge may be negative.

In particular, a transition triangle \((a,b,c)\), with \(r=a+b+c\), permits the selection \((a,b,r+c)\), leaving residual exponent \(-r\). This activates a support change unavailable in the earlier nonnegative searches.

| Insertion class | Seed | Maximum vertices | Stored states | Processed states | Queue | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Whole triangle | Existing 36-state component | 11 | 10,021 | 509 | 9,512 | State cap reached; no target |
| Two saturated bundles | Initial core only | 10 | 2,604 | 2,604 | 0 | Queue exhausted; no target |

The whole-triangle run takes 6.19 seconds and records 22,519 signed twists, 144 insertions, and 640 contractions. Its 10,000-state cap is exceeded slightly because the current state expansion is completed. This is an unfinished frontier.

The targeted two-saturated run takes 16.55 seconds and records 58,123 signed twists, 34 insertions, and 1,530 contractions. Its full queue is exhausted under the stated moves and vertex bound.

Neither run has a conflicting gamma potential. The [summary](signed-period-search.json) records these counts and links the complete state archives:

* [Signed whole-triangle frontier](signed-star-period-whole-11.json.gz).
* [Signed two-saturated closure](signed-star-period-two_saturated-10.json.gz).

The first archive contains 9,957 states with a negative coefficient in some edge form, including 9,920 with an edge that is strictly negative throughout the positive cone. The second contains 2,558 and 2,522 such states, respectively. These are genuine extensions beyond the positive-edge class.

## Reduced-core rigidity within the targeted closure

The completed two-saturated closure has vertex distribution

\[
\#\{9\text{-vertex states}\}=1,\qquad
\#\{10\text{-vertex states}\}=2603.
\]

Its only nine-vertex state is the initial \(K_{31,3}\). Thus this one-auxiliary-vertex construction never changes the reduced nine-vertex core.

The initial core has 21 generic support edges, whereas \(K_{35,1}\) has 20. An invertible linear reparameterization cannot make a nonzero edge form identically zero on an open parameter region. Consequently, the lone nine-vertex state in this particular closure cannot match an invertibly reparameterized target either. This observation does not exclude target reparameterization in larger or different move classes.

## Implementation boundary

Signed exponents require two changes from the earlier positive-graph search:

* Vertex and edge colors are explicitly tagged in the canonical incidence graph. The negative edge form \((-1,-1,-1)\) must not share the old reserved vertex color.
* Star contraction removes an old edge when its negative residual cancels the added positive triangle exponent exactly. The earlier helper for nonnegative graphs had no need for this cancellation branch.

An initial signed attempt stopped at the exact degree assertion because of the second issue. The separate signed contraction fixes it; both results reported above come from the corrected implementation. The original helper and root scripts were left unchanged.

Every generated state is checked for the exact regular degree. No target hit occurred, so no additional certificate cut audit was performed. Strict cut preservation follows from the proved local move conditions; a future hit still requires exact replay of its stored chain and normalization.

The completed negative result applies only to the two-saturated, ten-vertex class with the displayed fixed parameter labels. The eleven-vertex whole-triangle search is incomplete. Arbitrary selected positive triangles, larger vertex bounds, further chamber restrictions, and other analytic identities remain outside these results.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/signed_star_period.py --insertion whole --max-vertices 11 --limit 10000 --seconds 120
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/signed_star_period.py --insertion two_saturated --initial-only --max-vertices 10 --limit 10000 --seconds 120
