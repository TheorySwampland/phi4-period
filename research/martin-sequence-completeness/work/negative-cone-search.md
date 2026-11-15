# Fresh negative-parameter core search

Research date: 2026-11-15. This is a fresh signed-period search in a larger convergence domain of the initial transition cores. The previous positive-parameter paths are not reused. The ten-vertex run exhausts 2,189 states without reaching the target or producing another nine-vertex core.

## Initial convergence domain

For fixed \(r=k>0\), the initial-core cut argument in [chamber continuation](chamber-continuation.md) requires only

\[
\Re(a+b)>0,\qquad
\Re(a+c)>0,\qquad
\Re(b+c)>0,
\qquad a+b+c=k.
\]

Indeed, its worst cut margin is \(2(k-t)\), for \(t\in\{a,b,c\}\); the other cut cases have weight at least \(6k\). Individual transition parameters need not all be positive.

This connected convex tube contains the positive Barnes tube. A fixed-target core identity with multiplier one, proved on an open subset of this larger tube, would analytically continue to the positive tube before applying Barnes reconstruction. No Barnes contour needs to cross a gamma pole.

The fresh cone used here is

\[
a=-x,\qquad b=x+y,\qquad c=x+z,\qquad x,y,z>0.
\]

Then

\[
a+b=y>0,\quad a+c=z>0,\quad b+c=2x+y+z>0,\quad r=x+y+z.
\]

The coefficient transformation is

\[
(A,B,C)\longmapsto(-A+B+C,\ B,\ C).
\]

Thus the regular degree and half-degree remain \((4,4,4)\) and \((2,2,2)\) in the new coordinates. The physical dimension is positive, \(D=4r\); only one original transition parameter is negative.

## Fresh search

The [script](negative_cone_period.py) starts from the transformed \(K_{31,3}\) with gamma potential zero. Its target is the identically transformed \(K_{35,1}\). It uses:

* Signed compensated twists.
* Two-saturated positive-star insertions, including whole-triangle insertions.
* Four-star reflections with all old and complemented spokes positive throughout \(x,y,z>0\).
* Cancellation-safe positive-star contractions.

Background exponents may be signed. Every local gamma argument is a nonzero coefficientwise nonnegative form in \(x,y,z\). These are convergent period identities, justified by [signed period move](signed-period-move.md); no Martin invariant is assigned to signed intermediate graphs.

The source and target were constructed directly from their original graph records and the displayed transformation. No path or gamma domain from the earlier 2,604-state positive-original-parameter component was imported.

## Result

| Quantity | Exact result |
| --- | --- |
| Maximum stored vertices | 10 |
| Stored states | 2,189 |
| Processed states | 2,189 |
| Remaining queue | 0 |
| Nine-vertex states | 1 |
| Gamma conflicts | 0 |
| Target hit | None |
| Runtime | 13.51 seconds |

The run records 44,378 signed twists, 28 two-saturated/whole insertions, 6,216 safe reflections, and 1,020 contractions. The [complete archive](negative-cone-period-10.json.gz) retains the fresh parameter transformation, initial gamma zero, cut-domain justification, every parent move, every gamma potential, and all graph states.

The sole nine-vertex state is the transformed initial core. It retains 21 generic support edges, whereas the transformed target has 20. Therefore that lone state cannot equal an invertibly reparameterized target either. This is a consequence of the recorded reduced-state slice and support counts, not an additional Barnes-target search.

The proposed eleven-vertex follow-up was conditional on finding a new reduced nine-vertex core. That condition was not met, so no larger run was launched.

The search completed and saved its full exhausted result. Its final stdout formatter then raised an error after serialization; that cosmetic formatter was corrected, and the terminal result was read directly from the complete archive rather than rerunning the search.

This negative result concerns the stated local move class and ten-vertex bound. It does not exclude other parameter domains, other insertion selections, more auxiliary vertices, or a different analytic identity. No endpoint identity or new Martin equality is claimed.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/negative_cone_period.py --max-vertices 10 --limit 20000 --seconds 90
