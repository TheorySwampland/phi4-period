# Zigzag specialization assembly

## Exact compatibility statement

The collision comparison in [zigzag-collision-route.md](zigzag-collision-route.md) can be composed with a genuine equality of the specified graphical and word **family** periods on a punctured algebraic parameter curve. Once that family equality is supplied by actual relative morphisms and homotopies over the curve, a second graph-versus-word comparison of their new vertical components is not required: nearby cycles preserve the existing diagram.

This statement does not apply to a collection of fixed-point matrix-coefficient equalities, and still less to pointwise numerical equality. The new [kernel-chain](zigzag-kernel-chain.md) and [moving-Green](zigzag-moving-green.md) arguments are written with a fixed nonreal final target. Their use in this assembly requires the base compatibility specified below. This note records the exact assembly criterion and does not assert that every part of that family construction has already been written out.

## Parameter curve

Choose the rational collision tangent used in the collision note, for example

\[
Z=it,\qquad S=-it,\qquad t>0.
\]

Work over a punctured algebraic curve $C$ over $\mathbb Q(i)$ on which all graph, word, coefficient and auxiliary models are defined; remove other exceptional parameter values if necessary. Denote their actual relative complexes by $\mathcal G_n$, $\mathcal W_n$, and the finite intervening comparison complexes.

The needed input is a finite diagram over $C$ with the following properties:

* Its maps are morphisms of relative realization complexes over $C$, or the specified relative-cochain homotopies between such maps.
* Its de Rham sections are the actual graph form and the finite word expression, including the factor $(Z-S)^{-1}$ for the graphical function.
* Its Betti chains form the chosen sections along the positive parameter ray, with the transported orientations and coefficient systems.
* The vanishing of all additional comparison-boundary slots is an identity in this family diagram, after taking its stated minimal Betti-visible quotients where needed.

This is stronger than obtaining an equality separately after specializing $Z$ to each numerical point.

## Functorial assembly

Apply algebraic nearby cycles along $t=0$, after a finite unipotent base change when necessary, with the positive tangent specifying the Betti nearby fiber. The same functor is applied to every complex, morphism and homotopy in the finite diagram. Functoriality preserves the diagram and its cochain identities; it does not require every comparison map to extend as a nonsingular morphism of the original compactifications at $t=0$.

On the de Rham side, use the logarithmic extension and the expansion of the actual section in that extension. If a displayed section contains a rational pole in $t$, retain its Laurent and logarithmic expansion; do not specialize its numerator and denominator separately.

In particular, if

\[
f_n^{\mathfrak m}(t)=\frac{g_n^{\mathfrak m}(it,-it)}{2it},
\]

then its finite regularized value is the coefficient

\[
\frac1{2i}
[t^1(\log t)^0]\,g_n^{\mathfrak m}(it,-it).
\tag{1}
\]

This is the first normal jet followed by tangential constant-term extraction. It is not the zero-order fiber of the numerator. The word-side calculation in the existing coefficient notes uses precisely this distinction.

Because the family equality is preserved in the logarithmic nearby diagram, the two sides have the same coefficient (1). The graph side is identified with the actual merged graph amplitude by the collision note's positive-cluster comparison:

\[
\operatorname{sp}_{+0}f_n^{\mathrm{can},\mathfrak m}
=I_{Z_n}^{\mathfrak m}.
\]

The word side is the finite $S^{\mathfrak m}$ or $\widehat S^{\mathfrak m}$ coefficient extracted in [zigzag-motivic-coefficient.md](zigzag-motivic-coefficient.md). Thus the all-loop coefficient formula follows **if the family-diagram input above has been established**.

Extra vertical nearby components may occur. They are retained by the functor on both sides. The graph-side positive exponent proves their zero contribution in the graph frame, while equality in the specialized diagram transports that framed conclusion to the word side. There is no separate requirement to declare their full cohomology zero.

## What remains to state in the finite-chain proof

The displayed kernel and moving-Green formulas are rational in the final target coordinates $Z,S$, and their differential identities can be read relative to that base. This makes a family construction plausible, but rational dependence alone is not the complete assertion needed above.

For a final all-loop claim, the finite-chain proof should explicitly state that its common resolutions, coefficient realizations, Betti gluing and boundary homotopies are constructed over the same punctured algebraic parameter curve. The cluster estimates proved with fixed $\operatorname{Im}Z>0$ suffice for the interior comparison over that curve; they need not be uniform as $t\to0$ if the result is already an equality of the specified admissible family periods. Nearby cycles then supplies the boundary extension functorially.

Conversely, if those arguments only produce individual fixed-target periods without their common family maps, the collision lemma controls only the graph side. It cannot promote those pointwise equalities to a word-side collision statement. That distinction is the remaining assembly condition recorded here.

## Batch endpoint

This note is the final compatibility finding of the batch, stopped at Owner's compute-budget instruction. No new checks or further construction were run. It supplies the exact functorial implication and identifies the family-diagram statement that must be present before treating the all-loop canonical zigzag evaluation as complete.
