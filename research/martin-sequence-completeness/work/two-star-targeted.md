# Targeted second-star interaction

Research date: 2026-11-15. A targeted second insertion across the negative spoke that blocks reflection does not create a new reduced core within the stated continuation class. The corrected experiment exhausts 3,146 new eleven-vertex states. It does not resume the old large queue or exclude general two-auxiliary certificates.

## Selection

The [completed one-auxiliary signed component](signed-star-period-two_saturated-10.json.gz) has 1,073 ten-vertex states with no three-neighbor star and 1,530 with exactly one, besides the initial nine-vertex core. The saved whole-triangle eleven-vertex record contains many reducible star pairs. The [local reduction note](two-star-local.md) explains why simply trying both contraction orders often reproduces known lower states: nonadjacent contractions commute, adjacent orders agree directly or through a safe reflection, and a whole second insertion followed by old-star contraction becomes a whole or two-saturated lower insertion.

The new selection instead targets the 116 four-stars whose reflection is blocked by the spoke \(-a\), identified in [the chamber obstruction](chamber-reflection-obstruction.md). For such an edge \(uv\), choose a common neighbor \(w\) with positive bundles \(uw,vw\), saturate those two bundles, and select

\[
\beta_{uv}=2r-\omega_{uw}-\omega_{vw}>0.
\]

Exactly 38 insertions satisfy the strict local conditions. Every selected triangle has weight multiset \(\{r,a,b+c\}\), and its residual \(uv\) edge becomes \(-r\).

After insertion, the first targeted twist is required to have both the old blocked center and the inserted center in its four-vertex separator. This is a focused interaction class, not a claim that all two-star identities require simultaneous exposure.

## Continuation policy

The [script](two_star_targeted.py) gives lower vertex counts priority, followed by the number of contractible stars. It permits:

* Star contractions and safe four-star reflections at every new state.
* Signed compensated twists after reduction to at most ten vertices.
* No additional insertions and no unrestricted eleven-vertex twist expansion.

Gamma potentials retain the period convention \(\mathcal P_{\mathrm{state}}=F\mathcal P_{\mathrm{initial}}\). Fixed-target and exact Barnes-compatible target checks are available at new reduced states. All selected local gamma arguments are positive throughout \(a,b,c>0\); signed backgrounds are allowed by [signed period move](signed-period-move.md).

## Corrected result

| Quantity | Exact result |
| --- | --- |
| Targeted insertions | 38 |
| Qualifying simultaneous-center separators in those inserted graphs | 0 |
| New states generated | 3,146 |
| New states processed | 3,146 |
| Remaining queue | 0 |
| Vertices in every new state | 11 |
| Contraction moves | 2,462 |
| Safe reflection moves | 19,560 |
| New reduced cores | 0 |
| Gamma conflicts | 0 |
| Target hit | None |
| Corrected runtime | 3.46 seconds |

Every contraction returns to the existing one-auxiliary component. The reflection/contraction closure produces no new ten- or nine-vertex state. No further expansion was launched because there was no new reduced-core evidence.

The [corrected full archive](two-star-targeted.json.gz) contains all insertion witnesses, parent moves, gamma potentials, source digest, marked-separator counts, and new states. A [compact summary](two-star-targeted-summary.json) records the bounds and vertex distribution.

## Enumeration correction

The first version filtered marked boundaries **after** calling a shared twist generator that already deduplicated labeled graph outputs. An eligible marked twist could therefore be hidden by an equivalent output represented by an earlier unmarked boundary. That ordering did not justify the provisional zero-interaction count.

The corrected generator first selects boundary sets containing both marked vertices, counts their separators, and only then deduplicates their twist outputs. The corrected count is zero qualifying separators, independently of output deduplication. The rest of the corrected closure again has 3,146 states, but only the corrected calculation supports the stated conclusion.

The original output is retained unchanged as [the superseded record](two-star-targeted-superseded.json.gz). It is not used as evidence for the result above. Only the affected 38-insertion experiment was rerun; no earlier positive-cone search or large frontier was repeated.

## Scope

The [local two-star relations](two-star-local.md) justify contraction-order reductions, but not a universal greedy normal form. In particular, one twist can expose the first center and make it noncontractible before a later twist exposes the second center. Such alternating exposure, twists after other eleven-vertex transformations, unrestricted selected triangles, and different targeted insertion geometries remain outside this experiment.

The exceptional \(31/35\) identity and the general completeness conjecture remain unresolved.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/two_star_targeted.py --limit 10000 --seconds 150
