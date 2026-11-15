# Four-star reflection and local transition symmetry

Research date: 2026-11-15. This note gives an exact local Martin identity, its complete classification within a specified transition-permutation class, and a structural criterion for the first useful twist after star insertion. The arguments are exploratory and await independent review; novelty has not been established. They do not classify all local identities or resolve the general completeness conjecture.

## Reflection identity

Let \(G\) be a loopless \(2k\)-regular graph. Let \(v\) have four distinct neighbors \(1,2,3,4\), with spoke multiplicities \(w_1,w_2,w_3,w_4\) satisfying

\[
\sum_{i=1}^4w_i=2k,\qquad 0\leq w_i\leq k.
\]

Zero spokes can be included formally; when the support has four neighbors, all four are positive. Write \(e_{ij}\) for the multiplicity between neighbors \(i,j\), and put

\[
\delta=k-w_1-w_2=w_3+w_4-k.
\]

Define \(R_{12|34}G\) by changing the four spokes to

\[
(w'_1,w'_2,w'_3,w'_4)
=(k-w_2,\ k-w_1,\ k-w_4,\ k-w_3),
\tag{1}
\]

and changing only two background bundles:

\[
e'_{12}=e_{12}-\delta,\qquad e'_{34}=e_{34}+\delta.
\tag{2}
\]

Assume the new background multiplicities are nonnegative. The graph remains \(2k\)-regular, and

\[
M(R_{12|34}G)
=
\frac{\prod_{i=1}^4(k-w_i)!}{\prod_{i=1}^4w_i!}\,M(G).
\tag{3}
\]

The operation is an involution. Its new \(\delta\) is \(-\delta\), the spoke and background changes reverse, and the factorial factor becomes its reciprocal. If \(\delta=0\), the operation is the identity.

**Proof by transition bijection.** Expand the source Martin recursion at \(v\), discarding self-loop terms. A loopless transition is a nonnegative symmetric array \(D=(d_{ij})_{i<j}\) with row sums \(w_i\). Its multiplicity is

\[
N_w(D)=\frac{\prod_iw_i!}{\prod_{i<j}d_{ij}!}.
\]

The degree equations imply

\[
d_{34}-d_{12}
=\frac{w_3+w_4-w_1-w_2}{2}
=\delta.
\]

Swap \(d_{12}\) and \(d_{34}\), and keep the other four entries unchanged. The new row sums are precisely (1). This is a bijection between the old and new nonnegative transition arrays. After eliminating \(v\), the two resulting graphs are literally equal: for example

\[
(e_{12}-\delta)+d_{34}=e_{12}+d_{12},
\]

and the same cancellation holds on edge \(34\). The denominator of \(N_w(D)\) is unchanged by the swap. Its numerator changes by the constant factor in (3). Summing proves the identity. ∎

This proof permits a symbolic \(\delta\) whose sign varies with the parameters; only the old and new multiplicities need to be nonnegative on the stated domain. It does not require a case split by the sign of \(\delta\).

One triangle–star insertion followed by contraction of the old vertex gives the same identity. For \(\delta\geq0\), select the bundles \(v1,v2,12\) with weights \(w_1,w_2,\delta\), whose sum is \(k\). Insert the unique star and then contract \(v\). For \(\delta<0\), use \(v3,v4,34\) instead. This realization explains why the compressed move can cross a search bound that forbids adding a further auxiliary vertex.

## Local group

There are three opposite pairs of transition coordinates:

\[
(d_{12},d_{34}),\qquad
(d_{13},d_{24}),\qquad
(d_{14},d_{23}).
\]

Swapping any subset gives eight transformations. The swaps commute on transition arrays, although their graph realizations must still respect nonnegativity.

* A single swap is the reflection above, after relabeling.
* Two distinct swaps give a compensated twist at the singleton side \(\{v\}\), with factorial factor one.
* All three swaps give the central complement

    \[
    w'_i=k-w_i,\qquad
    e'_{ij}=e_{ij}+w_i+w_j-k,
    \tag{4}
    \]

    with the factorial factor in (3).

For the second assertion, compose the swaps on \(12|34\) and \(13|24\). The resulting spokes are permuted by \((14)(23)\). The four background changes are

\[
\Delta e_{12}=w_1+w_2-k=-\Delta e_{34},
\quad
\Delta e_{13}=w_1+w_3-k=-\Delta e_{24},
\]

which are exactly the compensated singleton twist for that double transposition. Equation (4) follows because the opposite transition entry satisfies

\[
d_{ij}-d_{\{1,2,3,4\}\setminus\{i,j\}}=w_i+w_j-k.
\]

Thus the eight-element group is \((\mathbb Z/2)^3\). Relative to singleton twists, reflection supplies one additional local symmetry. All three single reflections should still be considered in a nonnegative search: a factorization through a chosen alternative reflection can require an invalid intermediate graph.

The [direct period note](star-triangle-period.md) explains the analytic counterpart. A four-star Symanzik representation has the same row constraints on its Mellin variables. Swapping the corresponding opposite variables preserves the product of gamma factors, while the external edge shifts cancel. The period normalization factor is the gamma analogue \(\prod_i\Gamma(w_i)/\Gamma(k-w_i)\), on a convergent domain. This analytic interpretation is separate from the factorial proof above.

## Classification of row-sum permutations

The following classification concerns a specific algebraic class: a permutation of loopless transition coordinates, uniform in the spoke degrees, that makes the new row sums depend only on the original row sums. It allows neither linear combinations of transition terms nor general changes of summation variables.

For a star with \(m\geq4\) possible neighbors, let \(A\) be the unsigned vertex-edge incidence matrix of \(K_m\). Its column for edge \(ij\) is \(e_i+e_j\). The transition vector \(d\) has degree vector \(w=Ad\).

Let \(P\) permute the \(\binom m2\) transition coordinates. New row sums depend only on \(w\) exactly when

\[
P(\ker A)=\ker A.
\tag{5}
\]

Since \(A\) has full row rank, (5) gives an invertible linear map \(L\) on degree vectors with \(AP=LA\). Therefore \(L\) permutes the column vectors \(e_i+e_j\), and is an affine automorphism of their convex hull

\[
\Delta(2,m)=\{x\in[0,1]^m:\ \sum_ix_i=2\}.
\]

For \(m\geq5\), the facets \(x_i=1\) have \(m-1\) vertices, whereas the facets \(x_i=0\) have \(\binom{m-1}{2}>m-1\) vertices. An automorphism must preserve the first facet family and permute it by some \(\sigma\in S_m\). The vertex \(e_i+e_j\) belongs to precisely the two facets \(x_i=1,x_j=1\); hence it must map to \(e_{\sigma(i)}+e_{\sigma(j)}\). Thus every such coordinate permutation comes from a neighbor permutation.

For \(m=4\), \(\Delta(2,4)\) is a three-dimensional octahedron. Its three pairs of opposite vertices are the three opposite edge pairs displayed above. Its automorphism group independently exchanges those pairs and permutes the three pairs, so its order is \(2^3\cdot3!=48\). Equivalently it is \(S_4\times\mathbb Z/2\), generated by neighbor permutations and the central edge-complement operation.

Consequently, four neighbors are exceptional: they admit a transition-coordinate permutation beyond neighbor relabeling. Higher support valence does not supply another such mechanism.

## Classification with fixed exterior

To obtain the stronger form used in (3), require that a fixed change of the background edges make the eliminated graph identical term by term. The difference \(Pd-d\) must then depend only on \(w=Ad\), or equivalently

\[
(P-I)\ker A=0.
\tag{6}
\]

For \(m=4\), the kernel consists of arrays with equal values on opposite edge pairs, whose three values sum to zero. As functions on this two-dimensional kernel, the three pair values are distinct. A coordinate permutation fixes the kernel pointwise exactly when it preserves each of those three pairs. Therefore (6) gives precisely the eight independent opposite-pair swaps already classified.

For \(m\geq5\), the preceding argument first reduces \(P\) to a neighbor permutation \(\sigma\). Every alternating four-cycle vector lies in \(\ker A\). If it is fixed, its support retains its four-vertex set, so \(\sigma\) preserves every four-element subset. For any vertex \(i\), the intersection of all four-element subsets containing \(i\) is \(\{i\}\); therefore \(\sigma(i)=i\). Thus \(P\) is the identity.

The four-star reflection and compensated singleton twists therefore exhaust the nontrivial **fixed-exterior, uniform transition-coordinate permutation** identities for support valence at least four. This is a classification of that explicit mechanism, not a completeness theorem for Martin or period identities. Nonpermutation transformations, summation identities, graph-dependent restrictions on parameters, and nonlocal relations remain outside it.

## First activation after star insertion

Suppose a three-neighbor star has been inserted into a regular graph, with auxiliary center \(o\). Contracting that star commutes with every balanced twist whose separator omits \(o\), and the factorial factor is unchanged.

To see this, realize the twist by an edge partition with balanced boundary degrees. The center \(o\) lies in one interior side. Its unique loopless contraction creates edges within the closure of that same side, preserves the boundary degrees, and preserves its three incident multiplicities up to permutation. Applying the boundary permutation before or after that contraction therefore gives the same graph. This also covers compensated twists, after allocating the required separator edges to the chosen side.

For a four-vertex-connected contracted core \(G\), a first twist that includes \(o\) in its separator must use a set

\[
\{o\}\cup S,\qquad |S|=3,
\]

such that deleting \(S\) from \(G\), and then deleting the triangle bundles removed in their entirety by the insertion, disconnects the support. This is an exact support criterion: after \(o\) is deleted, its spokes are gone and only those fully removed old edges differ from \(G\).

The criterion depends only on which old triangle bundles are saturated, not on the precise remaining positive weights. An insertion that keeps every old edge cannot immediately produce such a separator. A center-free twist may relocate the star, so absence of immediate activation alone does not justify discarding the insertion.

The [activation census](star-activation.json.gz) enumerates the coefficientwise nonnegative insertions on the four displayed first-transition cores, allowing a zero selected triangle bundle while retaining three nonzero star spokes. The parameter domain is the generic cone \(a,b,c>0\).

| Core | Valid placements | Placements with a center-containing separator | Triangle-weight multisets | Multisets with no active placement |
| --- | --- | --- | --- | --- |
| \(K_{30,3}\) | 137 | 102 | 10 | 5 |
| \(K_{36,1}\) | 132 | 106 | 7 | 2 |
| \(K_{31,3}\) | 117 | 88 | 10 | 5 |
| \(K_{35,1}\) | 110 | 90 | 7 | 2 |

Having such a separator is necessary for this kind of activation, not sufficient for a nontrivial valid weighted twist. The census does not evaluate any Martin terms. Its [script](star_activation.py) retains every saturated edge set and separator witness.

## Reflection search

The [reflection script](star_reflection.py) scans the saved \(62{,}820\)-state bidirectional core search, adds the new local reflections, and then closes new states under reflections, compensated twists, and star contractions. It never recomputes a Martin prefix. Each reflected state carries the exact factorial multiplier (3).

The first bounded run scans \(49{,}665\) saved states and produces \(10{,}000\) canonical weighted states new relative to that seed, with no meeting certificate and no conflicting factorial potential. This limit is reached before closing the newly generated states. Its [saved result](star-reflection-closure.json.gz) supports continuation without repeating the scanned portion.

The [180-second continuation](star-reflection-closure-50000.json.gz) finishes scanning all \(62{,}820\) seed states, produces \(31{,}281\) additional states, and processes \(13{,}967\) of those additional states before its time cap. There is no meeting certificate and no conflicting factorial potential; the remaining queue has \(17{,}314\) entries. These states are new relative to the stated seed, and may overlap the larger ordinary star–triangle orbit obtained separately by the root agent. No further overlap audit or search extension was performed. The result is a retained frontier, not an exhaustive exclusion of reflection chains.

A focused follow-up applies the same mechanism to the much smaller homogeneous completed-graph orbits for \(G_{31}^{[qr]}\) and \(G_{35}^{[qr]}\). Scalar weight tuples describe integer multiples of the free parameter \(r\), and the half-degree is \(2qr\). Thus any resulting certificate would hold on an infinite arithmetic progression and would suffice by [sparse-index rigidity](sequence-rigidity.md).

| Duplication factor \(q\) | Seed states | New states | New states processed | Remaining queue | Runtime |
| --- | --- | --- | --- | --- | --- |
| 2 | 477 | 298 | 298 | 0 | 3.90 seconds |
| 3 | 1,517 | 926 | 926 | 0 | 11.27 seconds |

Both runs scan their entire seed, then exhaust the generated states under reflection, compensated twist, and star contraction. They find no meeting certificate and no factorial-potential conflict. Their maximum vertex count remains twelve. This is the closure under the stated continuation operations; further star insertions from new states were not included. The complete records are [the \(q=2\) result](star-reflection-rational-q2-max12.json.gz) and [the \(q=3\) result](star-reflection-rational-q3-max12.json.gz). These are symbolic orbit calculations for all \(r\), not evaluations of the Martin terms at indices 2 and 3.

Run the structural census:

    uv run --with networkx research/martin-sequence-completeness/work/star_activation.py

Run or continue the reflection search:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/star_reflection.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/star_reflection.py --resume <saved-result.json.gz> --limit <new-state-limit> --seconds <time-limit>
