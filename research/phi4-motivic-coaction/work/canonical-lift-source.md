# Canonical lift source

Date: 2026-11-15. The entry was reread in full before this batch. This note supports an explicit canonical lift for the tetrahedron K₄, rather than treating a numerical evaluation as a motivic identity.

## Productive route

A finite identity of formal periods obtained by algebraic substitutions, subdivision of integration chains, products, and relative Stokes relations maps to an identity of Brown’s realization-category periods. Thus an explicit rational-integral certificate for

\[
I_{K_4}=6\zeta(3)
\]

can prove

\[
I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)
\]

without first computing the entire relative motive, and without assuming injectivity of the numerical period map. The certificate must identify the original canonical framing and the final standard iterated-integral framing, and must encode every intermediate logarithm and integration by parts algebraically. This is a sufficient route; this source note alone is not that certificate.

The realization branch has completed [an explicit finite certificate](tetrahedron-integral.md), with every logarithm expanded as a rational path integral and both endpoint integrations replaced by unit-interval factors. The source below provides the precise framework used in [its canonical interpretation](tetrahedron-route.md).

## Formal relation

[Huber–Müller-Stach, *On the relation between Nori Motives and Kontsevich Periods*, arXiv:1105.0865v5](https://arxiv.org/html/1105.0865), Definition 0.1, defines effective formal periods from symbols

\[
(X,D,\omega,\gamma),\qquad
\omega\in H^d_{\mathrm{dR}}(X,D),\quad
\gamma\in H_d(X(\mathbb C),D(\mathbb C);\mathbb Q).
\]

The defining relations are linearity, functoriality under morphisms of pairs, and compatibility of connecting maps for triples Z⊂Y⊂X:

\[
(Y,Z,\omega,\partial\gamma)
=(X,Y,\delta\omega,\gamma).
\]

Products use the product pair, wedge product of forms, and cross product of chains. Theorem 2.6 connects this presentation with Nori’s period algebra. No injectivity conjecture is part of these defining relations.

For the present application, one can directly send each symbol to

\[
[H^d(X,D),\gamma,\omega]^{\mathfrak m}_{\mathcal H}.
\]

This map respects the relations: algebraic pullback and the connecting maps are morphisms of the corresponding Betti–de Rham realizations, and the comparison isomorphism respects them. Products are respected by Künneth. Therefore any finite identity established using these relations also holds in Brown’s category. The stronger identification with the Nori period torsor is useful background, but is not needed merely to establish this implication.

For the tetrahedron certificate, use the following implementation.

* Replace each logarithm by an explicit rational path integral, for example log(1+t)=∫₀¹ t/(1+st) ds for t>0. Products of logarithms then become products of intervals.
* Turn differentiation/integration-by-parts steps into identities of rational differential forms and relative connecting morphisms, or an explicit algebraic cylinder whose boundary gives the required difference.
* Work on a common resolution of graph closures when a rational substitution is not everywhere a morphism.
* Keep the total integrand when separately expanded terms diverge. A cancellation of divergent numerical integrals is not itself a formal-period relation.
* Control every introduced face and polar divisor. Vanishing of a boundary contribution must occur in the relative complex, rather than only after an unproved limiting operation.

These are concrete conditions on the certificate, not additional conjectures about the period map.

## Wheel result

[Bloch–Esnault–Kreimer, *On Motives Associated to Graph Polynomials*, arXiv:math/0510011](https://arxiv.org/pdf/math/0510011), Theorem 11.2, computes the absolute wheel cohomology as Q(3−2n). Theorem 12.4 identifies the physical differential form as a generator of its de Rham realization. The final paragraph of §9, following (9.11), explicitly leaves the suitable rank-two subquotient of relative cohomology unconstructed.

[Bloch, *Motives associated to graphs*, §9](https://www.math.uchicago.edu/~bloch/graph_rept/graph_rept061017.pdf), diagram (9.2), specifies the desired extension construction; immediately after (9.8), the text still leaves it unavailable even for W₃. Proposition 9.3 gives linear cohomology of boundary faces, which is useful geometric input but not the completed framed comparison.

Accordingly neither paper should be cited as already proving the canonical identity for K₄. They support the two-step extension strategy, while the explicit formal-integral strategy can bypass their unresolved relative-motive construction.

## Zig-zag result

[Brown–Schnetz, *Proof of the zig-zag conjecture*, §1.3](https://www.ihes.fr/~brown/ZigZag.pdf) distinguishes the proved evaluation from a desired motivic proof. The existence of the analytic all-loop zig-zag formula therefore does not justify identifying every canonical graph amplitude with the corresponding motivic single zeta value. An explicit formal-period certificate for K₄ would give a particular canonical lift, not an automatic lift of that entire series.

## Linear reducibility criterion

[Brown, *On the periods of some Feynman integrals*, arXiv:0910.0114v2](https://arxiv.org/html/0910.0114v2), supplies the following relevant ingredients.

| Location | Established statement | Use here |
| --- | --- | --- |
| Theorem 118 and Lemma 117 | Vertex width at most three implies matrix type, positivity and the specified unramified reduction condition. | Organizes a rational/polylogarithmic reduction. |
| Theorem 121 | Unramified linear reduction evaluates the stated integrals in the numerical MZV algebra. | Provides an evaluation algorithm; an explicit lift still needs its geometric relations retained. |
| Theorem 135 | Under the no-weight-drop hypothesis, the evaluation has the stated pure transcendental weight in the graded numerical algebra. | Does not alone supply a homogeneous canonical realization-period identity. |
| Theorem 140 and Remark 141 | Linear reducibility gives mixed Tate cohomology of the cubical relative model, using a Tate stratification. | Mixed Tate Hodge type alone does not identify the canonical physical frame with a particular MZV frame. |

## Face-map criterion

[Brown, *Notes on motivic periods*, arXiv:1512.06410v3](https://arxiv.org/html/1512.06410v3), Proposition 10.7, gives a useful alternative finite geometric target. In its normal-crossing setup, assume that each stratum satisfies

\[
H^j((D_I)_s)=0\qquad(j>n-|I|).
\]

Then for k≤m<n, the sum of relative face maps from strata of codimension n−m surjects onto W_k Hⁿ(X,D). Affineness of strata of the expected dimension is a sufficient hypothesis.

For K₄ one would take n=5 and m=4. If these vanishing conditions and triviality of the relevant simplex-framed face periods were established on the actual compactification, they would control the lower-weight part. This is a proposed finite calculation; neither condition has been verified in this source batch. The explicit rational/Stokes certificate is currently the more direct route.

## Research status

The source investigation found a rigorous framework used to promote the [completed finite integration certificate](tetrahedron-route.md) to the canonical identity. That new derivation awaits review. The search did not locate a ready-made theorem already supplying this identity in the selected full realization formulation. The wheel and zig-zag sources explain why their numerical or absolute-cohomology results alone cannot replace a framed argument.
