# Common-good-corner obstruction to complementary Gamma identities

Research date: 2026-11-15. **Every standard double- and triple-transition endpoint case for \(P_{8,31}/P_{8,35}\) has unequal Martin invariants at a common good unit corner.** There are no survivors among 4,032 double cases or 25,920 triple cases. Under the complementary-counter and analytic premises of the corner-scaling corollary, this excludes pointwise homogeneous Gamma-multiplied identities for these endpoint families even when the Gamma multiplier is nonconstant.

The original period equality, the one-transition target, noncomplementary prefactors, additive identities, and relations that hold only after parameter integration remain outside this conclusion.

## Corner invariant

Use the proposed [corner-scaling corollary without physical constancy](corner-mixture-gamma-rigidity.md#corner-scaling-without-physical-constancy). Its premises include the common good colored corners, strict positive mixtures, the homogeneous complementary Gamma counter and size charge, and the stated transfer, interpolation, and saddle conclusions.

After fractional-argument elimination, each selected unit corner has

\[
\frac{A_1(e_i)}{A_2(e_i)}
=\prod_L\Gamma(1+L(e_i))^{E_L},
\qquad L(e_i)\in\{0,1,2\}.
\]

Complementarity cancels the total exponent at coefficient one. The size charge gives

\[
\sum_{L(e_i)=2}E_L=n_1-n_2.
\]

Since \(\Gamma(1)=\Gamma(2)=1\) and \(\Gamma(3)=2\), and \(A_\nu(e_i)=2M(G_{\nu,i})\),

\[
\frac{M(G_{1,i})}{M(G_{2,i})}=2^{n_1-n_2}.
\]

Here \(n_\nu\) is the completed corner-graph vertex count. Both endpoints have eight vertices in a double-core comparison and seven in a triple-core comparison. Thus every selected common good corner must have equal Martin values.

Unlike the earlier gamma-one cone-to-boundary lemma, this argument only compares good corners, where both coefficients are positive. It imposes no physical constancy on the Gamma multiplier and uses no boundary period value.

## Double-transition consequence without a new count

The [existing eighteen double-corner matrices](double-transition-corner-martin.md) disagree in every standard frame. Their total sums are all 624. Every target corner is good; the only bad source corner is \((a,d)\) for removed pair \(\{3,4\}\), with Martin value zero.

For a source with all corners good, any matrix mismatch is already on common good support. In the exceptional source case, if the eight good values agreed, equal total sums would force agreement at the ninth corner too. Its zero source value and positive target value make this impossible.

In fact the uniform eight-color support excluding \((a,d)\) contains a mismatch in every case: a difference supported only on that one cell would contradict the equal matrix totals. The previously proved [common-corner geometry](double-transition-good-corner.md) supplies a full-rank strictly convergent positive mixture on precisely that support.

The new restricted-support comparison reuses the existing values and records an explicit positive-positive mismatch for all 4,032 cases. It makes no new double-corner Martin count.

## Authorized triple unit-corner count

The triple calculation uses the twelve templates and frame maps from [the triple-corner geometry](triple-transition-good-corner.md). There are ten source templates, two target templates, and 1,296 relative frames.

Each unit corner is a four-regular completed graph on seven vertices. Delete the smallest retained vertex. The decompletion has six vertices and ten labelled edges; parallel copies remain separately labelled.

The Martin invariant is the number of unordered partitions into two five-edge spanning trees. The implementation examines the \(\binom94=126\) splits whose first part contains labelled edge zero. Each unordered complementary pair occurs exactly once. Union-find rejects any cyclic subset, including a pair of distinct parallel edges; five acyclic edges on six vertices form a spanning tree. The ordered count is twice the reported value.

Only the \(12\cdot27=324\) triple unit-corner values are newly computed. No original ten-vertex graph prefix and no higher corner index is evaluated.

For every relative frame, the comparison is restricted to cells where **both** corner values are positive, equivalently both completed corners are four-edge-connected. Every one of the 25,920 cases has a mismatch on this common good support.

For example, with the identity frame, source triple \(\{1,6,7\}\) and target triple \(\{1,6,8\}\) have at the common good cell \((0,0,1)\), meaning \((a_1,a_2,b_3)\),

\[
M_{\rm source}=24,\qquad M_{\rm target}=16.
\]

The record contains the corresponding labelled decompletions and ordered counts \(48\) and \(32\). This is one illustrative witness; the full finite comparison covers every frame.

## Complete result

| Independent transitions | Source templates | Target templates | Frames | Cases eliminated on common good support | Survivors |
| --- | --- | --- | --- | --- | --- |
| 2 | 14 | 4 | 72 | 4,032 | 0 |
| 3 | 10 | 2 | 1,296 | 25,920 | 0 |

The complete record groups the double eliminations into 1,638 distinct compared value arrays and the triple eliminations into 12,960. Each class includes its common-good mask and an explicit corner where both Martin values are positive and unequal. Every individual case references its class. Both survivor lists are empty.

The [double](double-transition-good-corner.md) and [triple](triple-transition-good-corner.md) geometry records establish full-rank common-good supports and strictly convergent positive mixtures in all these cases. Therefore the corner-scaling corollary applies to every tested frame under its stated counter and analytic hypotheses. The two shared independent-transition counts are exhausted: \(P_{8,35}\) has no independent set of size four.

This closes the standard \(p=2,3\) complementary homogeneous Gamma pointwise endpoint targets, including a nonconstant multiplier. It is stronger than merely excluding gamma-one or physically constant factors. It does not assert that an arbitrary prefactor has the complementary structure or satisfies the transfer premises.

## Artifact

The [script](independent_transition_good_martin.py) reads the previous double-corner counts and computes only the authorized triple unit corners:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/independent_transition_good_martin.py

The [complete record](independent-transition-good-martin.json.gz) retains every newly counted labelled decomposition, all frame maps, every comparison, and all mismatch witnesses. The [summary](independent-transition-good-martin-summary.json) includes the twelve triple value arrays, all endpoint-pair counts, and the empty survivor lists. The combined counting and restricted-support comparison took about 0.133 seconds, below the single 60-second bound.

No further index, graph family, or orbit was tested after obtaining the terminal result.
