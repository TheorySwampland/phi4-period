# Planar-decompletion obstruction for a direct star insertion

Research date: 2026-11-15. This is a support-graph lemma for one direct three-star insertion. It is independent of the numerical exponent values, except that the inserted spokes are nonzero. The derivation is proposed and awaits independent review; no novelty claim is made.

## Setup

Let \(G\) be a loopless weighted graph and \(T=\{x,y,z\}\) three old vertices. Form \(H\) by subtracting selected exponents \(\beta_{ij}\) on the three pairs in \(T\), then adding a new center \(v\) joined to all three vertices. The residual pair exponents may be signed or zero; zero exponents are omitted from the support.

Let \(S\subseteq E(G[T])\) be the set of saturated old edges, whose residual exponents become zero. Unsaturated old edges remain in the support, and a formerly absent triangle pair may acquire a nonzero residual edge.

All planarity statements below refer to the resulting unsigned support. They may be applied on a fixed generic parameter chamber, using its actual nonzero supports.

## Deleting an old vertex

**Lemma.** For every old vertex \(w\in V(G)\),

\[
H\setminus w\text{ planar}\quad\Longrightarrow\quad
G\setminus w\text{ planar}.
\]

**Proof.** If \(w\notin T\), the retained center \(v\) has degree three. In a planar embedding of \(H\setminus w\), perform the local planar \(Y\)-to-\(\Delta\) replacement at \(v\). It adds all three pairs in \(T\). Every old edge lost by saturation is thereby restored; any extra residual edges can be deleted. Thus \(G\setminus w\) is a subgraph of the resulting planar support.

If \(w\in T\), the retained center has degree two. Suppress it, replacing its two-edge path by the pair joining the two remaining vertices of \(T\). This is a planar minor operation, up to merging parallel edges. It restores the only surviving triangle pair that might have been lost by saturation. Again \(G\setminus w\) is a subgraph of the resulting support. ∎

The degree-three operation is a planarity-preserving \(Y\)-to-\(\Delta\) replacement, not a claim that every such replacement is a graph minor. The degree-two suppression is used only for support planarity; no integral identity for a two-star is asserted.

## Deleting the new center

The support of \(H\setminus v\) contains \(G-S\) as a subgraph. Therefore, for any vertex cover \(C\) of the saturated edge set \(S\),

\[
H\setminus v\text{ planar}\quad\Longrightarrow\quad G\setminus C\text{ planar}.
\tag{1}
\]

Indeed, after deleting \(C\), none of the missing old edges is required, so \(G\setminus C\) is a subgraph of \((H\setminus v)\setminus C\).

**Corollary.** Suppose \(G\) has no planar vertex-deleted graph. If \(H\) has a planar decompletion, then its deleted vertex must be the new center \(v\), and all three triangle edges must be saturated.

**Proof.** The lemma rules out deleting any old vertex. A proper subset of the three triangle edges has a vertex cover of size at most one: two triangle edges share a vertex, and the cases of one or zero edges are immediate. If fewer than three edges were saturated, (1) would give a planar decompletion of \(G\), a contradiction. ∎

In the remaining whole-triangle case, all three original triangle edges are present and saturated, so

\[
H\setminus v=G-E(T)
\]

at the support level. Under the corollary's hypothesis, this gives the exact remaining test: \(H\) has a planar decompletion if and only if \(G-E(T)\) is planar, and only \(v\) can serve as the decompletion vertex.

In particular, a direct one-saturated or two-saturated star insertion cannot create any planar decompletion from a root having none. For a root with no planar graph after deleting any two vertices, even the whole-triangle possibility is excluded by (1).

## Scope

This applies to an explicit direct insertion \(H=I_v(T,\beta)G\). It does not assert that the same obstruction survives arbitrary later twists or reflections, or merely from knowing that a graph historically used one auxiliary vertex. A later graph must have an appropriate direct insertion representation before the lemma can be reused.

Positivity of residual exponents is not needed for the support argument, so the obstruction also applies when the proposed duality scan demands positive planar decompletions. Conversely, passing the support test does not establish the exponent-balance or analytic hypotheses of weighted duality.

No graph census, orbit search, or old-result verification was performed for this note.
