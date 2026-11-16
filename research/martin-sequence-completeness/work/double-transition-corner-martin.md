# Unit-corner obstruction to independent-transition identities

Research date: 2026-11-15. **Every one of the 4,032 standard \(P_{8,31}/P_{8,35}\) double-core template/frame cases fails a necessary unit-corner Martin test. There are no survivors.** Consequently no equality of the two core Martin families can hold on any open positive integer cone. Subject to the all-dimensional weighted-period transfer premise stated below, this excludes every gamma-one pointwise double-core identity, regardless of its graph-move construction. The same obstruction propagates to all standard independent-transition identities with two or more removed vertices.

This does not refute equality of the original graph periods or Martin sequences. Equality after Barnes integration, additive identities, nonconstant prefactors, and identities on a lower-dimensional parameter locus are outside the conclusion.

## Exact corner count

For each of the eighteen independent-pair templates in [the good-corner classification](double-transition-good-corner.md), the calculation takes the nine unit corners

\[
(a,b,c)=e_i,\qquad(d,e,f)=e_j,\qquad r=1.
\]

Each resulting completed graph is four-regular on eight vertices, with parallel edges retained as distinct labelled edges. Deleting the smallest retained vertex leaves seven vertices and twelve labelled edges. The invariant \(M\) counts unordered partitions of these edges into two six-edge spanning trees.

The implementation examines the \(\binom{11}{5}=462\) splits whose first part contains labelled edge zero. Each unordered complementary pair is examined exactly once. A six-edge subset on seven vertices is a spanning tree exactly when union-find finds no cycle, including cycles formed by two distinct parallel edges. Equivalently, the ordered complementary-tree count is twice the reported invariant.

All 162 corner graphs were counted in about 0.085 seconds. This computes neither a prefix of the original ten-vertex graph sequence nor any corner index above one.

## Corner matrix

Rows correspond to \(a,b,c\); columns correspond to \(d,e,f\). The exact matrices are given below as three row triples.

| Graph and removed pair | First row | Second row | Third row |
| --- | --- | --- | --- |
| \(31;\{1,6\}\) | \(68,48,68\) | \(48,68,68\) | \(86,86,84\) |
| \(31;\{1,8\}\) | \(56,72,56\) | \(72,56,56\) | \(92,92,72\) |
| \(31;\{1,9\}\) | \(56,56,72\) | \(68,68,48\) | \(86,86,84\) |
| \(31;\{1,10\}\) | \(68,68,48\) | \(68,68,48\) | \(92,92,72\) |
| \(31;\{3,4\}\) | \(0,72,72\) | \(56,92,92\) | \(56,92,92\) |
| \(31;\{3,5\}\) | \(56,56,32\) | \(68,86,86\) | \(86,68,86\) |
| \(31;\{3,8\}\) | \(48,48,48\) | \(86,86,68\) | \(86,86,68\) |
| \(31;\{3,10\}\) | \(56,56,32\) | \(86,86,68\) | \(86,86,68\) |
| \(31;\{4,5\}\) | \(32,32,48\) | \(92,92,72\) | \(86,86,84\) |
| \(31;\{4,6\}\) | \(32,32,48\) | \(84,86,86\) | \(86,84,86\) |
| \(31;\{5,9\}\) | \(48,84,78\) | \(84,48,78\) | \(78,78,48\) |
| \(31;\{5,10\}\) | \(56,86,68\) | \(86,56,68\) | \(86,86,32\) |
| \(31;\{6,7\}\) | \(32,84,86\) | \(84,32,86\) | \(86,86,48\) |
| \(31;\{6,8\}\) | \(56,78,68\) | \(78,56,68\) | \(86,86,48\) |
| \(35;\{1,6\}\) | \(48,48,48\) | \(56,92,92\) | \(68,86,86\) |
| \(35;\{1,10\}\) | \(32,56,56\) | \(56,92,92\) | \(56,92,92\) |
| \(35;\{2,4\}\) | \(48,68,56\) | \(68,72,86\) | \(56,86,84\) |
| \(35;\{2,7\}\) | \(32,72,68\) | \(68,86,72\) | \(72,68,86\) |

The 72 relative frames act by row permutations, column permutations, and transposition. The fourteen source matrix orbits and four target matrix orbits are disjoint.

## Marginal obstruction

The full matrix is more information than necessary. Its unordered pair of sorted row-sum and column-sum lists is already invariant under all 72 frames and separates every source/target case.

Summing over one matching choice is ordinary Martin recursion at that removed vertex. Thus the row and column marginals give the single-block signatures of the two removed vertices. All signatures below are derived from the stored corner matrices; no additional Martin value is computed.

| Graph | Vertex | Sorted marginal signature |
| --- | --- | --- |
| \(31\) | \(1,2\) | \((184,184,256)\) |
| \(31\) | \(3\) | \(U=(144,240,240)\) |
| \(31\) | \(4\) | \((112,256,256)\) |
| \(31\) | \(5,9\) | \((204,210,210)\) |
| \(31\) | \(6,7\) | \((202,202,220)\) |
| \(31\) | \(8\) | \((184,220,220)\) |
| \(31\) | \(10\) | \((168,228,228)\) |
| \(35\) | \(1,10\) | \(U=(144,240,240)\) |
| \(35\) | \(2,3,4,5,6,7,8,9\) | \(V=(172,226,226)\) |

Labels outside the selected pair representatives follow from the same graph automorphisms used to reduce the templates.

Every target pair profile is one of \(\{U,V\}\), \(\{U,U\}\), or \(\{V,V\}\). No source vertex has signature \(V\), and only one source vertex has signature \(U\). Hence no pair of distinct source vertices can have any target pair profile. This excludes all 56 template pairs and all \(56\cdot72=4,032\) relative cases.

The complete record additionally retains a mismatching cell for each of the 1,638 distinct ordered matrix comparisons arising among those cases. Its surviving-case list is empty.

## Cone-to-boundary Lucas lemma

The discrete statement used here is stronger than a boundary-continuity argument. It does not require convergence of any corner period.

**Lemma.** Let \(A_1(t)\) and \(A_2(t)\), \(t\in\mathbb Z_{\geq0}^q\), be constant terms of powers of fixed integer Laurent polynomials:

\[
A_\nu(t)=\operatorname{CT}\prod_{j=1}^qZ_{\nu,j}^{t_j}.
\]

Suppose they agree at every positive integer point of a nonempty open cone, and some positive integer \(h\) in that cone satisfies

\[
A_1(h)=A_2(h)=C>0.
\]

Then \(A_1(u)=A_2(u)\) for every \(u\in\mathbb Z_{\geq0}^q\), including boundary indices.

**Proof.** Fix \(u\geq0\). For sufficiently large primes \(p\), \(ph+u\) remains in the open cone. Frobenius and the fixed finite support of \(\prod_jZ_{\nu,j}^{u_j}\) give

\[
A_\nu(ph+u)\equiv A_\nu(h)A_\nu(u)\pmod p.
\]

Indeed, once \(p\) exceeds the absolute exponent coordinates in that fixed Laurent polynomial, its only exponent vector divisible coordinatewise by \(p\) is zero. Equality at \(ph+u\) therefore gives

\[
C\bigl(A_1(u)-A_2(u)\bigr)\equiv0\pmod p
\]

for infinitely many primes. The fixed integer on the left must be zero. Since \(C>0\), the desired equality follows. ∎

For a double-core family, use the nine corner graphs as colors. Decomplete each corner at a fixed retained vertex and retain its twelve labelled edges as one colored copy. Let \(T_\nu\) be the spanning-tree polynomial of the union of the nine colored copies, and define

\[
Z_{\nu,s}=\frac{T_\nu^2}{\prod_{e\text{ of color }s}z_e},
\qquad
A_\nu(t)=\operatorname{CT}\prod_s Z_{\nu,s}^{t_s}.
\]

The weighted tree-partition formula is

\[
M(K_\nu(x(t)))
=\frac{\prod_s(t_s!)^{12}}{(2r)!}\,A_\nu(t),
\qquad r=\sum_st_s.
\]

The two endpoint normalizations are identical. At a unit color,

\[
A_\nu(e_s)=2M(K_{\nu,s}).
\]

An open cone of positive original parameters has a nonempty open preimage in the positive nine-color cone: a positive pair of triple marginals is represented by positive outer-product cell weights. Choosing a rational point in that preimage and scaling gives a positive integer \(h\). Ordinary strict core convergence implies the corresponding regular graph is edge-connected to its full degree and has positive Martin invariant, so the common constant term \(C\) is positive.

It follows that an equality of core Martin values on any such open integer cone forces equality of all nine corner values. The bad source corner with value zero is covered as well: the lemma needs positivity at \(h\), not at \(u\).

## Analytic premise and target exclusion

To apply the discrete lemma to a period certificate, the precise premise is:

> A genuine gamma-one pointwise core identity holds on a nonempty ordinary convergence cone in every positive integer dimension, and the proposed weighted Gamma-transfer/interpolation result yields equality of the corresponding Martin values at positive integer parameter points of that cone.

The transfer premise is the one used in [Gamma-weighted period transfer](gamma-period-transfer.md) and [corner-mixture Gamma rigidity](corner-mixture-gamma-rigidity.md). A physical period equality only at dimension four, equality only after a Barnes integral, or a nonconstant multiplier does not satisfy it.

Under this premise, the corner matrices above rule out every standard gamma-one pointwise double-core identity for \(P_{8,31}/P_{8,35}\), even if its construction uses additional weighted vertices, signed intermediates, duality, or transformations beyond the searched move classes. Increasing a graph-search bound cannot repair this invariant mismatch.

The purely discrete conclusion requires no analytic theorem: equality of the two normalized integer core families on an open integer cone is already impossible.

## Higher independent transition

The same obstruction rules out a standard gamma-one pointwise identity with any number \(p\geq2\) of independent removed vertices, under the same analytic transfer premise.

There are \(3^p\) unit corner graphs, one for each choice of a matching at each removed vertex. Use these as colors. Every positive collection of \(p\) triple marginals with common sum \(r\) has a positive product representation in the color cone, so the cone-to-boundary lemma applies exactly as above. It forces equality of the Martin values of every unit corner, even if some of those values vanish.

Choose any two removed vertices on the source side and the corresponding two target blocks under the standard wreath-product frame. Sum the corner equalities over the \(3^{p-2}\) choices at the other removed vertices.

Because the removed vertices are independent, transitions at the chosen two do not change the four distinct unit spokes at any of the others. Ordinary Martin recursion at each unused vertex therefore shows that this sum is precisely the corresponding entry of the double-core corner matrix. The wreath-product frame permutes the unused matching choices bijectively and induces one of the 72 frames on the chosen two blocks. The resulting double-core matrix equality contradicts the complete exclusion above.

Thus no such standard gamma-one pointwise independent-transition identity exists for any \(p\geq2\). For these two graphs, only \(p=2,3\) occur on both sides, because \(P_{8,35}\) has no independent set of size four. This consequence needs no new graph scan or higher-index evaluation.

## Artifact and research consequence

The [script](double_transition_corner_martin.py), [complete exact record](double-transition-corner-martin.json.gz), and [summary](double-transition-corner-martin-summary.json) retain:

* The eighteen corner matrices and all 162 labelled decompletions.
* The exact unordered and ordered complementary-tree counts.
* All 72 frame maps.
* The empty survivor list.
* Every eliminated case, grouped into 1,638 matrix-comparison classes with explicit mismatch witnesses.
* The complete marginal-profile exclusion, together with the independent entry-multiset comparison derived from the same data.

Run only this unit-corner calculation with:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_corner_martin.py

The standard gamma-one double-core frontier is therefore closed as a search target under the stated transfer premise. Its saved states remain valid weighted-identity data, but further expansion toward those same pointwise targets is not justified. The one-transition target, nonconstant prefactors, parameter-integrated identities, additive relations, and identities restricted to special parameter loci remain outside this obstruction.
