# Canonical position-space comparison

Date: 2026-11-15. Status: a complete recorded comparison argument and canonical completion consequence, awaiting independent review. The construction uses finite algebraic correspondences and explicit frames. It does not infer motivic identities from the known equality of numerical position-space and parametric integrals.

## Result

Put

\[
\mathbb T=-\frac{(\mathbb L^{\mathfrak m})^2}{4},
\qquad \operatorname{per}(\mathbb T)=\pi^2.
\]

Let $G$ be a nonexceptional primitive logarithmic graph with $N=2h$ edges and $h+1$ vertices. Fix one vertex at the origin and another at the quaternion $1\in\mathbb R^4$. Let $P_G^{\mathrm{pos},\mathfrak m}$ be the framed rational position-space integral over the other $h-1$ vertex positions, without a numerical $\pi^{-2}$ normalization in its measure. Then the construction below gives

\[
\boxed{I_G^{\mathfrak m}
=\mathbb T^{-(h-1)}P_G^{\mathrm{pos},\mathfrak m}.}
\tag{1}
\]

The right side is formed in the ambient realization-period ring, where the Tate period is invertible. Individual unnormalized position periods are not asserted to belong to Brown's fixed graph-period space.

If $\widehat G$ is a completed primitive four-regular graph, (1) and rational conformal inversion imply

\[
\boxed{I_{\widehat G\setminus v}^{\mathfrak m}
=I_{\widehat G\setminus w}^{\mathfrak m}}
\tag{2}
\]

for any vertices $v,w$. This is a statement about the canonical physical amplitudes. It does not identify the full graph-period spaces with arbitrary de Rham frames and does not prove their coaction closure.

## Projective position framing

Write $x_0=0$ and assign a four-vector $x_i$ to each remaining vertex. For an edge $e=ij$, set

\[
Q_e(x)=\|x_i-x_j\|^2.
\]

There are $4h$ coordinates altogether. The rational projective top form and real projective chain are

\[
\theta_G=\frac{\Omega_{4h}(x)}{\prod_{e\in E_G}Q_e(x)},
\qquad \mathbb RP^{4h-1},
\]

with the orientation making the numerical integral positive. Homogeneity holds because the denominator has degree $2N=4h$.

The real chain meets a polar quadric only at a collision $x_i=x_j$. Resolve the collision arrangement by blowing up the partial diagonals $\Delta_S$, where all vertices of a proper subset $S$ coincide. The usual nested-cluster charts give a common smooth model of these linear subspaces. Along the exceptional divisor for $S$, the volume has vanishing order $4(|S|-1)-1$ and the propagators internal to $S$ contribute order $-2e_G(S)$. Primitivity gives

\[
e_G(S)\leq2|S|-3,
\qquad
\operatorname{ord}_{E_S}(\theta_G)
=4(|S|-1)-1-2e_G(S)\geq1.
\tag{3}
\]

The collision of all vertices is absent from projective space, since $x_0=0$ and all coordinates cannot vanish simultaneously. In a real nested-cluster chart, the first nonzero relative displacement of each pair is a nonzero real four-vector. Its squared norm is positive. Thus the strict transforms of the polar quadrics avoid the lifted real chain after all collisions are resolved. Any orientation frontier created by the projective blowup is retained in the relative boundary; a closed lift is not assumed.

Consequently the proper transform of the real projective chain is compact in the complement of the strict polar locus, with boundary in the exceptional divisor. The pulled-back top form is regular there by (3). This defines an actual framed relative realization period, denoted $J_G^{\mathfrak m}$.

This boundary construction is essential. It avoids treating a convergent integral whose original real chain meets quadrics as if it were already an absolute cohomology period of their complement.

## Rational Feynman parameter map

For positive quantities $Q_1,\ldots,Q_N$, let

\[
S=\sum_i\alpha_iQ_i,
\qquad \sum_i\alpha_i=1,
\qquad
\beta_i=\frac{\alpha_iQ_i}{S}.
\]

The map is rational and is a bijection of positive simplex interiors. Its inverse and Jacobian are

\[
\alpha_i=\frac{\beta_i/Q_i}{\sum_j\beta_j/Q_j},
\qquad
\frac{d\alpha_1\cdots d\alpha_{N-1}}{S^N}
=\frac{d\beta_1\cdots d\beta_{N-1}}{\prod_iQ_i}.
\tag{4}
\]

The simplex period is the rational unit factor $1/(N-1)!$. Equation (4) is therefore a formal-period identity establishing the usual Feynman parameter formula. No exponential Schwinger integral is introduced.

For the graph quadrics, the matrix-tree theorem gives

\[
\sum_e\alpha_eQ_e(x)
=x^T(M_G(\alpha)\otimes I_4)x,
\qquad
\det M_G(\alpha)=T_G(\alpha),
\]

where $M_G$ is the reduced weighted vertex Laplacian and

\[
T_G(\alpha)=\sum_{\text{spanning trees }T}\prod_{e\in T}\alpha_e
\]

is the tree polynomial. On the positive simplex $M_G$ is positive definite.

## Algebraic quadric integration

The [quadric comparison](quadric-comparison.md) proves the needed parameter-dependent identity, including the frames. On the open where the leading principal minors are nonzero, write

\[
M=L\,\operatorname{diag}(d_1,\ldots,d_h)L^T
\]

with $L$ unipotent triangular and all entries rational in the parameters. Adjoin $r_i$ with $r_i^2=d_i$ and lift the positive simplex chain to the unique sheet with $r_i>0$. The projective linear change

\[
y=\bigl(\operatorname{diag}(r_i)L^T\otimes I_4\bigr)x
\]

sends the quadric to $\sum y_j^2$. Its determinant is

\[
\prod_i r_i^4=(\det M)^2,
\]

which is already rational on the original parameter space. Wedging with the top parameter form kills the differential terms in the change of variables that contain a parameter differential. Hence the total top form factors exactly into a base form divided by $(\det M)^2$ and the constant projective quadric form.

The constant framed projective quadric period is

\[
\Pi_h^{\mathfrak m}
=\left[\mathbb P^{4h-1}\setminus\{\textstyle\sum y_j^2=0\},
\mathbb RP^{4h-1},
\frac{\Omega_{4h}}{(\sum y_j^2)^{2h}}\right]^{\mathfrak m}
=\frac{\mathbb T^h}{(2h-1)!}.
\tag{5}
\]

The top cohomology of this quadric complement is the single Tate line $\mathbb Q(-2h)$; the square discriminant removes an Artin ambiguity. Calibrating the frame inside this known one-dimensional Tate realization gives (5). This limited calibration does not assume injectivity of the numerical period map for general graph periods.

The positive sheet of the finite cover pushes to the original parameter chain with multiplicity one. Its pulled-back base form therefore defines the same framed period, by functoriality. Thus the comparison is a relation between total periods after parameter integration, rather than only an equality of generic fiber periods.

### Boundary of the correspondence

The square roots can have zeros or poles on parameter faces. They are handled by normalizing the resolved parametric model in the finite function-field extension and taking a proper resolution. The closure of the positive sheet is compact over the original compact simplex chain, and its new frontier lies over relative boundary faces. A square root that has a pole is a rational function on this normalization; it does not remove the corresponding point of the proper model.

One can combine (4) and the congruence into a single algebraic correspondence. Its source is the finite cover of the tree-parametric simplex model times the constant quadric cycle. Its target is the resolved projective-position model times the $\beta$ simplex. On their dense positive domains the correspondence is bijective: from $(x,\beta)$ one recovers $\alpha$ by (4), takes the positive square roots, and obtains $y$ by congruence. The top forms agree by the displayed determinant and Jacobian identities.

Take a resolution of the closure of this correspondence in proper compactifications of both ends. The closure of its positive graph chain projects into the compact pole-avoiding chains at both ends. It therefore avoids both pulled-back polar loci. Enlarge the relative boundaries by the images of the added exceptional strata, as in [the common-pair argument](product-route.md); a global top form restricts to zero on those lower-dimensional strata. Both projections are now morphisms of pairs, their chains have the required multiplicity-one pushforwards, and their pulled-back top forms agree.

This gives the required equality of canonical frames across degenerate parameter faces. It does not use a splitting of a Leray spectral sequence or infer a total-period identity solely from the generic quadric cohomology.

## Return to Brown's parameter framing

Applying (4) and (5) to the same total period gives

\[
\frac{J_G^{\mathfrak m}}{(2h-1)!}
=\frac{\mathbb T^h}{(2h-1)!}
\left(\int_{\sigma}\frac{\Omega(\alpha)}{T_G(\alpha)^2}\right)^{\mathfrak m}.
\]

Reciprocal Cremona transformation on the parameter torus satisfies

\[
T_G(\alpha)=\left(\prod_e\alpha_e\right)\Psi_G(\alpha^{-1}).
\]

Because $N=2h$, the pullback of the projective form cancels precisely the square of this monomial factor. The inversion maps the positive projective simplex to itself; its de Rham and chain orientation signs cancel. Resolving the rational map identifies this tree-parametric framing with Brown's canonical $\Omega_G/\Psi_G^2$ framing. Consequently

\[
\boxed{J_G^{\mathfrak m}=\mathbb T^h I_G^{\mathfrak m}.}
\tag{6}
\]

No planar dual graph is required: $T_G$ is the tree polynomial of the same graph, used as an intermediate integral.

## Rational quaternion slice

Identify $\mathbb R^4$ with the rational quaternion algebra with basis $1,i,j,k$ and norm $N(u)=u\bar u=\sum_{j=0}^3u_j^2$. On the open where $N(x_1)\neq0$, use the rational map

\[
([u],y_2,\ldots,y_h)
\longmapsto[u,u y_2,\ldots,u y_h].
\tag{7}
\]

Its inverse is $[u]=[x_1]$ and $y_j=x_1^{-1}x_j=\bar x_1x_j/N(x_1)$. Thus it is an algebraic product isomorphism

\[
\mathbb P^3\setminus\{N(u)=0\}\ \times\ \mathbb A^{4(h-1)}
\longrightarrow
\{N(x_1)\neq0\}\subset\mathbb P^{4h-1}.
\]

On the real domain it is $\mathbb RP^3\times\mathbb R^{4(h-1)}$, with $y_0=0,y_1=1$. Left multiplication by $u$ has determinant $N(u)^2$, and the quaternion norm is multiplicative. It follows directly in a projective chart that

\[
\frac{\Omega_{4h}(x)}{\prod_eQ_e(x)}
\longmapsto
\frac{\Omega_4(u)}{N(u)^2}
\wedge
\frac{\prod_{j=2}^h d^4y_j}{\prod_{ij\in E_G}N(y_i-y_j)}.
\tag{8}
\]

The excluded real locus $x_1=0$ is one of the collision strata already in the relative-boundary construction. A common resolution of (7) therefore transports the framing, including its boundary at large affine $y_j$. Equivalently, use that resolution as the compactification defining the position-space rational integral. The constant factor in (8) is $\Pi_1^{\mathfrak m}=\mathbb T$, so

\[
J_G^{\mathfrak m}=\mathbb T P_G^{\mathrm{pos},\mathfrak m}.
\tag{9}
\]

Equations (6) and (9) prove (1). This slice uses no polar-coordinate square roots or integration over a rotation group; it is the explicit rational quaternion map (7).

## Completion invariance

Complete a nonexceptional target graph by adjoining a vertex $\infty$ to its four trivalent vertices. The completed graph is four-regular. In position space, assign the value $1$ to a propagator incident to $\infty$, so its deletion gives exactly the rational form used above.

Fix another vertex at $0$ and a third at $1$. Apply quaternion inversion to all $h-1$ remaining coordinates:

\[
y_i\longmapsto y_i^{-1}=\bar y_i/N(y_i).
\]

It fixes $1$, exchanges $0$ and $\infty$, and satisfies

\[
N(y_i^{-1}-y_j^{-1})
=\frac{N(y_i-y_j)}{N(y_i)N(y_j)},
\qquad
\det D(y\mapsto y^{-1})=N(y)^{-4}.
\]

The quaternion inversion has positive real Jacobian: quaternion conjugation and radial inversion each reverse orientation in four dimensions, so their product preserves it. At each integrated vertex, the completed degree is four. The four norm factors from its transformed incident propagators cancel the Jacobian. A missing edge to the old $\infty$ becomes exactly the appropriate propagator to the new $0$; an old edge to $0$ becomes a missing edge to the new $\infty$. The factors on an edge between fixed anchors equal one.

Thus the position-space form and real chain for deleting $\infty$ are carried rationally to those for deleting $0$. On a common resolved pair the transformed top forms agree and the relative chains push forward with degree one. The canonical position periods are equal, and the common factor $\mathbb T^{-(h-1)}$ in (1) gives (2).

Any two deleted vertices can be chosen as $0,\infty$, with a third as $1$. Every decompletion is primitive by the completed cut criterion in [graph-route.md](graph-route.md). Hence the comparison applies throughout a completed primitive class.

The bubble can be treated separately: its canonical period is the unit, as established in [realization-route.md](realization-route.md). The argument above addresses the simple nonexceptional class, where the completion and three distinct anchors have the stated form.

## Evidence and limitation

The algebraic identities underlying (4), (7), (8) and inversion are reproduced by [position_space.py](position_space.py), with [retained output](position-space.json). The script checks explicit finite-dimensional formulas; the argument above supplies the general graph and framing statement. The parameter-dependent pure-quadric comparison is proved separately in [quadric-comparison.md](quadric-comparison.md).

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/position_space.py
```

The same comparison supports the explicit [balanced four-port twist](twist-route.md), whose quaternion change of variables is recorded separately. Both completed graphs are assumed primitive there.

The familiar numerical representations and completion identity appear in Schnetz, [*Quantum periods: A census of φ⁴-transcendentals*, §2.2–2.4](https://arxiv.org/html/0801.2856v2). Here they serve as context and a normalization comparison. The canonical conclusion rests on the displayed algebraic correspondences, the collision-boundary construction, and the known Tate cohomology of the constant quadric, rather than on those numerical identities alone.

The new result permits canonical amplitude equality within a completion class and allows rational position-space transformations to be transported to the selected framing. It does not prove that all graph de Rham periods are physical amplitudes, identify the full graph motives of decompletions, or establish the main coaction conjecture. The proposed comparison and completion proof await independent review.
