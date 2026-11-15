# Research result

Updated: 2026-11-15. The general proposition remains unresolved. [ENTRY.md](../ENTRY.md) has been read in full at each resumption. The exact scope of [Physics Atlas #8](../input/08-phi4-motivic-coaction.md) is preserved: the rational linear span of canonical primitive φ⁴ amplitudes, acted on by Brown's full constant cosmic Galois group.

The strongest new result is a finite rational-integral certificate for the canonical tetrahedron identity \(I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)\). Combined with the canonical two-sum product construction, it yields the full-coaction-stable subalgebra \(\mathbb Q[\zeta^{\mathfrak m}(3)]\subseteq V\). The new arguments await independent review. The work also gives an exact Henneberg logarithmic reduction and enlarges the family of products represented by primitive amplitudes; it does not settle closure of the whole span.

## Result and evidence

| Result | Evidence | Status |
| --- | --- | --- |
| Canonical tetrahedron identity and \(\mathbb Q[\zeta^{\mathfrak m}(3)]\subseteq V\), stable under the full group | [Finite rational certificate](../work/tetrahedron-integral.md), [realization and coaction argument](../work/tetrahedron-route.md), and the two-sum construction | Complete recorded argument, awaiting review; no numerical period injectivity assumed |
| Every conjugate of Hodge weight at most two already lies in the target span | Brown's theorem gives \(W_2\mathcal H^{\mathfrak m}_{0,0}=\mathbb Q\); the canonical bubble amplitude is \(1\) | Unconditional consequence of the supplied source |
| Apart from the bubble, the graph class is exactly the maximum-degree-four Laman circuit class | Direct sparsity proof; Berg–Jordán admissible-node theorem; direct two-separator proof | Complete graph-theoretic derivation |
| Every such graph reduces to copies of \(K_4\) by inverse Henneberg II moves and two-sum splitting, staying inside the graph class | [Graph reduction](../work/graph-route.md) | Graph theorem; motivic inheritance is a separate problem |
| There are 248 admissible graph isomorphism classes at eight loops, forming 49 completion classes | Exact nauty enumeration and cut test; [dataset](../work/graph-enumeration.json) | All distinct decompletions retained; no completion identity assumed |
| The first mixed-weight example splits into weights 10 and 11, and a 16-dimensional MZV model is stable under the full mixed-Tate action | Explicit rational derivation and [calculation output](../work/period-weight-split.json) | Conditional on the chosen tabulated MZV model; canonical graph-lift transfer remains open |
| Canonical amplitudes multiply under a two-sum; suitable marked edges keep the result in the φ⁴ class | Explicit rational substitution and relative-cohomology comparison in the [product argument](../work/product-route.md) | Complete recorded argument, awaiting independent review |
| All canonical zigzag monomials and their products with up to two copies of a selected \(P_{6,3}\) amplitude lie in \(V\) | [Marked-family proof](../work/marked-product-route.md), exact source edge lists, and explicit product graphs | Complete recorded deduction from the product identity; no general zigzag zeta lift asserted |
| Henneberg reduction has an explicit three-term logarithmic core formula | [Forest-polynomial and sector calculation](../work/henneberg-route.md) | Explicit reduction; the new logarithmic classes are not yet reconstructed as physical amplitudes |
| A common toric model gives a candidate framed planar-duality comparison | [Duality derivation](../work/duality-route.md), including a proper relative-modification lemma | Candidate pending review; a localized source discrepancy remains |
| Edge subdivision has a genuine motivic comparison theorem | Tapušković, Proposition 3.3 and Corollary 3.4, catalogued in the [literature record](../work/literature-route.md) | Published bridge; subdivision leaves the target primitive graph class |

Hodge weights in Brown's bottom-weight theorem are twice the usual MZV weights. The MZV-model calculation and subdivision theorem cannot be combined into a proof by treating evaluated numbers as canonical motivic amplitudes.

## Canonical tetrahedron and an infinite stable family

The [tetrahedron certificate](../work/tetrahedron-integral.md) starts with the exact Kirchhoff polynomial and the canonical positive projective simplex. It uses rational substitutions to extract unit interval factors, writes every logarithm as an explicit rational path integral, and uses finite shuffle decompositions. The final form and chain are the standard convergent iterated integral for \(6\zeta^{\mathfrak m}(3)\). No infinite-series evaluation or endpoint regularization is needed. The [source note](../work/canonical-lift-source.md) explains why these finite formal-period relations map to Brown's realization category.

Iterated two-sums of \(a\) tetrahedra represent \((I_{K_4}^{\mathfrak m})^a\) by a primitive φ⁴ graph at loop order \(2a+1\); the bubble supplies the constant. The full odd-zeta coaction has only \(1\) and \(\zeta^{\mathfrak m}(3)\) on the motivic side, so its polynomial algebra is stable. This establishes an infinite family of the specified full-realization closure statement, subject to later review of the recorded proof. It does not classify other graph amplitudes or imply the conjecture at every bounded weight.

## Exact obstruction to the simplest induction

For a target graph \(G\), write \(N_G=2h_G\). A nonempty proper motic subgraph \(\gamma\) satisfies

\[
N_{G/\gamma}-2h_{G/\gamma}
=-(N_\gamma-2h_\gamma)<0.
\]

Thus Brown's boundary maps naturally produce superficially divergent quotient graphs. Their generalized periods exist, but their standard integrands do not supply new generators of the specified primitive logarithmic amplitude span. The [realization route](../work/realization-route.md) states the precise finite-dimensional cyclic representation whose coefficients must instead be represented by physical amplitudes.

The rigidity connection supplies reductions that avoid this graph-class problem. The new [Henneberg formula](../work/henneberg-route.md) now identifies the corresponding logarithmic core periods explicitly. It does not express each of those new framed periods as a primitive amplitude. Moreover, a claim that every nontrivial conjugate comes from a lower-loop reduction would impose the stronger loop-lowering property excluded by the known eight-loop data. An eventual induction must accommodate additional graph families or same-loop conjugates.

The complementary [star-triangle calculation](../work/star-triangle-route.md) retains the three local variables and transforms the form into

\[
\frac{b_1b_2b_3}{b_1+b_2+b_3}
\frac{\Omega_{G_\triangle}}{\Psi_{G_\triangle}^2}.
\]

The extra linear polar divisor and changed logarithmic power count explain why this rational graph transformation alone does not return a standard physical amplitude.

## Explicit mixed-weight calculation

In the motivic MZV model of the Panzer–Schnetz table, define

\[
\begin{aligned}
A_{11}={}&-\frac{3206384}{9207}P_{7,1}
+\frac{2704}{5}P_{7,2}
-\frac{20}{3}P_3P_{6,3}
-\frac{688}{45}P_3^2P_4,\\
B_{10}={}&P_{8,16}-A_{11}.
\end{aligned}
\]

The subscripts give their weights. Matching all first-letter derivations uniquely determines the odd-weight part \(A_{11}\); the exact rational calculation has zero residual. The table then reduces to

\[
\delta_3P_{8,17}
=-\frac{1}{16}B_{10}
-\frac{21}{20}P_4^2
+\frac{758}{441}P_3P_5.
\]

This isolates the new eight-loop direction and explains why the failure of loop-lowering does not itself refute full coaction closure. The [period route](../work/period-route.md) constructs the complete 16-dimensional certificate, including the weight-torus action. The marked construction now represents every product type used in that certificate by actual canonical amplitudes for the chosen graph representatives. Its remaining transfer gap is the canonical MZV evaluation of the generators other than the tetrahedron.

## Canonical product result

For a two-sum \(G=H_1\oplus_2H_2\), the [product argument](../work/product-route.md) gives

\[
I_G^{\mathfrak m}=I_{H_1}^{\mathfrak m}I_{H_2}^{\mathfrak m}.
\]

The proof stabilizes one side by a unit interval, constructs a rational isomorphism of the positive interiors preserving the top forms, and compares both canonical framings on a common resolved pair. The boundary comparison is written out; numerical period injectivity is not assumed.

When the selected edges have trivalent endpoints, the two-sum remains in the target graph class. Every standard zigzag decompletion \(Z_n=C_{n+2}^{1,2}\setminus\{0\}\) has two vertex-disjoint eligible edges. The [marked-family argument](../work/marked-product-route.md) consequently establishes

\[
\mathcal A_Z=\mathbb Q[I_{Z_n}^{\mathfrak m}:n\geq3]\subseteq V.
\]

For the explicit singly marked \(P_{6,3}\) representative with canonical amplitude \(J\), the same proof gives \(\mathcal A_Z\operatorname{span}\{1,J,J^2\}\subseteq V\). A matching-number argument explains why the two-sum construction cannot accommodate more than two singly marked factors. This is a limitation of that construction, not a nonmembership theorem.

These partial results await independent review. General canonical zigzag evaluations are not assumed. Some graphs, including \(K_{3,4}\), have no eligible edge, so algebra closure of all of \(V\) remains open. The graph identification has been corrected: \(K_{3,4}\) is a decompletion of \(P_{6,4}=K_{4,4}\), not of \(P_{6,3}\). The latter has a marked representative that supplies the product needed in the finite certificate.

## Non-Tate target

The first modular graph \(P_{8,37}\) is a concrete next target because its absolute de Rham framing has a non-Tate contribution. A full test needs its relative realization, the quotient visible to the simplex Betti class, and the orbit of the canonical integrand. Point counts and Hodge types alone do not provide that orbit.

The [non-Tate route](../work/non-tate-route.md) gives a conditional rank obstruction: a stable amplitude span with nonzero image in an irreducible representation must span that entire representation. A rank deficit at finitely many loops would only disprove finite-loop closure; the original proposition allows amplitudes at every loop order.

## Continuation

The strongest directions from this batch are geometric rather than a larger numerical census:

1. Extend the finite canonical evaluation method beyond the tetrahedron, especially to the four-spoke wheel and the six-loop generators needed by the finite certificate.
2. Use the exact Henneberg logarithmic formula to reconstruct its additional framed classes by primitive amplitudes or identify a mechanism forcing their coaction contributions to cancel. Preserve the known failure of strict loop-lowering.
3. Develop the [candidate planar-duality comparison](../work/duality-route.md) and its relation to the new subdivision theorem. The [banana calculation](../work/banana-reduction.md) records an explicit disagreement with one parenthetical full-motive statement in the supplied Brown source; that disagreement remains localized and unresolved. No weight-seven theorem is claimed.
4. Compute a non-Tate cyclic representation and candidate amplitude realizations of its same-weight conjugates.

The literature search located no proof or counterexample to the selected proposition. This is a search outcome, not an exhaustive open-status theorem. The full goal remains active.
