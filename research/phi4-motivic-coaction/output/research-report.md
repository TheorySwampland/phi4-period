# Initial research result

Date: 2026-11-15. The general proposition remains unresolved. This batch began by reading [ENTRY.md](../ENTRY.md) in full and preserving the exact scope of [Physics Atlas #8](../input/08-phi4-motivic-coaction.md): the rational linear span of canonical primitive φ⁴ amplitudes, acted on by Brown's full constant cosmic Galois group.

The work establishes a useful graph reduction, an exact finite graph dataset, and an explicit conditional mixed-Tate coaction calculation. It also develops geometric arguments intended to transfer analytic identities to canonical framed realizations. The new geometric arguments are recorded as awaiting review; none is used to claim that the general conjecture is solved.

## Result and evidence

| Result | Evidence | Status |
| --- | --- | --- |
| Every conjugate of Hodge weight at most two already lies in the target span | Brown's theorem gives \(W_2\mathcal H^{\mathfrak m}_{0,0}=\mathbb Q\); the canonical bubble amplitude is \(1\) | Unconditional consequence of the supplied source |
| Apart from the bubble, the graph class is exactly the maximum-degree-four Laman circuit class | Direct sparsity proof; Berg–Jordán admissible-node theorem; direct two-separator proof | Complete graph-theoretic derivation |
| Every such graph reduces to copies of \(K_4\) by inverse Henneberg II moves and two-sum splitting, staying inside the graph class | [Graph reduction](../work/graph-route.md) | Graph theorem; motivic inheritance is a separate problem |
| There are 248 admissible graph isomorphism classes at eight loops, forming 49 completion classes | Exact nauty enumeration and cut test; [dataset](../work/graph-enumeration.json) | All distinct decompletions retained; no completion identity assumed |
| The first mixed-weight example splits into weights 10 and 11, and a 16-dimensional MZV model is stable under the full mixed-Tate action | Explicit rational derivation and [calculation output](../work/period-weight-split.json) | Conditional on the chosen tabulated MZV model; canonical graph-lift transfer remains open |
| Canonical amplitudes multiply under a two-sum; suitable marked edges keep the result in the φ⁴ class | Explicit rational substitution and relative-cohomology comparison in the [product argument](../work/product-route.md) | Complete recorded argument, awaiting independent review |
| A common toric model gives a candidate framed planar-duality comparison | [Duality derivation](../work/duality-route.md), including a proper relative-modification lemma | Candidate pending review; a localized source discrepancy remains |
| Edge subdivision has a genuine motivic comparison theorem | Tapušković, Proposition 3.3 and Corollary 3.4, catalogued in the [literature record](../work/literature-route.md) | Published bridge; subdivision leaves the target primitive graph class |

Hodge weights in the first row are twice the usual MZV weights. The MZV-model calculation and subdivision theorem cannot be combined into a proof by treating evaluated numbers as canonical motivic amplitudes.

## Exact obstruction to the simplest induction

For a target graph \(G\), write \(N_G=2h_G\). A nonempty proper motic subgraph \(\gamma\) satisfies

\[
N_{G/\gamma}-2h_{G/\gamma}
=-(N_\gamma-2h_\gamma)<0.
\]

Thus Brown's boundary maps naturally produce superficially divergent quotient graphs. Their generalized periods exist, but their standard integrands do not supply new generators of the specified primitive logarithmic amplitude span. The [realization route](../work/realization-route.md) states the precise finite-dimensional cyclic representation whose coefficients must instead be represented by physical amplitudes.

The rigidity connection supplies reductions that avoid this graph-class problem. It does not supply the necessary maps on framings. Moreover, a claim that every nontrivial conjugate comes from a lower-loop reduction would impose the stronger loop-lowering property excluded by the known eight-loop data. An eventual induction must accommodate additional graph families or same-loop conjugates.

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

This isolates the new eight-loop direction and explains why the failure of loop-lowering does not itself refute full coaction closure. The [period route](../work/period-route.md) constructs the complete 16-dimensional certificate, including the weight-torus action, and identifies the remaining canonical-lift and product gaps.

## Canonical product result

For a two-sum \(G=H_1\oplus_2H_2\), the [product argument](../work/product-route.md) gives

\[
I_G^{\mathfrak m}=I_{H_1}^{\mathfrak m}I_{H_2}^{\mathfrak m}.
\]

The proof stabilizes one side by a unit interval, constructs a rational isomorphism of the positive interiors preserving the top forms, and compares both canonical framings on a common resolved pair. The boundary comparison is written out; numerical period injectivity is not assumed.

When the selected edges have trivalent endpoints, the two-sum remains in the target graph class. Both \(K_4\) and \(W_4\) have two vertex-disjoint eligible edges, which permits repeated products. Consequently the recorded argument establishes

\[
\mathbb Q[I_{K_4}^{\mathfrak m},I_{W_4}^{\mathfrak m}]\subseteq V.
\]

This partial result awaits independent review. It asserts neither algebraic independence nor identification with particular motivic zeta values. It also does not imply algebra closure of all of \(V\): some graphs, including \(K_{3,4}\), have no eligible edge. Products of arbitrary Galois conjugates therefore remain a separate issue.

## Non-Tate target

The first modular graph \(P_{8,37}\) is a concrete next target because its absolute de Rham framing has a non-Tate contribution. A full test needs its relative realization, the quotient visible to the simplex Betti class, and the orbit of the canonical integrand. Point counts and Hodge types alone do not provide that orbit.

The [non-Tate route](../work/non-tate-route.md) gives a conditional rank obstruction: a stable amplitude span with nonzero image in an irreducible representation must span that entire representation. A rank deficit at finitely many loops would only disprove finite-loop closure; the original proposition allows amplitudes at every loop order.

## Continuation

The strongest directions from this batch are geometric rather than a larger numerical census:

1. Use the restricted canonical product identity to construct further amplitude combinations with controlled framings, and seek a stable family carrying the required edge markings.
2. Develop a framing comparison for the Henneberg II move, accounting for the known failure of strict loop-lowering.
3. Develop the [candidate planar-duality comparison](../work/duality-route.md) and its relation to the new subdivision theorem. The [banana calculation](../work/banana-reduction.md) records an explicit disagreement with one parenthetical full-motive statement in the supplied Brown source; that disagreement remains localized and unresolved. No weight-seven theorem is claimed.
4. Compute a non-Tate cyclic representation and candidate amplitude realizations of its same-weight conjugates.

The literature search located no proof or counterexample to the selected proposition. This is a search outcome, not an exhaustive open-status theorem. The full goal remains active.
