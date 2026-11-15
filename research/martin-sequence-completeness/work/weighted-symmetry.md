# Weighted symmetry of the exceptional transition cores

Research date: 2026-11-15. This exploration excludes a termwise proof of the exceptional identities by compensated twists on the fixed vertex set and the indicated direct factorizations. It also identifies three surviving representative candidates for a stronger symmetrized-core identity and records a precise failure of a simple edge-slide telescoping shortcut. **Continuation:** the later [star–triangle certificate](star-triangle-certificate.md) proves both pointwise \(30/36\) candidates and the corresponding all-index identity by temporarily adding a vertex. The fixed-vertex exclusions below remain valid; statements about unproved candidates record the earlier stage.

## Compensated twist

Let a loopless regular graph of even degree be separated at four vertices \(1,2,3,4\). Choose an interior side \(A\), initially putting no edges entirely inside the separator into that side. Let \(d_i\) be the total multiplicity from \(i\) into \(A\). To apply \(\sigma=(12)(34)\), permute the attachments from \(A\) and then adjust the separator edges by

\[
\delta_{13}=-\delta_{24}=t,\qquad
\delta_{14}=-\delta_{23}=u,
\]

where

\[
t=\frac{d_1-d_2+d_3-d_4}{2},\qquad
u=\frac{d_1-d_2-d_3+d_4}{2}.
\tag{1}
\]

All other separator edges are unchanged. The total cut degree is even, so \(t,u\) are integers. These adjustments restore every vertex degree.

**Lemma.** If all resulting edge multiplicities are nonnegative, this compensated operation preserves the Martin invariant.

**Proof.** It is an ordinary balanced twist after reallocating some separator edges to the chosen side. If \(t>0\), allocate \(t\) copies of edge \(24\) to that side; if \(t<0\), allocate \(-t\) copies of edge \(13\). Do the analogous allocation on edge \(23\) for \(u>0\), or edge \(14\) for \(u<0\). The required copies exist precisely because the corresponding negative adjustments in (1) leave nonnegative multiplicities. These allocations make the chosen side degrees satisfy \(d_1=d_2,d_3=d_4\). Twisting the allocated edges produces exactly the corrections (1). The source balanced-twist theorem therefore applies. ∎

The signs of \(t,u\) may vary with the parameters; the argument is applied separately at each nonnegative integer specialization. Thus a symbolic compensated twist is valid on the whole parameter region whenever its final edge forms are nonnegative throughout that region.

## First-transition closure

For the first weighted core \(K_{G,v}(a,b,c)\) from [exceptional-pair.md](exceptional-pair.md), each edge is represented by its exact coefficient vector in the independent variables \(a,b,c\). Nonnegativity on \(a,b,c\geq0\) is equivalent to coefficientwise nonnegativity.

The [script](weighted_symmetry.py) enumerates every four-vertex separator, every component-side bipartition modulo exchange of the sides, and the three double transpositions. It applies (1), retaining only transformations valid throughout the parameter cone. Weighted isomorphism removes duplicates. All deleted vertices on the source side and all deleted vertices and parameter permutations on the target side are included.

| Pair | Initial source classes | Complete twist-closure classes | Valid labeled moves examined | Target hit |
| --- | --- | --- | --- | --- |
| \(30,36\) | 9 | 9 | 103 | none |
| \(31,35\) | 7 | 8 | 83 | none |

Both queues were exhausted below the explicit 5,000-state cap. The [result](weighted-symmetry.json) retains each state and the move by which it was reached.

This is an all-parameter graph transformation calculation. It is not a test of a Martin-sequence prefix.

## Rigidity after simultaneous transitions

The stronger [cut analysis](weighted-core-cut.md) treats all \(204\) cores obtained by removing one, two, or three independent vertices from the four exceptional graphs.

Every target core from \(P_{8,35}\) or \(P_{8,36}\) is fixed, up to isomorphism, by all compensated twists on the generic parameter region. For one or two removals, every available four-cut isolates an original vertex untouched by the removals, whose four spokes all have multiplicity \(r\). Its twists are trivial. For three removals, no four-cut exists at all.

Since a compensated twist is reversible, no chain of such twists can enter these targets from a nonisomorphic core. Combined with the prior exact exclusion of weighted-core isomorphism under the stated parameter permutations, this excludes the entire termwise twist-chain strategy for one through three independent removals.

None of the \(204\) cores has a three-vertex product cut. Moreover, the cut note proves a general result: for an independent transition core of any primitive four-regular graph, a nontrivial edge cut cannot be identically \(4r\) throughout the independent transition parameters. This excludes a uniform use of the regular-edge-cut product formula. Factorizations on special parameter loci remain possible.

Direct planar duality of the actual \(4r\)-regular expanded cores also fails for \(r\geq2\): a regular dual completion would need degree \(2+2/(2r-1)\), which is not an integer. Coefficient-level dualities and weighted Fourier splits are outside this obstruction.

## Symmetrized-core candidate

The sufficient identity proposed earlier is

\[
\sum_{\sigma\in S_3}M(K_{G_1,u}(a_{\sigma(1)},a_{\sigma(2)},a_{\sigma(3)}))
=
\sum_{\sigma\in S_3}M(K_{G_2,v}(a_{\sigma(1)},a_{\sigma(2)},a_{\sigma(3)})).
\tag{2}
\]

This can hold even when its individual summands are not connected by the graph moves above. A targeted exact test at \((a,b,c)=(2,0,0)\) excludes most choices of \(u,v\), but not all:

* For \(30,36\), the surviving choices are \(u\in\{3,4\}\) with \(v\in\{1,3,5,9,10\}\), or \(u\in\{5,10\}\) with \(v\in\{2,4,6,7,8\}\).
* For \(31,35\), only \(u=3\) with \(v\in\{1,10\}\) survives.

At this corner, the left side of (2) is twice the sum of the three Martin values of the doubled ordinary transition graphs. The [exact result](symmetrized-core.json) lists every value.

One representative of each surviving type was then tested at the first interior point \((1,1,1)\), where (2) is six times the single displayed value:

| Pair and removed vertices | Value on each side |
| --- | --- |
| \(31,u=3;\ 35,v=1\) | \(249727462177010614272\) |
| \(30,u=3;\ 36,v=1\) | \(220401032912144695296\) |
| \(30,u=5;\ 36,v=2\) | \(228257243639410360320\) |

These equalities are evidence for the auxiliary identity at the indicated points, not an all-parameter proof. The exact calculation used \(762\) cached states, below a 200,000-state and 180-second cap. No further prefix extension was pursued. A useful next step is a relation among the weighted-core sums in (2), rather than more parameter samples.

## Edge-slide diagnostic

Let \(G=P_{8,30}\), let \(x=3\), and set

\[
A=\{9,10\},\qquad B=\{1,8\},\qquad C=\{2,6\}.
\]

For a pair \(S=\{i,j\}\), let \(T_S\) add \(xi,xj\) and subtract \(ij\). Define

\[
G_t=rG+t(T_A-T_B),\qquad 0\leq t\leq r.
\]

Then \(G_0=G^{[r]}\), while \(G_r\) is the relabeled \(P_{8,36}^{[r]}\). A vertex of degree \(4r+2\) gives an exact smoothing identity, developed in the separate four-dimensional route. With \(K_t=G_t+T_A\), let

\[
C_{UV}(t)=\sum_{i\in U,\ j\in V}M(K_t-T_{\{i,j\}}),\qquad
D(t)=C_{AC}(t)-C_{BC}(t).
\]

That identity becomes

\[
2(t+1)M(G_t)-2(r-t)M(G_{t+1})
+(r-2t-1)C_{AB}(t)+rD(t)=0.
\tag{3}
\]

The exact diagnostic at \(r=2\) gives

\[
(M(G_0),M(G_1),M(G_2))
=(590728495104,\ 820339900416,\ 590728495104).
\]

Thus the interpolation is not constant. Also, the separate reflection conditions \(C_{AB}(t)=C_{AB}(r-1-t)\) and \(D(t)=-D(r-1-t)\) are false:

| \(t\) | \(C_{AB}(t)\) | \(D(t)\) |
| --- | --- | --- |
| 0 | \(2541640679424\) | \(-220869033984\) |
| 1 | \(2549131444224\) | \(224614416384\) |

The combined expression \(E_t=(r-2t-1)C_{AB}(t)+rD(t)\) instead has values \(2099902611456\) and \(-2099902611456\). At this index its cancellation is forced by the already equal endpoints, so it is not independent evidence of a general identity. The full branch values are retained in [slide-interpolation.json](slide-interpolation.json).

Multiplying (3) by

\[
\eta_t=\frac{\binom rt}{t+1}
=\frac1{r+1}\binom{r+1}{t+1}
\]

and summing gives the exact endpoint certificate

\[
M(G_0)-M(G_r)
=-\frac12\sum_{t=0}^{r-1}\eta_t E_t.
\]

A proof of the exceptional equality therefore needs the combined weighted cancellation, or an equivalent relation. Splitting it into the two simpler reflection identities above is invalid.

A final discriminating test excludes even pointwise reflection of the combined expression. At \(r=3\), the interior values are

\[
M(G_1)=1112823071722567620034560,\qquad
M(G_2)=1114255782291164924805120.
\]

Their difference is \(-1432710568597304770560\), so \(M(G_t)=M(G_{r-t})\) is false. At the reflection-fixed index \(t=1\), equation (3) consequently gives

\[
E_1=4\bigl(M(G_2)-M(G_1)\bigr)
=5730842274389219082240\ne0.
\]

Thus the sufficient condition \(E_t=-E_{r-1-t}\) is also false. The valid remaining target is the **binomial-weighted total sum**, not a pairwise cancellation in \(t\). The [exact interior result](slide-reflection.json) used \(1,235\) cached states under the same explicit cap. This test did not compute another exceptional endpoint prefix.

## Exact calculation method

The [auxiliary script](symmetrized_core.py) implements the source Martin recursion by grouping half-edge pairings into nonnegative symmetric transition matrices. It uses exact integer multiplicities \(\prod d_i!/\prod_{i<j}D_{ij}!\), discards loop terms, and applies the source regular-edge-cut factorization. Three-vertex graphs have value one; the four-vertex base case follows from its unique loopless transition matrix. Canonical memoization uses a colored incidence graph, retaining both numerical color labels and color-class sizes in the key.

Run:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/symmetrized_core.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/symmetrized_core.py --center
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/symmetrized_core.py --slide
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/symmetrized_core.py --reflection

These are targeted tests of proposed stronger identities. The supported conclusions are the specified failures and surviving candidates, not a new finite verification of the main conjecture.
