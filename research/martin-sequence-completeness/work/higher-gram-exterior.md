# Higher Gram relation and exterior cancellation

Research date: 2026-11-15. No equality between two new individual primitive periods was obtained. This batch supplies an all-size obstruction to a purely algebraic Gram construction, and a bounded exact diagnostic of a newly located four-point Gram catalogue. The latter produces only familiar external-permutation symmetries at the two specializations checked; it is not a symbolic classification of the catalogue.

## All-size algebraic obstruction

The new [pointwise independence proof](unit-propagator-independence.md) applies to simple patches with prescribed internal degree vector at most the ambient dimension, with arbitrary rational functions of the external coordinates as coefficients. In dimension four, distinct labelled unit-edge patches with internally four-valent vertices are therefore linearly independent over that external coefficient field.

The proof isolates one internal vertex's exact neighbor set by setting its incident squared distances to zero at a transverse complex common zero, while retaining all other incident distances as nonzero. Multiplying by the selected propagators eliminates every other neighbor set. Deleting that vertex leaves a fixed residual degree vector, so induction applies. These complex points are algebraic evaluation devices; no Euclidean contour deformation is used.

An immediate consequence concerns arbitrary Gram identities and arbitrary rational exterior prefactors. If all their weighted terms can be cancelled using only internal graph relabelings, averaging over those relabelings would leave a pointwise relation among unit-patch orbit sums. Their supports are disjoint, and independence forces every coefficient to vanish. For completed graphs the same argument uses all vertex relabelings and constant coefficients.

Thus enlarging an exterior cannot by itself turn a purely Gram relation into a nontrivial two-unit-patch replacement when the weighted terms are removed only by graph isomorphism. A successful Gram-assisted construction requires an additional integrated identity for the weighted sector, such as a genuinely nontrivial change of variables or a justified integration-by-parts cancellation. The result does not assert independence of the integrated kernels or their periods.

## New primary catalogue

Jiang's [arXiv:2607.11645v2](https://arxiv.org/abs/2607.11645v2), revised 16 July 2026, treats both planar and nonplanar four-point conformal integrals. Section 3.2 and the ancillary files supply 412 four-loop basis integrands and 710 Gram relations. These four-point relations distinguish external labels and are substantially larger than the three fully symmetric eight-point rows treated in the [earlier Gram note](gram-identity.md).

The source notebook's canonicalization explicitly identifies external permutations modulo the Klein four group of double transpositions. This uses conformal covariance, beyond internal-vertex relabeling. Consequently the preceding pointwise theorem alone must not be advertised as a complete symbolic exclusion of this particular integrated catalogue.

Source archive SHA-256:

    4df2c438b20506f01ad55d9bb207900321a2944ecc7848bca4aa9aeefd22f2bb

The version-locked archive was retained only in /tmp. The repository contains derived data and the diagnostic script, not the source archive or notebook.

## Exact finite diagnostic

The [script](bootstrap_gram_diagnostic.wl) reads the two ancillary data files, selects basis elements with no numerator involving an internal vertex, and separates the corresponding columns in the Gram-relation matrix. Boundary-only numerator factors are permitted, since an exterior could cancel them.

There are 2,239 distinct indexed-and-permuted variables in the supplied rows. Of these, 366 belong to the internally numerator-free sector. At each of

\[
(z,\bar z)=(2,3),\qquad (7,11),
\]

the matrix was reduced exactly over \(\mathbb F_{1000003}\). These are algebraic evaluation points, not Euclidean period estimates. Both evaluations give

\[
\operatorname{rank}A=175,\qquad
\operatorname{rank}A_{\mathrm{weighted}}=171.
\]

After placing the weighted columns first, the four residual rows have the same shape, one for each basis index \(i=14,20,43,52\):

\[
I_i[1234]-I_i[2134]-I_i[3124]+I_i[3214].
\tag{1}
\]

This calculation is a diagnostic at two exact specializations. It does not establish the generic ranks over \(\mathbb Q(z,\bar z)\), nor exclude additional relations involving integrated weighted identities absent from the supplied rows.

## Why the four apparent survivors are ordinary symmetries

Each of the four underlying normalized integrands has net conformal degree one at every external vertex and degree four at every internal vertex. Its graph and boundary-only numerator admit an \(S_3\) fixing one external vertex:

| Basis index | External \(S_3\) | Internal action for its adjacent transpositions |
| --- | --- | --- |
| \(14\) | permutations of \(1,2,3\) | \((12)\): identity; \((23)\): identity |
| \(20\) | permutations of \(2,3,4\) | \((23)\): \((67)\); \((34)\): \((56)\) |
| \(43\) | permutations of \(1,2,3\) | \((12)\): \((56)\); \((23)\): \((67)\) |
| \(52\) | permutations of \(2,3,4\) | \((23)\): \((67)\); \((34)\): \((78)\) |

The script checks each map against both its denominator edges and its numerator edges. Exact edge lists and source-file hashes are in the [derived record](bootstrap-gram-diagnostic.json).

For a covariant four-point function with equal external degree, every double transposition fixes the two cross ratios and the standard covariant prefactor. Hence its integrated kernel is invariant under the Klein four group \(V_4\). Since \(V_4\) together with any point-stabilizing \(S_3\) generates \(S_4\), each of these four kernels is fully symmetric under external permutations. Equation (1) therefore vanishes by that symmetry.

This explanation also holds after multiplying every propagator and numerator exponent by \(k\) in dimension \(4k\): the internal conformal degrees become \(4k\), the four external degrees become \(k\), and the same graph automorphisms remain. Thus these four rows do not supply a dimension-four-only mechanism. Any admissible common exterior glued through such a symmetry is already covered by uniform dimensional lifting.

## Checkpoint

The new general result excludes pure Gram elimination plus relabeling at every graph size, with arbitrary rational boundary coefficients. The catalogue check isolates four familiar symmetries at the exact specializations performed. No numerical integration, sequence-prefix extension, graph census, or large symbolic elimination was used.

What remains unproved here is whether Gram relations combined with genuinely integrated weighted identities can yield a two-term primitive equality whose uniformly scaled families differ. The full generic relation span of the 710-row catalogue, after all such additional identities, was not calculated.

To reproduce the finite check using a separately downloaded version-locked ancillary directory:

    WolframKernel -script research/martin-sequence-completeness/work/bootstrap_gram_diagnostic.wl <ancillary-directory>
