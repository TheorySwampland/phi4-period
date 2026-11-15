# Alternating exposure reaches a one-saturated insertion

Research date: 2026-11-15. The two-stage marked search leaves the previously completed one-auxiliary component and reaches 510 new ten-vertex weighted graphs. Its first escape has a direct one-saturated star insertion description. No new nine-vertex core or \(31/35\) certificate has been found. The higher reduction closure remains incomplete; no further stage or insertion was added.

## Concrete lower graph

The first escaped state is index 13627 in the retained source-array convention. It is weighted-isomorphic to the graph obtained directly from the initial \(K_{31,3}(a,b,c)\) as follows, with \(r=a+b+c\).

Select a triangle on vertices \(\{2,4,7\}\):

\[
\beta_{24}=b+c,\qquad
\beta_{27}=b,\qquad
\beta_{47}=2a+c.
\]

The old exponents are \(r,b,0\), so the residuals are

\[
a,\qquad0,\qquad-2a-c.
\]

Only edge \(27\) is saturated. In particular, the absent pair \(47\) becomes a numerator edge. Insert a new center 3 with spokes

\[
\omega_{32}=2b+c,\qquad
\omega_{34}=2r-b,\qquad
\omega_{37}=r+a.
\]

The exact period factor is

\[
F_b=
\frac{\Gamma(b)\Gamma(b+c)\Gamma(2a+c)}
{\Gamma(2b+c)\Gamma(r+a)\Gamma(2r-b)}.
\tag{1}
\]

All selected triangle and star arguments are strictly positive on \(a,b,c>0\). The [signed insertion theorem](signed-period-move.md) therefore makes this a direct convergent period identity.

The [one-saturated witness](new-lower-insertion.md) gives the explicit weighted isomorphism. In the escaped state, contract vertex 7, whose neighbors are \(3,6,11\). The resulting graph maps to the initial core by

\[
\begin{array}{c|rrrrrrrrr}
\text{contracted label}&1&2&3&5&6&8&9&10&11\\
\hline
\text{initial-core label}&6&1&4&9&2&8&5&10&7.
\end{array}
\]

Extending this map by \(7\mapsto3\) identifies the escaped state with the direct insertion above. Its gamma potential cancels exactly upon contraction. The [compact witness](new-lower-insertion-witness.json) records all edge forms and the reconstruction, while [the first escape chain](alternating-star-first-lower.json) retains the eight-step route that discovered it.

Thus the concrete new result is an explicit insertion class omitted by the earlier two-saturated restriction. Future work can start from this direct seed instead of replaying the two-auxiliary history.

## Two marked stages

The [search script](alternating_star_exposure.py) starts from the 38 marked insertion graphs retained by [the preceding targeted experiment](two-star-targeted.md). It keeps the old blocked center and the new inserted center as distinct vertex colors.

1. The first signed twist must contain exactly one marked center in its separator.
2. The second signed twist must contain the other center; it may also contain the first.

Boundary restrictions are applied before output deduplication. The first exposed role remains in the marked state key until the second stage has finished. This avoids identifying states that permit different continuations.

Contractions are attempted before the second exposure. Subsequent reduction allows safe reflections and contractions at eleven vertices, and signed twists after reduction to ten or fewer vertices. No further insertion or unrestricted eleven-vertex twist queue is allowed. The already completed 5,750-state reduction set is treated as closed and is not re-expanded.

The first concrete escape uses the old-center-first branch, followed by a new-center-only twist. Its separators are \((1,7,4,6)\) and then \((3,6,4,11)\), for marked roles \((1,11)\).

The [profile relocation normal form](star-profile-relocation.md) explains the first stage when the new center is omitted: it descends to a lower twist and relocates the same positive star profile, preserving its gamma factor and lower gamma-potential slice. Saturation is not preserved. The later exposure of the new center is therefore a substantive extra operation.

## Retained result

| Quantity | First bounded run | Single continuation |
| --- | --- | --- |
| Cumulative new state records | 15,000 | 40,001 |
| Cumulative processed jobs | 9,759 | 28,485 |
| New ten-vertex graphs | 255 | 510 |
| New nine-vertex graphs | 0 | 0 |
| Remaining jobs | 5,241 | 11,516 |
| Elapsed computation | 14.11 seconds | 29.26 additional seconds |

The first appearance of new ten-vertex graphs justified the one bounded continuation. It resumed the retained queue and did not repeat the exposure stages. The cumulative computation is 43.37 seconds.

The final data contain 39,783 distinct new weighted graphs; the larger record count retains marked-role contexts separately. All 510 new lower-vertex states have been processed under the stated reduction moves. They form two gamma-potential groups of 255 states each, with factors \(F_b\) from (1) and

\[
F_c=
\frac{\Gamma(c)\Gamma(b+c)\Gamma(2a+b)}
{\Gamma(b+2c)\Gamma(r+a)\Gamma(2r-c)}.
\]

The second profile is obtained by interchanging \(b,c\) in the first. The direct insertion witness was extracted for one state in the first group; no claim is made that every state has that same immediate contraction description.

The lower closure is complete for contractions, safe reflections, and signed twists. All 11,516 pending jobs concern eleven-vertex reductions. There is no target hit and no gamma-potential conflict. No extra exposure stage or further continuation was launched.

The [summary](alternating-star-exposure-summary.json) records the queue dimensions and the two gamma groups. The [initial archive](alternating-star-exposure.json.gz) and [continued archive](alternating-star-exposure-40000.json.gz) preserve parents, gamma potentials, ordered roles, queue priorities, source digests, and exact stopping conditions.

## Scope

This is a genuine escape from the earlier restricted lower component, not a proof of the exceptional identity. Only fixed or parameter-permuted targets with empty gamma potential can be accepted, in accordance with [core gamma domain restriction](core-gamma-domain.md). None has appeared.

The higher reduction frontier is unfinished. More exposure stages, additional insertions from the new lower graphs, and other initial marked placements lie outside this bounded experiment. The [local two-star relations](two-star-local.md) justify some commutations but do not collapse alternating exposure globally.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/alternating_star_exposure.py --limit 15000 --seconds 150
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/alternating_star_exposure.py --resume research/martin-sequence-completeness/work/alternating-star-exposure.json.gz --limit 40000 --seconds 120
