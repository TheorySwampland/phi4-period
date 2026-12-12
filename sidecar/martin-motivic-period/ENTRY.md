# Martin sequences and canonical motivic periods

## Editorial record

This directory prepares a standalone anonymous review of the forward implication of Atlas problem 25. The underlying motivic argument arose in work on problem 8. The English text is the reference edition. The Chinese text is a separate full paper. The scope excludes the converse in problem 25 and coaction closure in problem 8.

* 2026-12-12, first source check. The supplied problem statements at `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` agree with the supplied copies, including the raw Martin normalization and the freedom to choose deletion vertices.
* The working proof uses the torus criterion, the vanishing sphere and the direct moving-boundary comparison at `98f1a561cd4a6bd5b4601d048f1c333412d23ea3`. The earlier ordinary recovery report at `2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220` already treats an infinite set of coincident indices. The revised independent reading distinguishes the two comparisons from the earlier open checks.
* Current check. Verify the maps on both frames, the role of admissibility and the orientation of the boundary. Retain only the needed moment statement for a common odd dimension and the group with largest minimum.

The independent papers will contain the arguments and public references. No private document is a prerequisite for reading them.

## Proof review

* The two primary comparisons have different tasks. At the puncture the normalized torus gives a rational row. At the endpoint the graph enters the fixed divisor. A degree-one check on the compact real locus is essential.
* The editorial proof keeps the Hodge argument and the rational de Rham argument separate. At the torus, the kernel of the entire rational Laurent row descends by linear algebra. At the endpoint, the inverse image of the global curve cohomology image suffices inside the fixed realization. This avoids any general assertion about extracting coefficients of arbitrary motivic periods.
* A focused reading of the endpoint identified three details to retain. Take the quotient of two explicit cones, use a swept relative chain to compare positive parameters, and put the base one-form first in both comparisons.
* The later note at `93779b5e` proposes a wider sequence theorem. It leaves the six source files unchanged. The present paper keeps the original common-dimension theorem. The public formalization indexes and the access-controlled problem statements have been checked separately from the mathematical proof.

## English text

The initial typeset proof was checked in 16 pages. A further reading of the torus argument confirmed the rational kernel descent and identified a necessary qualification in the local Leray calculation. The common cover now kills finite monodromy in all the cohomological degrees used there, including degree one below the torus dimension. The bibliography has been reset to avoid a stretched journal entry. Both language editions now compile without local packages. Final checks follow language alignment.

## Chinese text and scope

The full Chinese edition uses the same two theorems, seven lemmas and bibliography. The translation was checked by comparing 56 labels, the 41 numbered and 20 unnumbered displays, reference and citation order, and the separate arguments on the two sides of comparison. The four-vertex twist and planar duality are applications of the published Martin identities, with both endpoints required to be primitive completions.

The source statements are access-controlled. Their fingerprints identify the versions used, and only public mathematical references appear in the papers. The closed review bundle will exclude this working record and build logs.
