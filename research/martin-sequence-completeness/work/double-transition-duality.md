# Static planar duality on two-transition states

**Subsequent target status.** The [common-good-corner obstruction](independent-transition-good-martin.md) now excludes all 4,032 standard double-core and 25,920 triple-core complementary homogeneous Gamma-multiplied pointwise identities, including nonconstant multipliers, under its stated counter and analytic premises. The [finite real-chain extension](corner-mixture-gamma-rigidity.md) applies under its ordinary convergence hypotheses. The duality identities and exact states below remain valid; further expansion toward those excluded endpoints is unnecessary.

Research date: 2026-11-15. The static scan finds applicable compressed weighted planar duals that were absent from the earlier one-transition anchor scan. It produces one new nonnegative ten-vertex state and a new signed eight-vertex state with gamma factor one. It gives no direct \(31/35\) target. A subsequent, separately bounded no-insertion continuation from the signed eight-vertex state exhausts in two states.

## Scan domain

The source is the completed [3,593-state double-transition closure](double-transition-star-initial.json.gz). Its coordinates are

\[
(r,a,b,d,e),\qquad c=r-a-b,\quad f=r-d-e.
\]

The fixed interior point is

\[
(r,a,b,d,e)=(3,1,1,1,1).
\]

For each stored graph and each deleted vertex, the scan requires a connected planar decompletion \(H\) whose surviving edge exponents satisfy \(0<\alpha_e<2r\) at this point. It uses one planar embedding returned by NetworkX. For that embedding, it forms the edge-labelled dual with

\[
\beta_e=2r-\alpha_e
\]

and completes every dual vertex by the edge form

\[
\eta_v=4r-\sum_{e\ni v}\beta_e.
\]

Parallel dual edges are aggregated in the completed graph, while their individual gamma arguments are retained. Completion edges may be negative. These are the hypotheses and normalization of [compressed weighted planar duality](weighted-planar-duality.md).

The existing state potential records factorial arguments with signed multiplicities. Reversing those signs gives the corresponding period-gamma counter: evaluation uses \(L!\) on the combinatorial side and \(\Gamma(L)\) on the period side, so these are formal counters rather than numerically reciprocal functions. The dual update in the factorial convention is

\[
\text{factorial counter}\ \longmapsto\
\text{factorial counter}+\sum_e[\beta_e]-\sum_e[\alpha_e].
\]

For signed completions this counter is period bookkeeping only; the scan assigns no Martin invariant to a signed graph. For globally nonnegative integral completions, the factorial identity also has the direct spanning-tree-coefficient proof described with the weighted duality theorem.

## Complete static result

All 3,593 source states and their 35,402 vertex deletions were scanned in 4.83 seconds. Every surviving exponent and its complement were strictly positive at the chosen point. There were 977 positive planar decompletions.

| Completed dual vertex count | Eligible decompletions |
| --- | --- |
| 8 | 3 |
| 9 | 16 |
| 10 | 39 |
| 11 | 353 |
| 12 | 444 |
| 13 | 114 |
| 14 | 8 |

The 58 eligible decompletions with at most ten dual vertices were constructed. The other 919 were recorded by count and representative provenance, but their completed duals were not constructed in this scan.

The constructed duals give 29 distinct graph/potential outputs: two on eight vertices, six on nine vertices, and twenty-one on ten vertices. Every output has exact weighted degree \(4r\). All 12,235 nontrivial cuts across these 29 outputs were checked exactly. Their cut margins are strictly positive at the fixed point and throughout the relative interior of the full positive product domain; the latter follows because each margin is nonnegative at all nine corners and nonzero.

All raw dual \(\beta_e\) forms are globally nonnegative on the product cone. Three completed outputs also have every completion edge globally nonnegative:

| Output index | Vertices | Relation to the old closure |
| --- | --- | --- |
| 4 | 9 | Existing state 45, with the same counter |
| 10 | 10 | New state |
| 11 | 8 | Existing state 12, with counter zero |

The other 26 completions already have a negative edge at the fixed interior point. They remain strictly cut-convergent signed period graphs. None of the 29 outputs is a target core, even if the gamma counter is ignored.

## New nonnegative anchor

Output 10 comes from source state 39, with original removed pair \(\{4,6\}\), by deleting vertex \(10\) before dualizing. Its factorial potential relative to that original source core is

\[
\frac{(2r-d)!\,(2r-e)!\,(r+d+e)!}{d!\,e!\,f!},
\qquad f=r-d-e.
\]

Its degree check and all 501 nontrivial cut checks pass. At the chosen point the smallest cut margin is \(2\), while the degree is \(12\). The complete weighted edge list and labelled primal-to-dual correspondence are stored in output 10 of the scan record. The bounded reduction extension from this anchor is recorded below.

## New signed anchor

Output 14 comes from source state 46, with original removed pair \(\{6,7\}\), by deleting vertex \(9\) before dualizing. It has eight vertices and total gamma counter zero relative to the original two-transition core. Its only negative edge at the fixed point is the completion edge \(47\), with form

\[
r-a-b-d-e=c+f-r.
\]

This form has value \(-1\) at the fixed point. Nevertheless, all 119 nontrivial completed cuts are strictly positive; their minimum margin there is \(6\). Thus the negative completion is a convergent numerator factor, not an untracked regularization.

The graph depends on the two blocks only through \(a+d\), \(b+e\), and \(c+f\). This reflects that the removed vertices \(6\) and \(7\) in \(P_{8,31}\) have the same four neighbors. Its full edge list and gamma cancellation are retained as output 14.

## No-insertion continuation

One additional search starts only from output 14 and allows:

* Signed compensated twists.
* Four-star reflections whose four old spokes and four complementary spokes are strictly positive at the fixed point.
* Three-star contractions whose old spokes and complementary triangle arguments are strictly positive there.

Residual graph edges may have either sign. Exact nonzero linear forms define support, even when a form happens to vanish at the fixed point. No insertion is allowed, and the vertex bound is eight. Gamma counters are retained exactly. The 117 target frames include all permitted within-block permutations and block exchanges.

This closure exhausts in 0.056 seconds with two eight-vertex states and seventeen generated signed twists. There is no target, no contraction, and no nontrivial reflection. Neither state has a support-degree-three vertex. Every eligible support-degree-four star has zero reflection shift. Consequently those local generators add nothing beyond the two-state twist component.

This is an exact exclusion for this no-insertion continuation at the fixed parameter point. The following independent span argument extends the obstruction to all lengths within the inherited-form move class.

## Parameter-span obstruction

Every edge form of signed anchor 14 belongs to

\[
W=\operatorname{span}_{\mathbb Q}\{r,\ a+d,\ b+e\}.
\]

The three displayed forms actually occur on edges \(01\), \(46\), and \(24\), so the rank is exactly three. Its fixed-\(r\) kernel is generated by

\[
(\delta a,\delta b,\delta d,\delta e)=(1,0,-1,0),\qquad(0,1,0,-1).
\]

For the four target independent-pair representatives \(\{1,6\}\), \(\{1,10\}\), \(\{2,4\}\), and \(\{2,7\}\), the edge forms have rank five in \((r,a,b,d,e)\). The [explicit rank certificate](double-transition-rank-certificate.json) gives corresponding \(5\times5\) minors with determinants \(1,2,4,-1\). Hence every target has fixed-\(r\) rank four. The 72 block/triple parameter maps per template are invertible and preserve rank; the 288 labelled choices reduce to 117 stored weighted-isomorphism classes.

Whole-triangle insertion cannot increase the edge-form span: its three selected forms already lie in \(W\), and the new spokes are \(2r\) minus those forms. Compensated twists, four-star reflections, and star contractions likewise use only rational linear combinations of existing forms and \(r\). Compressed duality uses \(2r-\alpha\) and the completion form \(4r-\sum\beta\), so it has the same property. Since \(r\in W\), every such inherited-form chain starting from anchor 14 remains in a parameter subspace of rank at most three.

Consequently **no inherited-form chain of any length can reach any of the target frames from anchor 14**, even if signs, vertex count, and intermediate parameter chambers are unrestricted. This is a syntactic obstruction to the indicated graph transformations. An arbitrary partial-profile insertion can introduce forms not in the old span; such an insertion is outside the invariant. The argument alone also does not rule out a period identity obtained after further parameter integration.

Because this argument excluded the proposed whole-triangle insertion branch at every length, no graph search for that branch was run.

## Ten-vertex reduction frontier

One final bounded extension starts from output 10, retaining its exact nonzero gamma counter relative to the original two-transition core. It allows signed compensated twists, safe four-star reflections, and positive three-star contractions, with no insertion and at most ten vertices. Local gamma arguments are required to be strictly positive at \((3,1,1,1,1)\); residual edges may have either sign. Exact nonzero forms define support throughout.

The combined extension budget was sixty seconds and ten thousand new states. The rank calculation replaced the signed-anchor branch, leaving the graph budget for output 10. The run stopped at exactly the new-state cap after 6.94 seconds:

| Quantity | Result |
| --- | --- |
| Total states including the anchor | 10,001 |
| New states | 10,000 |
| Fully expanded states | 1,056 |
| Queued states | 8,944 |
| Additional partially expanded state | index 1,056 |
| Ten-vertex states | 9,850 |
| Nine-vertex states | 150 |
| Eight-vertex states | 1, already known |
| Target encountered | none |
| New lower graph encountered | none |

The generated moves comprise 24,196 twists, 4,005 reflections, and 717 contractions, including moves returning to known states. “New lower graph” was tested modulo weighted isomorphism and all 72 parameter frames against the saved lower source states and dual outputs. The single eight-vertex graph therefore did not trigger the early-stop condition.

This is an incomplete retained frontier, not an exclusion of the ten-vertex reduction class. The queue and the separately identified partially expanded state must both be considered on any later continuation. No process remains running, and no further orbit work was performed beyond the stated bound.

## Artifact

The [static scan script](double_transition_duality.py) reads the saved closure without replaying its orbit. Its [compressed record](double-transition-duality.json.gz) retains every constructed dual's labelled faces, raw edge correspondence, completion forms, counter, and cut check. The [summary](double-transition-duality-summary.json) includes the 29 output overviews and the source hash.

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_duality.py --seconds 60

The [signed continuation script](double_transition_signed.py) and [complete two-state record](double-transition-signed-anchor14.json.gz) retain the subsequent closure. Its [summary](double-transition-signed-anchor14-summary.json) records the exhausted queue.

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_signed.py --seconds 60 --limit 5000

The [separate final-extension script](double_transition_extension.py) retains the rank certificate and bounded output-10 search. Its [compressed frontier](double-transition-duality-extension.json.gz) includes all exact states and parent moves; the [summary](double-transition-duality-extension-summary.json) records the state cap, queue count, and partial expansion. The small rank certificate can be reproduced without any graph search:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_extension.py --rank-only

The bounded graph run is:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_extension.py --seconds 60 --limit 10000

One embedding per decompletion is an exploratory restriction. The scan does not classify all dual supports obtainable from different planar embeddings, and its size cap deliberately leaves the 919 larger eligible completions unexplored.
