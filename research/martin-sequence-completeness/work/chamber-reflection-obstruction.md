# Chamber reflection obstruction in the signed component

Research date: 2026-11-15. A focused exact probe shows that no smaller positive chamber activates an additional four-star reflection in the saved 2,604-state signed component. Every excluded four-star has the fixed negative spoke \(-a\). This is a bounded structural obstruction, not a general result about the exceptional pair.

## Probe

The source is the completed [two-saturated signed period component](signed-star-period-two_saturated-10.json.gz). The previous [full-cone reflection scan](signed-reflection-closure.md) already showed that its 5,336 nontrivial reflections with positive gamma arguments throughout \(a,b,c>0\) stay inside the component.

The [new script](chamber_reflection_probe.py) skips those completed full-cone cases. At every remaining four-star it asks whether all old spokes and their complements \(2r-w_i\) are strictly positive on any open subset of \(a,b,c>0\). Exact rational polygon clipping on \(a+b+c=1\) decides this feasibility question.

For a feasible output, the planned continuation retains the graph, exact gamma potential, and exact positivity polygon in the state key. It tries contraction to nine vertices, followed by signed nine-vertex twists. Both the fixed target and the [Barnes-compatible target matcher](barnes_target.py) are included, with a further positivity check for inferred target parameter forms. No distinct gamma counter or distinct polygon is discarded.

| Quantity | Exact result |
| --- | --- |
| Seed states scanned | 2,604 |
| Previously completed full-cone reflections skipped | 5,336 |
| Additional reflection candidates | 348 |
| Feasible on an open positive chamber | 0 |
| New graphs or queued states | 0 |
| Runtime | 0.23 seconds |

The [result archive](chamber-reflection-probe.json.gz) records the source digest and counts. Since no new ten-vertex state was produced, contraction and Barnes target checks were not reached. No new star insertion or unchanged cut audit was performed.

## Sign lemma

Let a four-neighbor vertex belong to a \(D=2k\)-regular signed graph that is strictly cut-convergent throughout a connected parameter domain. Its spokes satisfy \(w_i<k\), by the two-vertex cut inequalities. Consequently,

\[
w_i+w_j=2k-w_l-w_m>0
\]

for every pair of distinct spokes.

**Lemma.** If no parameter point in the domain makes all four spokes positive, then one fixed spoke is nonpositive throughout the domain.

**Proof.** Put \(A_i=\{w_i\leq0\}\). Pairwise positivity makes these relatively closed sets pairwise disjoint. If there is no point with all four spokes positive, their finite union covers the connected domain. Each \(A_i\) is then also relatively open, because its complement is the union of the other closed sets. Connectedness forces one \(A_i\) to be the entire domain. ∎

On the full cone \(a,b,c>0\), a nonzero homogeneous linear form is nonpositive everywhere exactly when all its coefficients are nonpositive. It is then strictly negative throughout that cone. The complemented spoke conditions introduce no further obstruction, since \(k-w_i>0\) already follows from cut convergence.

## Exact negative-spoke witness

The [sign extraction](chamber_reflection_sign.py) records a direct witness for every rejected candidate, without repeating polygon search:

* There are 116 distinct four-stars, each with three nontrivial pair partitions.
* All 348 rejected candidates contain exactly one globally negative spoke.
* Its coefficient form is always \((-1,0,0)\), namely \(-a\).

The full labeled witnesses are retained in [chamber-reflection-sign.json.gz](chamber-reflection-sign.json.gz).

Thus changing the ordering or narrowing an open chamber inside \(a,b,c>0\) cannot enable these reflections. Combined with the completed full-cone scan, the same signed component is closed under every four-star reflection whose old and complemented spokes are positive on any open positive-original-parameter chamber.

This conclusion keeps the original parameter cone fixed. Enlarging the initial-core convergence domain so that one transition parameter may be negative is a separate mechanism; its fresh bounded test is recorded in [negative-cone search](negative-cone-search.md).

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/chamber_reflection_probe.py --limit 20000 --seconds 180
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/chamber_reflection_sign.py
