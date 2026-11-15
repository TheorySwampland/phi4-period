# Banana reduction

## Status

The following is a candidate proof that the full relative graph motive of a massless banana graph $B_n$, consisting of two vertices joined by $n$ parallel edges, is $\mathbb Q(0)$. In particular it would prove $\mathcal{FP}^{\mathfrak m}(B_n)=\mathbb Q$. The argument uses only the explicit toric compactification and invariance of relative cohomology under a proper modification supported on the relative boundary.

The derivation is recorded in full because its $n=3$ case conflicts with a parenthetical full-motive claim in Brown §9.3. Brown's conclusion about the actual graph periods is the same as ours in that case. This discrepancy has not been resolved against another version or an independent review, so the full-motive statement remains a candidate result awaiting review; it is not used to declare the target coaction conjecture solved.

## Toric model

For $n\geq2$, the first Symanzik polynomial is

\[
\Psi_{B_n}(\alpha_1,\ldots,\alpha_n)
=\sum_{i=1}^n\prod_{j\ne i}\alpha_j
=\left(\prod_{j=1}^n\alpha_j\right)
\left(\sum_{i=1}^n\alpha_i^{-1}\right).
\]

Every edge subset of size at least two is a connected graph with no bridge, hence a motic subgraph in type $(0,0)$. Therefore Brown's $P^{B_n}$ is obtained by blowing up all proper coordinate linear subspaces of codimension at least two, in the prescribed order. This is the standard permutohedral toric compactification of the projective torus. Its toric boundary $D$ is the reduced total transform of the coordinate hyperplane divisor.

Reciprocal Cremona inversion

\[
[\alpha_1:\cdots:\alpha_n]
\longmapsto
[\alpha_1^{-1}:\cdots:\alpha_n^{-1}]
\]

on the dense torus extends to an involution of the permutohedral variety: in its fan, coordinate inversion sends the ray indexed by a nonempty proper subset $I$ to the ray indexed by $I^c$, and reverses chains of subsets. It preserves $D$. The displayed polynomial identity implies that it sends the strict transform $Y_{B_n}$ to the strict transform $\widetilde H$ of

\[
H=\{\alpha_1+\cdots+\alpha_n=0\}\subset\mathbb P^{n-1}.
\]

The positive simplex is preserved as a set after its toric compactification, up to its orientation under the involution.

## Relative modification

Let $\pi:P^{B_n}\to\mathbb P^{n-1}$ be the usual blowdown, and let $D_0$ denote the coordinate hyperplane divisor. No coordinate blowup center is contained in $H$: every such center has a point with nonnegative coordinates, not all zero, where the sum of coordinates is nonzero. The same holds for its strict transform at every stage. Pullback of the Cartier divisor $H$ therefore acquires no exceptional component, and

\[
\pi^{-1}(H)=\widetilde H,
\qquad
\pi^{-1}(D_0)=D
\]

as sets. Consequently, with $U=\mathbb P^{n-1}\setminus H\cong\mathbb A^{n-1}$ and $D_U=D_0\cap U$, the map

\[
\pi:(P^{B_n}\setminus\widetilde H,
D\setminus D\cap\widetilde H)
\longrightarrow(U,D_U)
\]

is proper and is an isomorphism away from the relative boundary. Relative cohomology is invariant under this modification. One way to see this is to apply proper base change to the relative cochain cone: over a point of $D_U$, the entire fiber lies in the upstairs relative boundary, so its relative contribution vanishes; away from $D_U$, the map is an isomorphism. The resulting comparison is compatible with Betti and algebraic de Rham realization.

Combining this comparison with Cremona gives a candidate isomorphism

\[
M_{B_n}\cong
H^{n-1}(\mathbb P^{n-1}\setminus H,
D_0\setminus D_0\cap H).
\]

The right-hand side is exactly the one-loop cycle relative motive used in Brown's single-loop lemma. Each nonempty proper intersection of coordinate hyperplanes, after removing $H$, is an affine space, and the incidence nerve is the boundary of an $(n-1)$-simplex. Thus its only relevant relative cohomology is $\mathbb Q(0)$ in degree $n-1$, giving the candidate conclusion

\[
M_{B_n}\cong\mathbb Q(0),
\qquad
\mathcal{FP}^{\mathfrak m}(B_n)=\mathbb Q.
\]

For $n=2$, this is the usual one-loop bubble. The one-edge bridge is outside the motic banana family considered here.

## Three-edge calculation

The smallest nontrivial check can be done directly, without an arbitrary-dimensional fan argument. For $B_3$, $P^{B_3}$ is $\mathbb P^2$ blown up at its three coordinate vertices. After the lifted Cremona transformation, $Y_{B_3}$ becomes the strict transform of a line $H$ avoiding all three vertices. Set $X=P^{B_3}\setminus\widetilde H$. Then $X$ is the blowup of $\mathbb A^2$ at three points, so

\[
H^1(X)=0,
\qquad
H^2(X)=\mathbb Q(-1)^{\oplus3}.
\]

The relative boundary $D_X$ is a six-cycle consisting alternately of three exceptional $\mathbb P^1$ components and three strict coordinate-line components isomorphic to $\mathbb A^1$. Its cohomology has

\[
H^1(D_X)=\mathbb Q(0),
\qquad
H^2(D_X)=\mathbb Q(-1)^{\oplus3}.
\]

The three exceptional divisor classes form a basis of $H^2(X)$. Their restriction to the exceptional boundary components is the diagonal intersection matrix $-I_3$. Hence

\[
H^2(X)\longrightarrow H^2(D_X)
\]

is an isomorphism. The long exact sequence of the pair then gives

\[
H^2(X,D_X)\cong H^1(D_X)\cong\mathbb Q(0).
\]

In contrast, Brown's local source §9.3 says the two middle three-edge examples have motives $\mathbb Q(0)$ ⊕ $\mathbb Q(-1)$, while concluding that their graph periods are trivial. The three-parallel-edge graph is one of those examples, identified by its polynomial $\alpha_1\alpha_2+\alpha_1\alpha_3+\alpha_2\alpha_3$. The definitions used above are Brown's full motic blowup and total boundary divisor; no affine replacement or unipotent quotient has been taken. The discrepancy is therefore explicit and localized to this full-motive parenthetical, rather than to the claim about graph-period values.

## Consequence and remaining gap

The four-edge banana is the first pure parallel family member beyond Brown's explicit three-edge computation. The candidate argument removes it, and all its higher analogues, as sources of new graph-period classes. It also suggests a route to a broader planar-duality comparison by using a common toric refinement, but the necessary comparison for arbitrary graph blowups has not been proved here.

This does not yet upgrade the unconditional bottom-weight result to Hodge weight $7$. The canonical tetrahedron frame has subsequently been identified by the [finite rational certificate](tetrahedron-route.md), awaiting review. Control of more general small graph classes and extension data from the skeleton or affine comparison remains necessary. A classification of ordinary small graph periods alone is insufficient if gluing in the skeleton creates additional relative extension classes.

## Source

* Brown, [*Feynman amplitudes, coaction principle, and cosmic Galois group*](https://arxiv.org/abs/1512.06409v3), [version-locked local source](../input/arxiv-1512.06409v3/source/CoactionPhysics22.tex): §5 for the blowup construction and total boundary, §6 for graph motives, and §9.3 for the single-loop lemma and the three-edge parenthetical.
* All further claims in this note are the explicit derivation above and are subject to the candidate-result status stated at the start.
