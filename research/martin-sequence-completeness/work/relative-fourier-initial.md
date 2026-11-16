# Relative Fourier replacement on the initial exceptional core

Research date: 2026-11-15. The full relative planar-dual replacement is not covered by the earlier [weighted five-twist](weighted-five-patch.md) and [leaf-reflection](weighted-leaf-patch.md) censuses, which dualized, reflected, and dualized back. The present static scan tests the different operation of replacing a three-terminal patch by its relative dual. On the initial cores \(K_{31,3}\) and \(K_{35,1}\), all eligible patches are uniform singleton stars. Their entire continuous boundary-allocation family is described below and satisfies the strict completed-cut inequalities.

The three-edge allocation \(\ell=(a,b,c)\) exposes two additional vertices. A subsequent, separately authorized, twist-only meet reached its 10,000-state limit without connecting the two sources. It left 9,275 states unprocessed. One later static pass added every signed-interior twist excluded by that run's positivity filter, producing 12,746 new classes without a meet. Those outputs were not expanded. These are bounded negative results, not an exhausted closure. The computational and analytic results in this note await independent review.

## Coverage and eligibility

Use \(r=a+b+c\), \(D=4r\), and \(h=D/2=2r\). The source identity is [Borinsky–Schnetz, arXiv:2105.05015v3, Theorem 55, equation (63)](https://arxiv.org/html/2105.05015v3#S9.SS2), with the completion and boundary-charge bookkeeping given in [the weighted local recipe](fourier-fishnet-patch.md#weighted-local-recipe). Its direct integral statement is used at even integer dimension; the graph and Gamma formulas retain their symbolic parameter dependence.

For every four-element boundary set \(S\), the scan takes every nonempty union \(U\) of components of the graph minus \(S\). This includes the whole remaining vertex set, so a passive exterior component is not silently required. Each choice of \(A\in S\) is tested as the completion vertex at infinity. The other three terminals are denoted \(x_1,x_2,x_3\), to avoid confusing their labels with the parameters \(a,b,c\).

The natural patch contains every edge incident to \(U\), initially assigning all terminal-to-terminal edges to the exterior. After deleting \(A\), cofacial planarity is tested by adding an apex adjacent to \(x_1,x_2,x_3\). This is the required outer-face condition. Merely checking planarity after adding the three terminal edges is insufficient: a planar triangular bipyramid has a separating terminal triangle.

The finite support result is the same for both initial cores:

| Interior type | Placements per core | Cofacial placements |
| --- | ---: | ---: |
| Singleton side of a proper four-cut | 20 | 20 |
| Four-vertex side of a proper four-cut | 20 | 0 |
| Whole five-vertex remainder | 504 | 0 |

Each core has five proper four-vertex separators. Every eligible singleton \(u\) has four incident exponents equal to \(r\), one to each member of \(S\). Its natural three-terminal patch consists of three \(r\)-edges. The mass is \(3r-2r=r\), so the required additional boundary mass is \(r\). The general forced-total and cofacial-component arguments are recorded in [relative Fourier mass](relative-fourier-mass.md).

Adding boundary edges cannot repair a failed cofacial test. For the eligible stars, every allocation among the three terminal pairs is planar. Edges involving the completion vertex \(A\) disappear from the three-terminal patch; any assigned amount on such an edge is restored by the boundary-charge correction and cancels its exterior subtraction. Hence those allocations cannot change the output here.

## Entire continuous allocation family

Assign exponent \(\ell_i\) to the boundary edge opposite \(x_i\), with

\[
\ell_i\geq0,\qquad \ell_1+\ell_2+\ell_3=r.
\tag{1}
\]

Zero allocations mean that no corresponding physical patch edge is present. The passive exterior keeps the original boundary exponent minus \(\ell_i\); it may be negative, even when the original boundary edge was absent. Thus no hidden capacity condition is imposed.

Every positive allocation satisfies \(0<\ell_i\leq r<2r\). The retained star exponents are \(r\), and the total exponent of the three-terminal patch is \(4r=h(1+1)\). The source one-vertex integral converges: its three local singularities have exponent \(r<h\), and its total exponent \(3r\) exceeds \(h\). Fixed-terminal boundary factors do not affect that convergence.

The rooted dual has a particularly simple exact description. Put

\[
v_i=x_i\quad\text{if }\ell_i=0;
\]

otherwise introduce a new interior vertex \(v_i\). Remove the original center \(u\), then:

* Add the triangle \(v_1v_2v_3\), with exponent \(r\) on every edge.
* For each \(\ell_i>0\), add \(x_iv_i\) of exponent \(2r-\ell_i\), and \(Av_i\) of exponent \(\ell_i\).
* Subtract \(\ell_i\) from the original edge opposite \(x_i\), combining powers and deleting exact zero exponents.

To derive the rooted labels, a positive physical boundary edge lies parallel to its distinguished auxiliary outer-triangle edge. Their intervening face is the dual external vertex \(x_i\); the old star sector becomes \(v_i\). Without a positive boundary edge that sector is itself the external face, giving \(v_i=x_i\). The three original star arms yield the internal \(r\)-triangle. The physical boundary edge yields the dual exponent \(2r-\ell_i\), and degree completion gives the \(A\)-spoke \(\ell_i\).

All four boundary charges match without an additional correction. The source charge at \(x_i\) is

\[
r+\sum_{j\ne i}\ell_j=2r-\ell_i,
\]

which is the dual charge; when \(\ell_i=0\), the two triangle edges provide \(2r\). The charge at \(A\) is \(\sum_i\ell_i=r\) on both sides. Every new interior vertex has total exponent \(4r\).

With

\[
\kappa_r(L)=\frac{\Gamma(L)}{\Gamma(2r-L)},
\]

the exact orientation is

\[
\boxed{P_{\mathrm{output}}
=\left(\prod_{i:\ell_i>0}\kappa_r(\ell_i)\right)
P_{\mathrm{input}}.}
\tag{2}
\]

The three \(r\)-edges cancel in the Fourier Gamma product. Equation (2) is the inverse of the source convention \(P_{\mathrm{input}}=(\prod\Gamma(2r-\alpha)/\Gamma(\alpha))P_{\mathrm{output}}\); the saved counters use the displayed output-over-input orientation.

If \(q\) allocations are positive, the relative dual has \(q\) internal vertices and the completed output has \(8+q\) vertices. Thus each core has the following labeled families:

| Positive allocation count | Families | Output vertices | Multiplier |
| --- | ---: | ---: | --- |
| One | 60 | 9 | \(1\) |
| Two | 60 | 10 | \(\kappa_r(f)\kappa_r(r-f)\) |
| Three | 20 | 11 | \(\kappa_r(\ell_1)\kappa_r(\ell_2)\kappa_r(\ell_3)\) |

For \(q=1\), the allocation is \(r\). The new triangle edge between the two unexpanded terminals cancels its exterior subtraction, leaving exactly the original four-star with its center renamed. The code verifies this labeled equality. No one-step output with at most nine vertices is new, so none can connect the initial pair directly.

## Exact convergence certificate

For each of the 140 families per core, the code retains the original parameters and \(q-1\) independent allocation parameters; the last allocation is eliminated using (1). After normalizing \(r=1\), the domain is the relative interior of

\[
\Delta_2\times\Delta_{q-1}.
\]

Every completed cut margin is linear in these coordinates. The code checks, exactly, that each margin

\[
\omega(\partial W)-4r,
\qquad 2\leq |W|\leq |V|-2,
\tag{3}
\]

is nonnegative at every product-simplex vertex and positive at at least one. Therefore it is strictly positive throughout the entire open parameter domain. This proves the needed convergence with signed residual boundary edges. It is not a test at a sample interior point. The completed degree identities, local Fourier bounds, and Gamma arguments are checked by the same exact linear-form representation.

The [static script](relative_fourier_initial.py) completed in 1.67 seconds. Its [compressed record](relative-fourier-initial.json.gz) contains all labeled families, edges, Gamma counters, domain vertices, distinct cut-margin forms with multiplicities and witness shores, and all placement counts. No output has a support vertex of degree three. The recorded whole-triangle eligibility is a property of the output, not a claim of newly activated triangles.

## Bounded two-auxiliary meet

The subsequent test specializes the three positive allocations to all six assignments of \((a,b,c)\), at every eligible placement, and includes all six original parameter frames on both sides. The seed multiplier is always

\[
F(a,b,c)=\kappa_r(a)\kappa_r(b)\kappa_r(c),
\tag{4}
\]

which is symmetric under those frames. A graph meet with identical Gamma counters would therefore give an equality of the two initial cores after a parameter permutation. It would support the established one-core Barnes reconstruction. No Martin invariant is assigned to any signed intermediate graph.

Only compensated four-cut twists are allowed after seeding. This first run imposed a search restriction: a local patch was accepted only when every exponent incident to its interior was strictly positive throughout \(a,b,c>0\). Its passive exterior could have signed edges. This local positivity is not a necessary validity condition; the [signed compensated-twist proposition](signed-period-move.md#signed-compensated-twist) also permits signed interior exponents. Every state in the first run passed exact degree-\(4r\) and all completed-cut tests. Complementary-side twists differ by an overall boundary relabeling, so one positive side sufficed for its restricted generator. Twists preserve the Gamma counter exactly.

The single bounded run gave:

| Quantity | Result |
| --- | ---: |
| Labeled seeds, with all assignments and frames | 1,440 |
| Distinct seed classes | 270 |
| Total states at the imposed cap | 10,000 |
| States from \(K_{31,3}\) | 5,934 |
| States from \(K_{35,1}\) | 4,066 |
| Processed states | 725 |
| Labeled twists considered | 14,876 |
| Unprocessed frontier | 9,275 |
| Cross-side meet | None |
| Elapsed search time | 26.21 seconds |

The [meet script](relative_fourier_meet.py) and [compressed record](relative-fourier-meet.json.gz) preserve every labeled seed, all symbolic state edges, exact Gamma counters, parent indices, twist data, and parameter frames. The state cap, rather than the 60-second cap, stopped this run. It was not resumed.

## Static signed-interior extension

A separately authorized pass tests only the additional generator class omitted by the first run: four-cut twists for which neither interior shore has all incident exponents positive on the full parameter cone. It scans the 10,000 saved states, compares every output against both the opposite-side saved states and opposite-side new outputs, and never expands a new output. The original six parameter frames and exact Gamma counters are inherited from the saved archive.

The filter is exact and inexpensive. Mark every vertex incident to an edge whose coefficient form is not positive throughout \(a,b,c>0\). A chosen interior shore passes the old filter precisely when it contains no marked vertex. Thus the added class consists exactly of component-side splits for which both shores contain a marked vertex; bad boundary-to-boundary edges alone do not qualify. Complementary-side twists are identified up to global boundary relabeling as before.

All old states already have exact strict-cut certificates. The signed compensated-twist proposition preserves those inequalities without any positivity assumption on either interior or exterior. The new pass therefore checks regularity but does not repeat every cut computation on each new output. Its script contains full seed, move, Gamma, degree, and cut reconstruction for a hit; no hit occurred, so that validation branch was not used.

The pass exhausted its static source in 8.30 seconds, below the 60-second and 20,000-new-state caps:

| Quantity | Result |
| --- | ---: |
| Saved source states completely scanned | 10,000 |
| Additional labeled twists | 19,545 |
| Duplicate outputs | 6,799 |
| New classes from \(K_{31,3}\) | 8,554 |
| New classes from \(K_{35,1}\) | 4,192 |
| Total new classes | 12,746 |
| Cross-side Gamma-equal meet | None |
| New outputs expanded | 0 |

The [extension script](relative_fourier_signed_pass.py) and [compressed record](relative-fourier-signed-pass.json.gz) preserve every new output, its exact counter, its old-state parent, and its signed twist. They also retain the original archive's SHA-256 digest and a deterministic inclusive scan cursor. The terminal cursor is \((10000,0,0,0)\), meaning that every old source state was scanned. The original meet archive is byte-for-byte unchanged. This finishes the new static generator test, while the 12,746 additional outputs and the original 9,275-state frontier remain unexpanded.

## Scope boundary

The initial support eligibility and the continuous allocation formula are complete for component-side patches on the two specified initial cores, with boundary powers combined into one physical edge per terminal pair. Artificially splitting a single allocation into several parallel physical edges is not enumerated; such representations can add dual vertices. No patch from a previously transformed core was scanned for another Fourier replacement.

A later [exact local factorization](relative-fourier-factorization.md) covers every allocation support. The \(q=2\) family is one positive insertion, one safe reflection, and one twist, with multiplier \(B_r(f)\); the \(q=3\) family uses two insertions, one reflection, and one twist. All four original terminals stay fixed, and the words use the minimum \(q-1\) auxiliary vertices. Thus the uniform-star Fourier family supplies no additional algebraic generator. The factorization does not assert that any earlier bounded star-insertion search traversed the required word. The general relative-dual operation remains distinct from the previous reflection census, and the ability of these moves to connect the exceptional first-transition cores remains unresolved.

A subsequent [static inverse-pattern pass](relative-fourier-factorization.md#static-inverse-pattern-consequence) scanned the 22,746 saved old and signed-extension states once. Its 270 eligible reductions all canceled Gamma and produced six classes already represented by the initial cores' parameter frames. No novel reduced nine-vertex graph or opposite-initial-core hit appeared. The reduced outputs were not expanded.

Reproduction commands:

    uv run --with networkx research/martin-sequence-completeness/work/relative_fourier_initial.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/relative_fourier_meet.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/relative_fourier_signed_pass.py

The second command has a hard state cap and checks its time budget during generation. The third command performs only the static signed-interior extension with its separate caps. Reproduction is not evidence of an exhausted orbit; each recorded pass was run once.
