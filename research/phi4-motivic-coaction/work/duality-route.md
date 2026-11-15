# Planar duality route

## Status

This is a candidate derivation of a framed realization isomorphism for planar dual massless graphs, extending the calculation in [banana-reduction.md](banana-reduction.md). It is pending review, especially because its banana specialization conflicts with Brown's parenthetical description of the full three-edge banana motive. The graph-period conclusion in that special case agrees with Brown. No bounded-weight or all-loop coaction theorem is claimed from this derivation.

The candidate statement is as follows. Let $G$ be a finite connected planar graph without loops or bridges, and let $G^\vee$ be its planar dual with corresponding edge labels. Then the relative graph realizations $M_G$ and $M_{G^\vee}$ are isomorphic, with their positive-simplex Betti framings identified up to the orientation sign. In particular,

\[
\mathcal{FP}^{\mathfrak m}(G)=
\mathcal{FP}^{\mathfrak m}(G^\vee)
\]

as subspaces of the realization-period ring. The construction works with Brown's projective motic blowup and full relative cohomology; it is not a cubical replacement.

## Relative modification lemma

Let $U$ be a variety over $\mathbb Q$, let $D\subset U$ be closed, and let $f:U'\to U$ be proper and an isomorphism over $U\setminus D$. Set $D'=f^{-1}(D)$ as a closed set. Then pullback induces an isomorphism

\[
H^k(U,D)\xrightarrow{\sim} H^k(U',D')
\]

in Betti and algebraic de Rham realization, compatibly with comparison.

For Betti cohomology, let $j:U\setminus D\hookrightarrow U$ and $j':U'\setminus D'\hookrightarrow U'$. Relative cohomology is the cohomology of the extension-by-zero complex $j_!\mathbb Q$. Proper base change gives

\[
Rf_*j'_!\mathbb Q\cong j_!\mathbb Q.
\]

Indeed, over a point of $D$ the full fiber is contained in $D'$, so the restriction of $j'_!\mathbb Q$ to that fiber vanishes. Over the complement, the fiber map is an isomorphism. Taking cohomology proves the Betti statement. The natural map of realization objects is then an isomorphism, since its Betti realization is an isomorphism and the comparison map identifies the complexifications.

This lemma requires the whole inverse image of the relative boundary upstairs. It is not valid with an arbitrary smaller collection of boundary components.

## Common toric model

Write $E=E_G=E_{G^\vee}$ and $N=|E|$. Let $P^{\max}$ be the result of blowing up every proper coordinate subspace of codimension at least two in $\mathbb P^{N-1}$, in increasing dimension. This is the permutohedral toric variety. Its fan lies in

\[
\mathbb R^E/\mathbb R(1,\ldots,1).
\]

It has a ray

\[
v_I=\sum_{i\in I}e_i
\]

for every nonempty proper subset $I\subset E$, and its cones are indexed by chains of such subsets. This maximal coordinate wonderful model refines the model obtained using only the motic subsets of $G$: the coordinate blowup construction is the corresponding partial fan subdivision, and each full chain cone lies in a cone of that partial subdivision. Hence there are proper toric birational morphisms

\[
f_G:P^{\max}\to P^G,
\qquad
f_{G^\vee}:P^{\max}\to P^{G^\vee}.
\]

The full toric boundary $D^{\max}$ is the inverse image of the full toric boundary on either target. Both maps are isomorphisms on the common dense torus.

The needed geometric point is that refinement does not introduce a component of the pullback graph hypersurface supported in the boundary. Brown proves that $Y_G$ avoids the closure of the positive projective simplex in $P^G$. Every toric orbit has a positive real point in that closure. Therefore no toric orbit closure is contained in $Y_G$.

Every exceptional prime divisor of a proper toric refinement maps onto a toric orbit closure. At the generic point of that center, a local equation of the Cartier divisor $Y_G$ is a unit. Its valuation on the exceptional prime is therefore zero. It follows that the Cartier pullback of $Y_G$ has no exceptional component:

\[
f_G^{-1}(Y_G)=Y_G^{\max}
\]

as sets, where $Y_G^{\max}$ denotes strict transform. The same argument applies to the dual graph. This avoids any need to factor the refinement into individual blowups.

The relative modification lemma now applies to

\[
(P^{\max}\setminus Y_G^{\max},
D^{\max}\setminus D^{\max}\cap Y_G^{\max})
\longrightarrow
(P^G\setminus Y_G,D^G\setminus D^G\cap Y_G),
\]

because it is proper, preserves the entire inverse-image boundary, and is an isomorphism off that boundary. Thus the two relative cohomologies are isomorphic. Pushforward of the positive relative fundamental class is the original simplex class: the map is an orientation-preserving isomorphism on the interior, and the added strata lie in the boundary.

## Cremona map

Spanning-tree complementation for planar dual graphs gives

\[
\Psi_G(\alpha)=
\left(\prod_{e\in E}\alpha_e\right)
\Psi_{G^\vee}(\alpha^{-1}).
\]

On the common dense torus, reciprocal Cremona inversion is the map $\alpha_e\mapsto\alpha_e^{-1}$. It extends to an involution $c:P^{\max}\to P^{\max}$: in the displayed fan, negation sends $v_I$ to $v_{I^c}$ and reverses every chain. It preserves the toric boundary and sends $Y_G^{\max}$ to $Y_{G^\vee}^{\max}$, because the two divisors agree under inversion on the dense torus and each is its strict closure.

Combining the two relative-modification comparisons with $c$ gives the candidate isomorphism $M_G\cong M_{G^\vee}$. The positive real torus and its closure are preserved by inversion. In logarithmic projective coordinates the derivative is $-I_{N-1}$, so the positive relative fundamental class changes by $(-1)^{N-1}$ with compatible edge-ordering conventions. This overall rational sign does not affect equality of the graph-period subspaces.

If in addition $N=2h_G$, then the dual is also logarithmic, since $h_{G^\vee}=N-h_G$. Direct substitution gives

\[
c^*\!\left(\frac{\Omega_G}{\Psi_G^2}\right)
=(-1)^{N-1}
\frac{\Omega_{G^\vee}}{\Psi_{G^\vee}^2},
\]

where the projective form transforms as

\[
c^*\Omega_G=
(-1)^{N-1}
\frac{\Omega_{G^\vee}}{(\prod_e\alpha_e)^2}.
\]

The integrand and Betti orientation signs cancel. If both graphs meet the primitive and valence conditions of the target, the same construction would identify their canonical motivic amplitudes. The candidate argument for arbitrary relative graph periods does not require either graph to belong to the primitive $\phi^4$ class.

## Scope of the next step

The banana case is especially explicit because its graph model already is $P^{\max}$ and its dual is a one-loop cycle. The separate banana note records the three-edge relative cohomology computation and the source discrepancy.

Together with a Betti-compatible subdivision comparison, this candidate duality would supply the missing parallel operation at the level of graph-period spaces. It could therefore support Brown's proposed small-graph series-parallel reduction. All loopless graphs with at most eight edges are planar, since a nonplanar graph has a $K_{3,3}$ or $K_5$ minor, which requires at least nine or ten edges respectively; parallel edges do not change planarity.

Even if the candidate duality is accepted, the following tasks remain before asserting the Hodge-weight-$7$ coaction case:

* Use the canonical tetrahedron identification now supplied by the [finite rational certificate](tetrahedron-route.md), whose new derivation awaits review.
* Control relative extension classes produced when the bounded-dimensional skeleton is glued, or supply an adequate affine comparison.
* Prove that the small-graph reduction controls the needed canonical amplitude conjugates, including all required framed relations.

The calculation gives a specific geometric route to those questions. It does not supply an effective all-loop amplitude spanning theorem.

## Source

* Brown, [*Feynman amplitudes, coaction principle, and cosmic Galois group*](https://arxiv.org/abs/1512.06409v3), [version-locked local source](../input/arxiv-1512.06409v3/source/CoactionPhysics22.tex), §§5–6 for coordinate blowup models and avoidance of the positive simplex, §9.4 for the proposed planar-duality graph-period relation, and §9.5 for the conditional low-weight discussion.
* The relative-modification lemma, common-model comparison, and framed Cremona calculation are the candidate derivation given above. The specific tension with the source is documented in [banana-reduction.md](banana-reduction.md).
