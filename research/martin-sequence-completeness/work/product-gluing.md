# Realizing period products by triangle gluing

Research date: 2026-11-15. This note gives an exact graph criterion for turning a formal product identity into a comparison of admissible graphs. Numerical or symbolic identities between arbitrary products do not automatically provide such graphs.

Triangle factorization and the stability of the class with two edge-disjoint triangles are established in [Panzer–Schnetz, Section 5.2](https://arxiv.org/html/1603.04289v2). The elementary proofs below fix the conventions needed here; the explicit capacity criterion for a specified list of factors is then derived from them.

An admissible graph below is a connected four-regular graph satisfying the problem's edge-cut condition. Except for the doubled triangle, it is simple and has at least five vertices, as proved in [the domain reduction](counterexample.md#domain-reduction).

## Structure of a genuine three-vertex cut

**Proposition.** Let \(G\) be a simple admissible graph, and suppose deleting a triple \(S=\{s_1,s_2,s_3\}\) disconnects it. Then:

1. \(S\) is independent.
2. \(G-S\) has exactly two connected components \(C_1,C_2\), each with at least two vertices.
3. Every \(s\in S\) has exactly two neighbors in each \(C_i\).
4. Completing either side \(G[C_i\cup S]\) by adding the triangle on \(S\) gives a simple admissible four-regular graph \(G_i\).

**Proof.** A singleton component of \(G-S\) would have all four neighbors in a set of only three vertices, contradicting simplicity. Every component \(C\) therefore has at least two vertices, while its complement has at least the three vertices of \(S\). The primitive cut condition implies \(|\delta_G(C)|\geq6\).

The total number of edges from \(S\) to \(G-S\) is \(12-2|E(G[S])|\leq12\). Since there are at least two components, the lower bound of six per component forces exactly two components, both with six outgoing edges, and no edge within \(S\).

For one component \(C_i\), let \(d_i(s)\) be the number of edges from \(s\) into \(C_i\). If \(d_i(s)\geq3\), then

\[
|\delta_G(C_i\cup\{s\})|
=6+4-2d_i(s)\leq4.
\]

Both sides of this cut contain at least two vertices, a contradiction. Thus every \(d_i(s)\leq2\). Their sum over the three boundary vertices is six, so all are two. Adding one edge between each pair in \(S\) restores degree four and preserves simplicity.

It remains to prove admissibility of \(G_i\). For any nonempty proper subset \(A\subset V(G_i)\), put \(b=|A\cap S|\). If \(b\leq1\), regard \(A\) as a subset of \(G\). If \(b\geq2\), instead use \(A\cup C_j\), where \(j\ne i\). In either case the resulting cut in \(G\) has exactly \(|\delta_{G_i}(A)|\) edges: the two crossing edges of the added triangle, when \(b=1\) or \(2\), are replaced by the two edges joining the appropriate single boundary vertex to \(C_j\).

If this cut has at most four edges, admissibility of \(G\) makes it a four-edge singleton cut. When \(b\leq1\), its complement contains \(C_j\), so \(A\) itself must be a singleton. When \(b\geq2\), the lifted subset contains \(C_j\), so its complement, which is \(V(G_i)\setminus A\), must be a singleton. Hence \(G_i\) has no smaller cut and no nontrivial four-edge cut. ∎

Thus both nontrivial completed factors necessarily contain the triangle added on the cut vertices. In particular, a triangle-free admissible graph cannot be one of the two specified factors in a genuine three-vertex-cut product.

## Converse gluing construction

Let \(G_1,G_2\) be simple admissible graphs, each with a chosen triangle \(S_i\). Delete the three edges of each triangle, identify their vertices by any bijection, and keep every other vertex distinct. Denote the resulting graph by \(G_1\#G_2\).

**Proposition.** The graph \(G_1\#G_2\) is simple and admissible. Its common triple is a genuine three-vertex cut, and its completed factors are exactly \(G_1,G_2\).

**Proof.** Simplicity is immediate, and each identified boundary vertex receives two remaining edges from each factor, hence has degree four. All other degrees are unchanged.

The graph \(G_i-S_i\) is connected: if it had at least two components, each component would have an edge cut of size at least four in \(G_i\), but the total number of edges leaving \(S_i\) is only six. This is impossible. Each boundary vertex has two neighbors in this connected interior. Thus the glued graph is connected, and deleting the common triple leaves exactly the two nonempty interiors.

For a subset \(A\subset V(G_1\#G_2)\), let \(A_i=A\cap V(G_i)\), using the common boundary identification, and put \(b=|A\cap S|\). Cut sizes satisfy

\[
|\delta_{G_1\#G_2}(A)|
=|\delta_{G_1}(A_1)|+|\delta_{G_2}(A_2)|
-2b(3-b).
\tag{1}
\]

By replacing \(A\) with its complement, it suffices to consider \(b=0\) or \(b=1\).

If \(b=0\), the correction is zero. If both \(A_i\) are nonempty, each contributes at least four, giving a cut of size at least eight. If only one is nonempty, its cut has size at least four; equality forces that \(A_i\) is a singleton, because its complement contains the boundary triple.

If \(b=1\), both \(A_i\) are nonempty proper subsets, so (1) gives a cut size at least \(4+4-4=4\). Equality forces both factor cuts to have size four. Their complements each contain two boundary vertices, so each \(A_i\) must be the same singleton boundary vertex. Hence \(A\) is a singleton. Every other cut has even size at least six. ∎

Combining this construction with the established period and Martin three-cut product identities gives

\[
P(G_1\#G_2)=P(G_1)P(G_2),\qquad
M((G_1\#G_2)^{[r]})
=M(G_1^{[r]})M(G_2^{[r]}).
\]

Vertex count is

\[
|V(G_1\#G_2)|=|V(G_1)|+|V(G_2)|-3.
\]

Thus a product relation realized by these gluings crosses the sequence grading precisely when the sums of \(|V(G_i)|-3\), equivalently of \(\ell_i-1\), differ.

## Which triangles remain available

Every triangle in \(G_1\#G_2\) comes from a triangle in one factor that is edge-disjoint from the triangle consumed there. There is no edge between the two interiors and no edge between two vertices of the common boundary, so no new triangle can mix the two sides. In a simple graph, edge-disjoint triangles meet in at most one vertex.

Consequently, a factor with two edge-disjoint triangles can be inserted into a chain while keeping a triangle available for the next multiplication. All completed zigzags \(C^n_{1,2}\), \(n\geq5\), have two such triangles: for \(n\geq6\) use consecutive triples \(012\) and \(345\); for \(K_5\), use \(012\) and \(034\). Arbitrarily long products of zigzag periods therefore have admissible realizations by this construction.

More generally, let \(t_i\) be the maximum number of pairwise edge-disjoint triangles in a specified factor \(G_i\). For \(q\geq2\) factors, an iterated binary triangle gluing using exactly those factors exists if and only if there is a tree on the \(q\) factors whose degree at vertex \(i\) is at most \(t_i\).

To prove sufficiency, choose a disjoint triangle for each incident tree edge and glue along the tree, starting at leaves. Unused chosen triangles survive because they are edge-disjoint from the consumed one. For necessity, each binary gluing joins two previously disjoint groups of original factors. Its consumed triangle lies within one original factor on each side, by the preceding paragraph. Recording these connections gives a tree, and consumed triangles within any original factor are pairwise edge-disjoint.

Equivalently, the construction is possible exactly when

\[
t_i\geq1\quad\text{for all }i,\qquad
\sum_{i=1}^q\min(t_i,q-1)\geq2(q-1).
\tag{2}
\]

Indeed, these conditions allow positive integers \(d_i\leq\min(t_i,q-1)\) summing to \(2q-2\). Such a degree sequence is realized by a tree: a Prüfer word containing label \(i\) exactly \(d_i-1\) times has the required degrees.

This is a criterion for iterated triangle gluing of the specified graph factors. It does not exclude a different graph with the same numerical period, or a construction using other period identities.

## The unit and the search boundary

The doubled triangle has period and Martin sequence both equal to one. Gluing it by deleting one of its two parallel triangle copies and identifying with a triangle of another factor simply restores the removed triangle of that factor. It changes neither the graph nor the grading. Unit factors can therefore be discarded from a multiplicative-relation search.

For a nontrivial exact numerical product relation, the remaining requirements are now explicit:

* Both sides must admit the required triangle-gluing trees, or have another proved admissible realization.
* A difference in the additive grading immediately separates the raw Martin sequences by the size-recovery result.
* If the gradings agree, a Martin term or another exact sequence distinction is still needed to obtain a counterexample.

The graph arguments here are complete elementary derivations. The period and Martin multiplicativity used afterward are the established three-vertex-cut identities cited in [the source note](counterexample.md#product-constraint).
