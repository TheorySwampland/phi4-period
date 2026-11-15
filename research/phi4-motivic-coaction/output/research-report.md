# Research result

Updated: 2026-11-15. The general proposition remains unresolved. [ENTRY.md](../ENTRY.md) has been read in full at each resumption. The exact scope of [Physics Atlas #8](../input/08-phi4-motivic-coaction.md) is preserved: the rational linear span of canonical primitive φ⁴ amplitudes, acted on by Brown's full constant cosmic Galois group.

The recorded canonical evaluations now include \(I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)\) and \(I_{W_4}^{\mathfrak m}=20\zeta^{\mathfrak m}(5)\). With the two-sum construction, they give the full-coaction-stable subalgebra \(\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]\subseteq V\). A separate algebraic position-space comparison supplies canonical completion and balanced twist identities. These new derivations await independent review. The remaining general problem is to realize the coaction coefficients and extension classes of arbitrary physical amplitudes inside the same linear span, including the non-Tate sector.

## Result and evidence

| Result | Evidence | Status |
| --- | --- | --- |
| Canonical tetrahedron and four-spoke-wheel evaluations; \(\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]\subseteq V\), stable under the full group | [Tetrahedron certificate](../work/tetrahedron-route.md), [wheel certificate](../work/wheel-four-route.md), and two-sum construction | Complete recorded arguments, awaiting review; no numerical period injectivity assumed |
| Every conjugate of Hodge weight at most two already lies in the target span | Brown's theorem gives \(W_2\mathcal H^{\mathfrak m}_{0,0}=\mathbb Q\); the canonical bubble amplitude is \(1\) | Unconditional consequence of the supplied source |
| Apart from the bubble, the graph class is exactly the maximum-degree-four Laman circuit class | Direct sparsity proof; Berg–Jordán admissible-node theorem; direct two-separator proof | Complete graph-theoretic derivation |
| Every such graph reduces to copies of \(K_4\) by inverse Henneberg II moves and two-sum splitting, staying inside the graph class | [Graph reduction](../work/graph-route.md) | Graph theorem; motivic inheritance is a separate problem |
| The 248 eight-loop graph candidates reduce to at most 31 additional non-product representatives under the recorded moves | [Original census](../work/graph-enumeration.json), [factorization](../work/completion-reduction.md), and [canonical move calculation](../work/amplitude-orbit.md) | 49 completion classes, 36 relation components, five with product representatives; no independence or exhaustive-identity claim |
| The first mixed-weight example splits into weights 10 and 11, and a 16-dimensional MZV model is stable under the full mixed-Tate action | Explicit rational derivation and [calculation output](../work/period-weight-split.json) | Conditional on the chosen tabulated MZV model; canonical graph-lift transfer remains open |
| Canonical amplitudes multiply under a two-sum; suitable marked edges keep the result in the φ⁴ class | Explicit rational substitution and relative-cohomology comparison in the [product argument](../work/product-route.md) | Complete recorded argument, awaiting independent review |
| Canonical completion and balanced four-port twist identities | [Position-space comparison](../work/position-space-route.md), [quadric comparison](../work/quadric-comparison.md), and [twist calculation](../work/twist-route.md) | Explicit algebraic framing transport for physical amplitudes; no assertion about all de Rham classes |
| All canonical zigzag monomials and their products with up to two copies of a selected \(P_{6,3}\) amplitude lie in \(V\) | [Marked-family proof](../work/marked-product-route.md), exact source edge lists, and explicit product graphs | Complete recorded deduction from the product identity; no general zigzag zeta lift asserted |
| Every zigzag has a canonical loop-insertion formula with a moving rectangle kernel | [All-loop local correspondence](../work/zigzag-canonical-route.md) and [explicit five-loop instance](../work/zigzag-five-integral.md) | Canonical recurrence established; the general zeta evaluation remains open here |
| The six-loop signed relation reduces to a specified combination of finite ladder moments and a contact term | [Moment and rational-kernel construction](../work/six-loop-relation-route.md) | The remaining zero identity is explicitly stated but unproved |
| Henneberg reduction has a rank-four system and an explicit coupled boundary interval | [Coefficient mechanism](../work/henneberg-coaction-route.md) and [boundary diagram](../work/henneberg-boundary-route.md) | One exceptional fiber is the unit; the parent normal jet must not be mistaken for a coaction coefficient |
| The affine three-edge banana contains canonical \(\zeta^{\mathfrak m}(2)\), outside its ordinary graph-period space | [Explicit form, residue and localization criterion](../work/low-weight-route.md) | Obstructs a naive affine-to-projective low-weight argument; not a counterexample to the target |
| The actual modular simplex is transported through its first four edges; the final K3 residue is separately explicit | [First-four-edge transport](../work/modular-simplex-route.md) and [reduced Kummer/K3 model](../work/modular-framing-route.md) | Seven intervening reductions still need the logarithmic paths and boundary data |
| A common toric model gives a candidate framed planar-duality comparison | [Duality derivation](../work/duality-route.md), including a proper relative-modification lemma | Candidate pending review; a localized source discrepancy remains |
| Edge subdivision has a genuine motivic comparison theorem | Tapušković, Proposition 3.3 and Corollary 3.4, catalogued in the [literature record](../work/literature-route.md) | Published bridge; subdivision leaves the target primitive graph class |

Hodge weights in Brown's bottom-weight theorem are twice the usual MZV weights. The MZV-model calculation and subdivision theorem cannot be combined into a proof by treating evaluated numbers as canonical motivic amplitudes.

## Canonical evaluation and an infinite stable family

The [tetrahedron certificate](../work/tetrahedron-integral.md) starts with the exact Kirchhoff polynomial and the canonical positive projective simplex. It uses rational substitutions to extract unit interval factors, writes every logarithm as an explicit rational path integral, and uses finite shuffle decompositions. The final form and chain are the standard convergent iterated integral for \(6\zeta^{\mathfrak m}(3)\). No infinite-series evaluation or endpoint regularization is needed. The [source note](../work/canonical-lift-source.md) explains why these finite formal-period relations map to Brown's realization category.

The [wheel certificate](../work/wheel-four-route.md) splits the amplitude into two equal rim sectors and a central sector. Explicit rational paths give the central sector \(2\zeta^{\mathfrak m}(5)\); a finite logarithmic kernel calculation gives each rim sector \(9\zeta^{\mathfrak m}(5)\). Its one compact Stokes step has an explicitly zero endpoint form. Convergent cubical identities finish the weight-five reduction.

Iterated marked two-sums represent \((I_{K_4}^{\mathfrak m})^a(I_{W_4}^{\mathfrak m})^b=6^a20^b(\zeta^{\mathfrak m}(3))^a(\zeta^{\mathfrak m}(5))^b\) by primitive graphs at loop order \(2a+3b+1\); the bubble supplies the constant. Both single-zeta coactions retain their full Tate characters and have only the same zeta and the unit on the motivic side. Their polynomial algebra is therefore stable. The complete canonical amplitude span through four loops is also stable. These results do not classify all bounded-weight graph periods or settle the all-loop conjecture.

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

The [coefficient calculation](../work/henneberg-coaction-route.md) identifies the exact cancellation \(p^{-1}d\log R_p+q^{-1}d\log R_q+r^{-1}d\log R_r=0\), with \(R_p=(p+q)(p+r)/(AC)\), cyclically. The universal decoration is a rank-four Kummer system over seven linear divisors in reciprocal coordinates. Its positive box model has logarithmic monodromy coefficients vanishing on the corresponding branch hyperplanes. This does not determine the integrated Galois action: a concrete core boundary makes the bare coefficient \(\int\Omega_K/(Ap)\) diverge. The fixed-interval pencil \(p\Omega_K\,ds/[A(AC+sp^2)]\) retains the cancellation and specifies the next relative-boundary calculation.

The [new boundary diagram](../work/henneberg-boundary-route.md) resolves a terminal-edge face explicitly. Its exceptional pair is \((\mathbb A^1,\{0,1\})\), carrying the canonical unit. Rational interval partitions match the collapsed sectors to the parent graph's first normal density. The physical form is regular there and has zero Poincaré residue; the normal coefficient is not a new Galois conjugate. At generic \(A=0\), a binary-entropy Kummer extension survives, and its global Betti continuation and face assembly remain to be constructed.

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

This isolates the new eight-loop direction and explains why the failure of loop-lowering does not itself refute full coaction closure. The [period route](../work/period-route.md) constructs the complete 16-dimensional certificate, including the weight-torus action. Every selected product type now has a canonical graph realization. The tetrahedron and wheel evaluations transfer eight directions within the recorded proofs: \(1,\zeta_3,\zeta_5,\zeta_3^2,\zeta_3\zeta_5,\zeta_3^3,\zeta_5^2,\zeta_3^2\zeta_5\), where \(\zeta_n=\zeta^{\mathfrak m}(n)\). The other generator evaluations remain open here; this is not an exhaustive weight classification.

## Canonical graph relation

The [position-space bridge](../work/position-space-route.md) proves the framed identity \(I_G^{\mathfrak m}=\mathbb T^{-(h-1)}P_G^{\mathrm{pos},\mathfrak m}\), with \(\mathbb T=-(\mathbb L^{\mathfrak m})^2/4\). It uses a rational Feynman-parameter simplex map, a finite algebraic cover for quadratic congruence, a constant Tate quadric period, and a rational quaternion slice. Collision blowups have positive form valuation by primitivity and supply compact pole-avoiding chains. Conformal inversion then transports canonical amplitudes between all decompletions of a completed primitive graph. A balanced quaternion map on a four-port piece gives the [twist identity](../work/twist-route.md).

Completion exposes a three-vertex separator as a two-vertex product splitting in a suitable decompletion. The [census reduction](../work/completion-reduction.md) initially leaves 41 eight-loop classes without such a separator. Applying the [recorded balanced twists and amplitude planar dualities](../work/amplitude-orbit.md) produces 13 further canonical relations: the 49 completion classes form 36 connected components, five with product representatives, leaving at most 31 additional candidates. All six-loop completion classes remain separate under this move list, so it does not supply the required additive six-loop relation. No independence or exhaustive classification of period identities is asserted.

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

## Next canonical evaluation

The [zigzag correspondence](../work/zigzag-canonical-route.md) proves, for every loop order, a finite canonical insertion formula with kernel

\[
F(X,Y)=\int_0^X\!\int_0^Y\frac{dx\,dy}{x+y+xy}.
\]

Its two arguments are ratios of three marked edge parameters of the preceding zigzag. This is a moving-kernel identity, not a scalar recurrence on already evaluated periods. A concrete nested rational integral for \(Z_5\) is recorded. The known numerical value \(441\zeta(7)/8\) has not been promoted to a canonical identity. A second route has a finite angular reduction of the append convolution to a complex logarithmic kernel; its coefficient-valued Green–Stokes pairing and collision specialization remain open.

For the [six-loop relation](../work/six-loop-relation-route.md), exact canonical graph identifications give \(P_{6,4}\) as the fourth moment of a one-loop triangle function and \(P_{6,3}\) as a mixed triangle/two-loop-ladder moment. Both functions now have positive rational kernels. A framed contact calculation gives \(\mathcal A-\mathcal B/2=P_3P_4\), reducing the desired identity to the explicit, still-unproved zero combination \(M+16L-12\mathcal A+6\mathcal B\). The combined gradient numerator must be kept intact; splitting it creates divergent doubled-propagator terms.

## Non-Tate target

The first modular graph \(P_{8,37}\) is a concrete next target because its absolute de Rham framing has a non-Tate contribution. A full test needs its relative realization, the quotient visible to the simplex Betti class, and the orbit of the canonical integrand. Point counts and Hodge types alone do not provide that orbit.

The [non-Tate route](../work/non-tate-route.md) gives a conditional rank obstruction: a stable amplitude span with nonzero image in an irreducible representation must span that entire representation. A rank deficit at finitely many loops would only disprove finite-loop closure; the original proposition allows amplitudes at every loop order.

The [modular calculation](../work/modular-framing-route.md) supplies an explicit local target. The reduced differential has kernel \(\log(1+J/D)/J\), with \(J=b(a+c)(ac+b)-a(b+c)(c+1)\); logarithmic monodromy exposes the K3 two-form. The positive reduced domain lies away from the residue divisor. Exact discrepancies in source displays are recorded with a corrected substitution, without re-auditing the cited Hodge theorem.

The [new simplex transport](../work/modular-simplex-route.md) starts from the actual canonical \(G_8\) amplitude. Its first triangle maps to three positive Kummer sectors, and the fourth edge produces three convergent fixed-square models over a twelve-edge core. Exact forest data verify all 3785 spanning-tree monomials. The bare denominator \(D_3=rk\) drops the moving logarithmic interval and consequently has a divergent positive integral where the actual sector decays quadratically. The seven further reductions must carry those square/extension data; the original simplex cannot be replaced by the bare denominator's chain.

## Low-weight obstruction

The [low-weight calculation](../work/low-weight-route.md) gives an affine banana form equal to canonical \(\zeta^{\mathfrak m}(2)\), although its ordinary graph-period space is rational. Its nonzero iterated residue occurs on newly removed affine hyperplanes. Higher relative cohomology of small graph strata also contributes Tate classes invisible in their ordinary top-degree graph motives.

Classifying small ordinary graph periods therefore does not by itself prove the proposed weight-four or weight-seven bounds. The note gives the localization-kernel condition after quotienting Betti-invisible classes. A [worked six-face gluing](../work/weight-four-kernel-route.md) now exhibits the required distinction: its weight-four Tate line survives the incidence matrices but lies in the ambient-image subobject and is annihilated by the canonical boundary Betti class. The framed quotient is exactly \(\mathbb Q(0)\). This complete toric block does not cover arbitrary non-toric graph-face assemblies.

## Continuation

The strongest directions from this batch are geometric rather than a larger numerical census:

1. Reduce the six-loop combined zero form, or the explicit \(Z_5\) nested kernel, to finite framed relations. For an all-loop zigzag proof, construct the coefficient-valued Green–Stokes pairing and its collision specialization.
2. Assemble the explicit Henneberg unit-face maps across higher-codimension intersections and handle the surviving \(A=0\) Kummer residue with its transported Betti path. Normal jets alone are not coaction coefficients.
3. Compute a non-toric small-face gluing and its full Betti-invisible subobject, then seek an incidence-compatible general weight-four localization map. No all-graph weight-seven theorem is claimed.
4. Continue the modular graph's three fixed-square models through the remaining seven reductions to the Kummer/K3 target, retaining all sectors and boundary paths.

The literature search located no proof or counterexample to the selected proposition. This is a search outcome, not an exhaustive open-status theorem. The full goal remains active.
