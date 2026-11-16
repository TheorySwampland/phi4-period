# Central projection and parameter transport of the dual frontier

**Subsequent target status.** The [common-good-corner obstruction](independent-transition-good-martin.md) now excludes all 4,032 standard double-core and 25,920 triple-core complementary homogeneous Gamma-multiplied pointwise identities, including nonconstant multipliers, under its stated counter and analytic premises. The [finite real-chain extension](corner-mixture-gamma-rigidity.md) applies under its ordinary convergence hypotheses. The saved queue remains historical weighted-identity data; it need not be exhausted for those excluded endpoints.

Research date: 2026-11-15. The saved output-10 frontier contains many repeated central graphs, but these repeats do not justify merging arbitrary symbolic states. The concrete reduction found here is a proved two-element symmetry of both the source graph and its gamma counter. It reduces the pending search by roughly one quarter. No infinite-order parameter transport has been found, and no finite-component claim follows from the bounded central weights.

## Source and diagnostic

The source is the retained [10,001-state extension](double-transition-duality-extension.json.gz), with coordinates \((r,a,b,d,e)\) and central point \(q_0=(3,1,1,1,1)\). Its generic support retains every nonzero linear form, including an edge form that evaluates to zero at \(q_0\).

| Diagnostic | Result |
| --- | --- |
| Symbolic graph classes, ignoring gamma counters | 10,001 |
| Central weighted graphs, retaining generic zero edges | 5,770 |
| Central weighted graphs after deleting zero-weight edges | 5,015 |
| Edge-form rank | 5 for every state |
| Largest central repeat class | 12 states |
| Largest absolute form coefficient | 3 |
| Recorded path depth | at most 4 |
| Central edge-weight range | \([-7,5]\) |

Thus the saved states do not contain a rank-deficient branch that can already be pruned. Coefficient growth is still small at the observed depths. These observations do not bound future symbolic coefficients.

The [exact summary](double-transition-transport-summary.json) and [central class record](double-transition-central-class.json.gz) distinguish the two central projections. In particular, the original output-10 anchor has no other representative in its own central class within these 10,001 states.

## Why central finiteness is insufficient

At the fixed point, the completed weighted degree is \(12\). Strict convergence of every nontrivial cut implies, for every distinct vertex pair,

\[
24-2w_{uv}>12.
\]

The central weights are integers, so \(w_{uv}\leq5\). Summing the remaining incident weights gives

\[
w_{uv}\geq12-5(n-2)\geq-28
\qquad(n\leq10).
\]

Consequently only finitely many central integer-weighted graphs occur at this vertex cap, including the finite choices of generic support flags for zero central edges.

However, a form can grow in directions annihilating \(q_0\) without changing its central value. For a fixed support with unsigned incidence matrix \(B\), the difference between two exponent matrices with the same central graph and regular degree satisfies

\[
B\Delta=0,\qquad \Delta q_0=0.
\]

The space of such differences has dimension \(4(m-\operatorname{rank}B)\). The [transport structure note](central-transport-structure.md) gives the full argument and an exact repeat-word criterion. A full-rank aligned repeat \(C'=CT\) forces \(Tq_0=q_0\) and preservation of \(r\). If a reversible move word realizes an infinite-order \(T\), and the relevant form lattice is preserved, iteration gives an infinite symbolic orbit while leaving every central positivity test unchanged.

For a rational \(5\times5\) matrix, \(T^{120}\ne I\) is a finite exact certificate of infinite order. Conversely, observing only finite-order generators does not prove that their generated group is finite: products must also be controlled. No such infinite-order witness is asserted here.

## Sampled exact transport

For one hundred comparisons drawn from repeated ten-vertex central classes, the diagnostic seeks a matrix \(T\) satisfying every edge-form equation under a central weighted-graph isomorphism. It tests up to one hundred central vertex maps per pair. Sixteen comparisons admit an exact transport; the other eighty-four supply no transport within that mapping cap.

Every successful transport is

\[
\tau(r,a,b,d,e)=(r,a,r-a-b,e,d),
\]

equivalently

\[
(a,b,c;\ d,e,f)\longmapsto(a,c,b;\ e,d,f).
\]

Its matrix is

\[
T=
\begin{pmatrix}
1&0&0&0&0\\
0&1&0&0&0\\
1&-1&-1&0&0\\
0&0&0&0&1\\
0&0&0&1&0
\end{pmatrix},
\qquad T^2=I.
\]

All sixteen also transport the gamma counter exactly. The [transport record](double-transition-transport.json) retains each pair of state indices, vertex map, matrix, and all-edge verification. This is a sampled diagnostic, not a classification of all central repeats or of future transports.

## Proved source symmetry

The same \(\tau\) is an exact symmetry of the initial output-10 graph, up to the vertex permutation

\[
(0\ 3)(1\ 6)(4\ 5).
\]

Its initial period-gamma counter is

\[
\frac{\Gamma(d)\Gamma(e)\Gamma(f)}
{\Gamma(2r-d)\Gamma(2r-e)\Gamma(r+d+e)},
\]

which is also fixed by \(\tau\). Thus the original two-transition core period is invariant under \(\tau\), and a state can be identified with its \(\tau\)-transform provided its entire gamma counter is transformed as well.

The signed twists, safe reflections, and positive contractions used here are equivariant under this substitution. The central point is fixed, so the local positivity tests are preserved. All target frames are closed under \(\tau\). These facts justify a two-element quotient of the search, independently of the merely central graph projection.

The [frame quotient certificate](double-transition-frame-quotient-summary.json) gives the source vertex map and exact substitutions. On the 10,001 saved states:

* The proved two-element quotient gives 7,241 graph/counter classes.
* There are 2,760 paired classes and 4,481 singleton classes in the saved subset.
* Applying all 72 block/triple frames gives exactly the same 7,241 classes; it yields no further observed reduction.

The full frame group has a separate scope justification in [the gamma-charge diagnostic](gamma-charge-diagnostic.md): within literal Barnes-counter matching, complement pairing and the block sums force the wreath-product group \(S_3\wr S_2\). More general gamma functional equations or residue-changing transformations remain outside that statement. The continuation uses only the smaller source symmetry just proved.

## Resumable continuation

One continuation resumed the saved queue and its partially expanded state. It did not restart the old orbit. The two-element quotient reduces the 8,945 pending expansions to 6,457 representative expansions. Existing parent and state indices are retained.

The continuation also checks any contraction that might lower edge-form rank. Twists and reflections preserve the inherited span, and contractions cannot increase it. Since every target has rank five, a rank-deficient contraction branch can be discarded in this no-insertion class. No such branch arose in the run.

The authorized search stopped at its 120-second limit, below the cap of 100,000 total stored states:

| Quantity | Result |
| --- | --- |
| Stored states, including the unchanged old records | 75,591 |
| Symmetry classes | 72,831 |
| New states | 65,590 |
| Additional fully expanded classes | 9,582 |
| Remaining queue | 62,464 representatives |
| Separately retained partial expansion | state 13,126 |
| Eight-vertex states | 1, already known |
| Nine-vertex states | 874 |
| Ten-vertex states | 74,716 |
| Target or new rank-five lower graph | none |

The full recorded elapsed time is 121.23 seconds, including final bookkeeping after the search limit. The generated moves comprise 256,202 twists, 20,974 reflections, and 10,247 contractions, including returns to already seen classes. The [new-state growth record](double-transition-resume-growth.json) reaches depth five and still has maximum absolute coefficient three and central edge range \([-7,5]\).

This remains an incomplete frontier. There is no infinite-order transport certificate and no proof that this component is finite. The old 2,760 frame-duplicate records remain in the artifact to preserve provenance; later additions use the symmetry quotient. The queue and the partial expansion are stored separately, together with completed-state indices, so a continuation does not need to restart earlier work. No process remains running.

## Artifact

The diagnostic [script](double_transition_transport.py) reads stored states only:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_transport.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_transport.py --transports --pairs 100
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_transport.py --frames

The continuation [script](double_transition_resume.py), [compressed frontier](double-transition-resume.json.gz), and [summary](double-transition-resume-summary.json) retain the exact symbolic calculation:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_resume.py --source <saved-frontier.json.gz> --output <new-frontier.json.gz> --seconds 120 --limit 100000

The source argument can select the saved continuation rather than the original ten-thousand-state file. A distinct output path preserves that source. Any future run must choose a new bound appropriate to that source; the command above is the interface, not a request to restart or extend the completed batch.
