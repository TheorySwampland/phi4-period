# Zigzag Green–Stokes comparison

## Result and limit

This batch completes three framed components of the proposed canonical zigzag proof:

* The [finite coefficient Green identity](green-coefficient-theorem.md), including the actual twisted Betti chain and all four puncture boundary contributions.
* The [canonical graphical base](zigzag-base-route.md), obtained from the rational position triangle by an explicit Stokes primitive.
* The [canonical collision specialization](zigzag-collision-route.md), whose relevant vertical components have strictly positive logarithmic order.

The [coefficient calculation](zigzag-motivic-coefficient.md) proves that the finite Brown–Schnetz numerators satisfy the formal monodromy, reflection and local-order hypotheses of the Green identity. These are new recorded derivations awaiting review.

One substantive step remains before asserting the all-loop canonical zigzag formula: the comparison of the actual total graph/word diagrams through successive outer integrations. The issue is now isolated to a boundary cone, with a minimal counterexample showing why generic affine-fiber bounds alone do not remove it. The all-loop formula and the canonical $441\zeta^{\mathfrak m}(7)/8$ value for $Z_5$ therefore remain unproved here.

The subsequent [first-append calculation](zigzag-first-append.md) closes the first instance of that total comparison. It retains the original Dirichlet logarithm, the explicit parameter-cylinder homotopy, and finite flag models for all its joint corners. It identifies $f_{20}=F_2$ and its anchor-reflected partner $f_{21}$ as canonical families. No induction through every later append, or through the separate six-loop outer moment, is inferred from that result.

## Actual coefficient identity

Use independent algebraic coordinates $w,\xi$ on
$(\mathbb P^1\setminus\{0,1,\infty\})^2$ and the anti-diagonal Betti chain $\xi=\bar w$. Let

\[
g(w,\xi)=[E,\beta,v]^{\mathfrak m}
\]

be a finite word-system expression with constant framed coefficients. Suppose it is formally single-valued, antisymmetric under $w\leftrightarrow\xi$, and has the nonnegative local-power logarithmic expansions of a finite iterated integral.

Formal single-valuedness is enough to glue the coefficient. Restrict $E$ to the smallest connection subobject containing $v$. The matrix-coefficient identity

\[
[E,\beta-\gamma\beta,v]^{\mathfrak m}=0
\]

forces $\beta-\gamma\beta$ to annihilate that subobject by the period-torsor cyclic-subobject lemma. Hence $\Gamma\otimes\beta$ is a genuine twisted Betti chain, rather than a numerical scalar function used as a substitute for a chain.

Adjoin the Kummer coefficient

\[
\kappa=\log((w-z)(\xi-\zeta)),
\qquad \zeta=\bar z
\]

on the specified real region. The explicit coefficient one-form

\[
\eta=\kappa\,\nabla_\xi v\,d\xi
+v\,\frac{dw}{w-z}
\]

satisfies

\[
\nabla\eta
=\kappa\,\nabla_w\nabla_\xi v\,dw\wedge d\xi.
\tag{1}
\]

The extra first-derivative terms cancel exactly. Equation (1) expands into a finite rational relative-cochain identity in the truncated word/auxiliary-path model.

The boundary computation is explicit:

| Boundary | Normal model and framed contribution |
| --- | --- |
| $w=0$ | With $t=\rho u$, $\xi=\rho/u$, formal monodromy makes the order-zero logarithm polynomial radial, and antisymmetry kills its framed coefficient. The remaining finite word paths carry a positive power of $\rho$. |
| $w=1$ | The same calculation in $t=w-1$, $\tau=\xi-1$. |
| $w=\infty$ | Use $t=1/w$, $\tau=1/\xi$. The additional Green logarithm raises only the finite logarithm degree. Positive order remains. |
| $w=z$ | The coefficient system is regular. The first term of $\eta$ has a factor $\rho\log\rho$; the second restricts to $v(z,\zeta)\,du/u$. The hole orientation gives $-\mathbb L^{\mathfrak m}g(z,\zeta)$. |

Positive-order logarithms vanish by a finite algebraic corner calculation: expand $\log^j\rho$ as ordered rational paths and use

\[
\rho=u_0u_1\cdots u_j,\qquad
t_\ell=u_\ell\cdots u_j.
\]

On each face above $\rho=0$, either the coefficient vanishes or the pulled-back form contains the normal differential and restricts to zero. This is a boundary-map computation, not a numerical decay inference.

Consequently,

\[
\boxed{
g(z,\zeta)=
-\frac1{\mathbb L^{\mathfrak m}}
\left[
\int_\Gamma
\kappa\,\partial_w\partial_\xi g(w,\xi)
\,dw\wedge d\xi
\right]^{\mathfrak m}.}
\tag{2}
\]

The finite coefficient theorem proves (2) for the specified total word model. Nonzero vectors in the full boundary object are allowed if their specified Betti matrix coefficient is zero; one may instead pass to the minimal Betti-visible quotient. Additional complex exceptional components not meeting the lifted chain need not have zero cohomology.

## Canonical base and collision

The new base certificate begins with the normalized rational position triangle and gives

\[
f_2^{\mathfrak m}(z,q)=
\left[
\int_0^\infty
\frac{d\beta}{(\beta+z)(\beta+q)}
\log\frac{(1+\beta)(\beta+zq)}
{\beta(1-z)(1-q)}
\right]^{\mathfrak m}.
\]

For $g=(z-q)f_2$, an explicitly displayed $\beta$-primitive proves

\[
\partial_z g
=\frac{\log(zq)}{z-1}
-\frac{\log((1-z)(1-q))}{z}.
\]

The companion derivative and the identically zero framing at $z=q=1/2$ identify the base numerator with

\[
2(\operatorname{Li}_2^{\mathfrak m}(z)
-\operatorname{Li}_2^{\mathfrak m}(q))
+\log^{\mathfrak m}(zq)
\log^{\mathfrak m}\frac{1-z}{1-q}.
\]

The comparison is implemented by a simultaneous finite parameter cylinder
$z_\lambda=\tfrac12+\lambda(z-\tfrac12)$,
$q_\lambda=\tfrac12+\lambda(q-\tfrac12)$.
It retains the actual homotopy to be carried into later integrations.

The endpoint collision has a separate framed proof. Split an anchor of a primitive logarithmic graph into $0$ and $t\nu$. Every relevant new vertical cluster with $k$ integrated vertices has at most $2k-1$ internal propagators. Its logarithmic coefficient therefore has the factor

\[
\rho^{4k-2e},\qquad4k-2e\ge2.
\]

On the relevant real-chain model its vertical restriction and residues are zero. A central-to-nearby diagram, with vertical components included in the relative boundary, transports the de Rham frame and the multiplicity-one main Betti chain. Betti-invisible complex components are not claimed to disappear from the full nearby object.

This proves the tangential specialization of the canonical graphical family to the merged canonical graph amplitude. For the sequential zigzag graph, the merged graph with its constant $01$ edge is the planar dual of $Z_n$; the canonical distinguished-form duality applies without imposing a valence restriction on that intermediate graph.

## Formal endpoint coefficient

The arithmetic part of the source proof is now independently specified in the motivic MZV ring. It uses shuffle, tangential regularization, path reversal, Brown's proved motivic Hoffman evaluation, and finite binomial algebra. The unevaluated singular Hoffman series cancels by an exact factorization.

Once the total comparison is supplied, no numerical L'Hôpital argument is needed at $z=0$. For the relevant word $v=1u1$,

\[
\partial_z F_v=\frac{F_{1u}}{z-1},
\qquad
\partial_\xi F_v=\frac{F_{u1}}{\xi-1}.
\]

Take the first normal jet of
$(F_v-F_{\widetilde v})/(z-\xi)$ on the positive collision tangent, then its tangential constant term. The nonempty iterated paths have zero regularized constant term at $0$; the remaining terms are exactly the specified $S^{\mathfrak m}$ or $\widehat S^{\mathfrak m}$ coefficients. This yields the rational coefficient

\[
c_n=
4\frac{(2n-2)!}{n!(n-1)!}
\left(1-\frac{1-(-1)^n}{2^{2n-3}}\right).
\]

This coefficient calculation is available. It is not yet a canonical graph evaluation, because the total-comparison condition below has not been established.

## Total comparison is not fiber equality

Let $S$ be the open outer-parameter region, $\bar S$ a compactified/resolved base, and $\Sigma=\bar S\setminus S$ its boundary. An incoming graph determines an actual total relative complex and chain. Its restriction over $S$ gives a coefficient complex, while the word construction gives another finite coefficient model.

To iterate (2), one needs the finite comparison maps or cochain homotopies between those models to extend through all joint boundary strata when the new outer variables are integrated. Equality of their generic fiber matrix coefficients does not supply this extension.

One attempted shortcut was to place the fibers and base in affine good pairs and argue that top-degree Leray cohomology has only one entry. That argument is valid only after the actual boundary extension has been identified. It fails in general before that identification.

The minimal example is

\[
j:\mathbb G_m\hookrightarrow\mathbb A^1.
\]

Both varieties are affine, and the generic fiber has dimension zero. Nevertheless,

\[
R^1j_*\mathbb Q
\]

has the Tate stalk $\mathbb Q(-1)$ at $0$. The class
$H^1(\mathbb G_m)=\mathbb Q(-1)$ comes from the boundary row, not from degree-zero fiber cohomology over the whole base. The actual preimage of $\{0\}$ is empty, so declaring it a relative base face does not remove that row. In contrast,

\[
H^1(\mathbb A^1,j_!\mathbb Q_{\mathbb G_m})=0.
\]

Thus replacing the actual extension by extension by zero can erase a real framed Tate contribution.

The exact missing condition is a clean comparison between the actual total relative pushforward and the chosen extension of the coefficient model. Its cone, supported on $\Sigma$, must have zero contribution for the specified total de Rham and Betti frames. The [total-comparison note](zigzag-total-comparison.md) states the conditional affine criterion and the supported cone explicitly. Neither affineness nor numerical convergence alone proves this framed vanishing.

This is the same type of obstruction exposed independently in [theta-duality-route.md](theta-duality-route.md): exchanging extension by zero and derived direct image can retain nonzero correction groups even when the open comparison is correct. The two correction complexes are not identified with one another. Their common implication is that the actual boundary morphism and its framed contribution must be retained.

## First joint-corner datum

The base certificate identifies a concrete first corner that any induction must carry. Set

\[
\beta=\rho B,\qquad z=\rho Z,\qquad q=\rho Q.
\]

Then its logarithm argument satisfies the exact identity

\[
R(\rho B)-1
=\rho\,
\frac{(B+Z)(B+Q)}
{B(1-\rho Z)(1-\rho Q)}.
\]

The logarithm can therefore be represented by a fixed unit-interval rational form with an explicit factor $\rho$. Since

\[
k(\rho B)
=\frac{Z-Q}{\rho(B+Z)(B+Q)},
\qquad d\beta|_{\rho=\mathrm{const}}=\rho\,dB,
\]

the actual weighted base integrand $k\log R\,d\beta$ has positive normal order on this corner.

The Stokes primitive itself has order-zero logarithmic pieces. Its full parameter one-form, and its behavior at all further joint corners, must therefore be retained. It is not legitimate to discard that information after recording only the resulting base fiber equality. The preceding calculation is one explicit row of the required boundary analysis, not a proof of the entire induction invariant.

## Current consequence

The coefficient-valued Green–Stokes identity, the base comparison, the motivic coefficient identities and the framed collision lemma are substantive completed components. They remove the former numerical-uniqueness and numerical-endpoint arguments at their respective levels.

The remaining task is narrower and testable: construct, for each append step, a finite comparison of the actual total graph and word complexes whose supported boundary cone is invisible to the transported frame. The existing rational insertion and concrete $Z_5$ nested kernel remain alternative direct routes.

Until that total comparison is established, this exploration does not enlarge the proved stable algebra beyond
$\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]$.
