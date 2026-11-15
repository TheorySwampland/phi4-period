# Four-boundary quotient and five-twist invariance

Research date: 2026-11-15. This note gives a proposed direct combinatorial proof that every unit-weight five-twist satisfying the supplied theorem preserves the complete Martin sequence whenever both completed endpoints are in the specified four-regular class. The proof has not received a separate independent review. It does not classify all numerical period equalities.

The previous four-star counterexample to entrywise recursion is genuine, but its discrepancy vanishes in an explicit one-dimensional gluing kernel. For planar networks, passage to this quotient loses no information. These two facts close the local obstruction recorded in [five-twist.md](five-twist.md).

## Tree-gluing space

Let \(\Pi_4\) be the fifteen set partitions of the cyclically ordered boundary \(B=\{1,2,3,4\}\), and let \(V=\mathbb Q^{\Pi_4}\). Write \(e_P\) for the basis vector corresponding to \(P\). Define the symmetric matrix

\[
C(P,R)=
\begin{cases}
1,&P\vee R=\{1234\}\ \text{and}\ |P|+|R|=5,\\
0,&\text{otherwise}.
\end{cases}
\]

If two boundary-rooted spanning forests on pieces meeting exactly in \(B\) induce \(P,R\), their union is a spanning tree precisely under these conditions. Connectedness is the join condition. The block-count condition is equivalent to the connected union having exactly one fewer edge than vertices.

**Lemma.** The matrix \(C\) has rank fourteen. Its kernel is spanned by

\[
u=e_{123|4}+e_{124|3}+e_{134|2}+e_{234|1}
-e_{12|34}-e_{13|24}-e_{14|23}.
\tag{1}
\]

**Proof.** The one-block and four-block partitions pair with each other and contribute rank two. The remaining nonzero blocks pair two-block partitions with three-block partitions. Label a three-block partition by its unique pair \(ij\). Its compatibility with a two-block partition \(P\) means that \(i,j\) lie on different sides of the bipartition \(P\). Thus the remaining block is the \(7\times6\) matrix of the seven nontrivial cuts of \(K_4\) against its six edges.

This cut matrix has column rank six: if \(\delta_i\) is the singleton cut and \(\delta_{ij}\) is the cut with sides \(ij\) and its complement, then

\[
\delta_i+\delta_j-\delta_{ij}=2\,\mathbf e_{ij}.
\]

The sum of the four singleton cuts equals the sum of the three two-two cuts, because every edge occurs twice in each sum. This supplies the unique row relation (1). Consequently the full symmetric matrix has rank \(2+2\cdot6=14\). ∎

## Planar injectivity

The fourteen noncrossing partitions are all partitions except \(13|24\). Let \(W\subset V\) be their span. Since the coefficient of \(e_{13|24}\) in \(u\) is nonzero,

\[
V=W\oplus\mathbb Qu.
\]

Hence the gluing pairing restricted to \(W\) is nondegenerate. Equivalently, its \(14\times14\) matrix is invertible. With the partition order specified in the [exact calculation](boundary-quotient.json), its determinant is \(-64\).

For any \(k\geq1\), the restriction of \(C^{\otimes k}\) to \(W^{\otimes k}\) is therefore invertible. Thus two planar \(k\)-color forest tensors that have the same contraction with every exterior partition tuple are equal entrywise.

This statement uses planarity with all boundary vertices on the boundary of a disk. Disjoint tree components of a forest cannot connect interlacing boundary blocks, so every color induces a noncrossing partition. A dihedral permutation of the boundary preserves this property.

## The four-star discrepancy

Let \(T_\star\in V^{\otimes2}\) count ordered partitions of the four edges of the star into two boundary-rooted spanning forests, and let \(T_{\mathrm{tr}}\) be the sum of the corresponding tensors for its three Martin transitions. With \(D=1|2|3|4\),

\[
T_\star-T_{\mathrm{tr}}=u\otimes e_D+e_D\otimes u.
\tag{2}
\]

Indeed, the six edge colorings with two edges of each color agree with the split-color matching terms. The eight colorings of sizes three and one give the four triple-singleton partitions in either color. The six same-color matching terms give the three two-two partitions in either color. This is exactly (2).

It follows that \((C\otimes C)(T_\star-T_{\mathrm{tr}})=0\), even though the tensors differ entrywise. No restriction to regular exteriors is needed to remove this discrepancy.

## Universal quotient recurrence

For a network \(Q\) with boundary \(B\), let \(\widehat T_{Q,k}\in V^{\otimes k}\) count ordered \(k\)-tuples of boundary-rooted spanning forests whose edge sets partition \(E(Q)\). Every edge is used once. If an internal vertex \(v\) has degree \(2k\), then

\[
(C^{\otimes k})\widehat T_{Q,k}
=\sum_{\tau\in\operatorname{Trans}(v)}
(C^{\otimes k})\widehat T_{Q_\tau,k}.
\tag{3}
\]

A graph with a self-loop has zero forest tensor and contributes zero to the sum.

Here is why the local Prüfer identity proves this stronger statement. Fix an arbitrary exterior partition tuple \((R_1,\ldots,R_k)\). For each color \(i\), choose an auxiliary forest on the four boundary vertices realizing \(R_i\), and require its edges to have color \(i\). Then contraction with this tuple counts colorings of the edges of \(Q\) for which each color together with its fixed auxiliary forest is a spanning tree.

Now also fix all color assignments away from \(v\). Removing \(v\) leaves in each color a fixed forest, including the fixed auxiliary edges. The partitions of its neighboring half-edges induced by those fixed forests are exactly the data entering the Panzer–Yeats Prüfer identity. Their bijection changes only the edges incident to \(v\), or the transition edges replacing them; it leaves every fixed exterior edge and its color unchanged. It equates the number of tree extensions before and after summing over transitions. Components not meeting the neighborhood make both counts zero. Summing over the off-vertex assignments proves equality for this arbitrary exterior tuple, and hence (3).

The detailed formulation and degree accounting are recorded in [boundary-exterior.md](boundary-exterior.md). The source ingredient is Panzer–Yeats' proposition with label *prop:pruefer-bij* and its application in *thm martin as coeff*, not an additional assumption about graph periods.

## Planar double transposition

**Proposition.** Suppose \(Q\) is a planar four-boundary network, all its internal vertices have degree \(2k\), and its boundary degree vector is fixed by a double transposition \(\sigma\). Then

\[
\widehat T_{Q,k}=\sigma\widehat T_{Q,k}
\tag{4}
\]

entrywise.

**Proof.** Repeatedly use (3) to eliminate internal vertices in the quotient. Discard loop terms. Every remaining graph has only the four boundary vertices and retains their degrees.

For example, take \(\sigma=(12)(34)\), so \(d_1=d_2\) and \(d_3=d_4\). If \(m_{ij}\) is the multiplicity of the edge \(ij\) in a residual loopless graph, these equations imply

\[
m_{13}=m_{24},\qquad m_{14}=m_{23}.
\]

The edges \(12\) and \(34\) are fixed by \(\sigma\), so the residual multigraph is \(\sigma\)-invariant. The other double transpositions follow by relabeling. Every residual tensor is therefore invariant, which proves quotient invariance of the original tensor.

Both \(Q\) and its relabeling by \(\sigma\) are planar with the prescribed cyclic boundary order: the three double transpositions are dihedral symmetries of a square. Their tensors lie in \(W^{\otimes k}\). Planar injectivity upgrades quotient equality to the entrywise identity (4). ∎

## Edge duplication

For a base network \(Q\), let \(T_{Q,r}\) count ordered \(2r\)-tuples of boundary-rooted spanning forests in which every original edge occurs in exactly \(r\) colors. Passing to \(r\) labeled parallel copies of every edge gives

\[
\widehat T_{Q^{[r]},\,2r}=(r!)^{|E(Q)|}\,T_{Q,r}.
\tag{5}
\]

Each forest uses at most one copy of a given edge. After choosing its \(r\) colors, the \(r\) labeled parallel copies can be assigned to them in \(r!\) ways, independently at each edge.

If \(Q\) is internally four-regular, then \(Q^{[r]}\) is internally \(4r\)-regular, precisely the hypothesis \(2k=4r\) with \(k=2r\). Equation (4), followed by cancellation in (5), proves \(T_{Q,r}=\sigma T_{Q,r}\) for every \(r\geq1\) whenever the boundary degree vector is fixed by \(\sigma\).

## Relative planar duality

Let \(Q\) be a network embedded in a disk with boundary vertices \(1,2,3,4\), and form its relative planar dual \(Q^*\), whose four boundary vertices lie in the four gaps after \(1,2,3,4\). Every primal edge corresponds to one dual edge.

The complement of a boundary-rooted spanning forest \(F\subseteq E(Q)\) is a boundary-rooted spanning forest \(F^*\subseteq E(Q^*)\). Its boundary partition is the Kreweras complement \(K(P)\) of the primal partition \(P\). One way to see this is to thicken the trees of \(F\) inside the disk. Because every tree meets the boundary and there are no cycles, the complementary regions are simply connected and each meets a boundary gap. The dual edges not crossing \(F\) connect each such region as a tree. Their boundary connections are the maximal noncrossing partition of the interleaved dual boundary vertices compatible with \(P\), which defines \(K(P)\). The dual block count is \(5-|P|\), also obtained from Euler's formula. Repeating the construction in the dual recovers \(F\), up to the cyclic shift inherent in applying relative duality twice.

Applied in each of \(2r\) colors, complementation preserves balanced edge usage: an edge present in \(r\) colors is absent in \(2r-r=r\) colors. Consequently the tensors are related by the entrywise bijection

\[
T_{Q^*,r}(K(P_1),\ldots,K(P_{2r}))
=T_{Q,r}(P_1,\ldots,P_{2r}).
\tag{6}
\]

To fix the convention explicitly, associate to \(P\) the permutation \(p_P\) whose cycles are its blocks written in cyclic order, and put \(c=(1234)\). The cycles of \(p_P^{-1}c\) form \(K(P)\). With this convention the following exact identities hold on every noncrossing partition:

| Dual permutation \(\sigma\) | Primal permutation \(\tau\) satisfying \(K\tau=\sigma K\) |
| --- | --- |
| \((12)(34)\) | \((13)\) |
| \((14)(23)\) | \((24)\) |
| \((13)(24)\) | \((13)(24)\) |

These are respectively the two reflections through the diagonals and the half-turn on the primal boundary. The identities follow directly from the permutation definition of \(K\); the fourteen cases are also checked in the exact script.

## Five-twist consequence

**Proposed theorem.** Let \(Q\) be the unit-weight insertion in the supplied five-twist theorem: it is externally planar, each internal face has four edges, and its outer-side edge counts are invariant under the specified reflection \(\tau\). Then, for every \(r\geq1\),

\[
T_{Q,r}=\tau T_{Q,r}.
\tag{7}
\]

Indeed, every internal vertex of \(Q^*\) has degree four. Its boundary degrees are the edge counts on the four outer sides of \(Q\), and the supplied outer-side condition makes these degrees invariant under the corresponding dual double transposition \(\sigma\). The planar double-transposition proposition and (5) give entrywise invariance of \(T_{Q^*,r}\). Transport by (6) and \(K\tau=\sigma K\) proves (7).

Glue an arbitrary exterior network \(E\) along the four boundary vertices. The coefficient

\[
a_r(H)=[x_1^r\cdots x_m^r]\tau_H^{2r},
\qquad H=Q\cup_B E,
\]

is the contraction of \(T_{Q,r}\) and \(T_{E,r}\) by \(C^{\otimes2r}\). Equation (7) therefore gives \(a_r(H)=a_r(H')\) after the five-twist, for all \(r\). When \(H,H'\) are decompletions of admissible four-regular graphs, reflection preserves their sizes, and the prescribed Panzer–Yeats normalization yields

\[
M(G^{[r]})=\frac{(r!)^m}{(2r)!}a_r(H)
=\frac{(r!)^m}{(2r)!}a_r(H')
=M(G'^{[r]}).
\]

This establishes the proposed all-index sequence identity for the direct unit-weight five-twist. It does not cover general weighted or numerator-edge intermediate graphs, and does not imply completeness of the known period moves.

## Reproducible calculation

Run:

    uv run research/martin-sequence-completeness/work/boundary_quotient.py

The [script](boundary_quotient.py) computes the full gluing matrix over exact integers, its rank and kernel, the noncrossing determinant, the four-star discrepancy, and the three Kreweras conjugations. It writes [boundary-quotient.json](boundary-quotient.json). The all-index result is derived above and in the exterior note; it is not inferred from checking a finite prefix of Martin values.
