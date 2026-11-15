# Exterior pairing and local Martin recurrence

Research date: 2026-11-15. This note proves a local recurrence modulo the forest-gluing pairing, with no regularity requirement on an exterior network. It then proves double-transposition invariance in that quotient for an internally regular four-terminal network. The separate [boundary quotient calculation](boundary-quotient.md) supplies the linear algebra needed to upgrade the result for planar networks.

## Network convention

Let \(Q\) be a finite undirected multigraph with a specified boundary \(B\), \(|B|=b\). Every other vertex is internal. Fix a positive integer \(k\). Let \(V_B\) be the vector space with basis \(e_P\) indexed by set partitions of \(B\).

Define \(T_Q^{(k)}\in V_B^{\otimes k}\) by counting ordered partitions of the *labeled* edges of \(Q\) into \(k\) spanning forests \((F_1,\ldots,F_k)\), such that every component of each forest meets \(B\). The coefficient indexed by \((P_1,\ldots,P_k)\) records the induced boundary partitions. Isolated boundary vertices are allowed, while an isolated internal vertex makes that coloring inadmissible. Every edge is used exactly once among the colors. A loop therefore makes the entire tensor zero.

For partitions \(P,R\) of \(B\), let

\[
C(P,R)=\mathbf1\{P\vee R=\{B\},\ |P|+|R|=b+1\}.
\]

If \(F\) and \(L\) are boundary-rooted forests on two pieces meeting exactly in \(B\), their union is a spanning tree precisely when \(C(P_F,P_L)=1\). This follows from connectedness and the edge count. Let \(C_k=C^{\otimes k}\) denote the product pairing and put \(W_k=\ker C_k\). All quotient statements below are in \(V_B^{\otimes k}/W_k\).

## Universal recurrence

**Proposition.** Suppose \(Q\) is loopless and an internal vertex \(u\) of \(Q\) has degree \(2k\). Then

\[
[T_Q^{(k)}]=\sum_{\tau\in\operatorname{Trans}(u)}
[T_{Q_\tau}^{(k)}].
\tag{1}
\]

The sum is over the pairings of the labeled half-edges at \(u\); \(Q_\tau\) deletes \(u\) and replaces each paired pair by one edge. No degree assumption on any other vertex is needed.

**Proof.** Fix an arbitrary tuple of exterior boundary partitions \(\mathbf R=(R_1,\ldots,R_k)\). For each \(i\), choose an abstract forest \(L_i\) on \(B\) having partition \(R_i\). Its edges are auxiliary and fixed in color \(i\); they are not included in the edge partition of \(Q\). Then

\[
\langle T_Q^{(k)},e_{R_1}\otimes\cdots\otimes e_{R_k}\rangle_{C_k}
\]

counts the colorings of the edges of \(Q\) such that \(F_i\cup L_i\) is a spanning tree in every color.

Now fix the color of every edge of \(Q-u\). If the resulting graph \((F_i-u)\cup L_i\) has a cycle for some \(i\), it cannot be completed to a tree either by the edges at \(u\) or by a transition matching, so both counts vanish. If it has a component containing no neighbor of \(u\), the same conclusion holds. We may therefore assume it is a forest all of whose components meet the half-edge neighborhood \(S\) of \(u\).

For each color \(i\), those components induce a partition \(P_i'\) of the \(2k\) labeled half-edges in \(S\). Extending the color \(i\) to a spanning tree by star edges at \(u\) means choosing exactly one half-edge from each part of \(P_i'\). Doing this in every color while using every half-edge exactly once is the set \(A(P_1',\ldots,P_k')\) in the Panzer–Yeats local Prüfer identity, with defect \(d=0\).

After deleting \(u\), extending the same fixed exterior forests to spanning trees means choosing a matching of all half-edges of \(S\), coloring the matching edges, and requiring the matching edges of color \(i\) to form a tree on the parts of \(P_i'\). This is precisely their set \(B(P_1',\ldots,P_k')\). The proved identity

\[
|A(P_1',\ldots,P_k')|=|B(P_1',\ldots,P_k')|
\]

holds for each fixed outside coloring. Its bijection changes only the star edges or transition edges, so the auxiliary forests \(L_i\) remain fixed. Summing the identity over the outside colorings proves equality of the two sides of (1) after pairing with the arbitrary tuple \(\mathbf R\). Equality for all such tuples is exactly (1). ∎

This argument uses the local combinatorial proposition with source label “prop:pruefer-bij” from the [supplied Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex), rather than assuming that the surrounding graph is regular. In particular, no claim that each boundary partition survives the bijection is made. The four-star counterexample in [five-twist.md](five-twist.md) concerns the stronger and false entrywise recurrence.

## Four-terminal twist in the quotient

**Proposition.** Let \(B=\{1,2,3,4\}\). Suppose every internal vertex of \(Q\) has degree \(2k\), and its boundary degrees satisfy

\[
d_1=d_2,\qquad d_3=d_4.
\]

For \(\sigma=(12)(34)\), acting on every boundary partition in the tensor,

\[
[T_Q^{(k)}]=[\sigma T_Q^{(k)}].
\tag{2}
\]

**Proof.** If \(Q\) has a loop, both tensors vanish, so suppose it is loopless. Repeatedly apply (1) to eliminate all internal vertices, discarding any term containing a loop before its next elimination. The sum is finite and boundary degrees are preserved in every nonzero term. Each remaining term is a loopless multigraph on \(B\), determined by its six edge multiplicities \(m_{ij}\). Its degree equations give

\[
m_{13}+m_{14}=m_{23}+m_{24},\qquad
m_{13}+m_{23}=m_{14}+m_{24}.
\]

Therefore \(m_{13}=m_{24}\) and \(m_{14}=m_{23}\), so the residual multigraph is unchanged by \(\sigma\). The tensor of each residual graph is consequently \(\sigma\)-invariant by relabeling its edges. The gluing pairing is invariant under simultaneous boundary permutations, so the quotient recurrence commutes with \(\sigma\). This proves (2). ∎

Relabeling the terminals gives the other two double transpositions with the corresponding equality of paired boundary degrees.

For a circular-planar four-terminal network, every forest partition is noncrossing. The double transpositions of four cyclically ordered points are dihedral symmetries, so they preserve the set of noncrossing partitions. Once the separately computed fact that \(C\) is nondegenerate on the span of the fourteen noncrossing partitions is used, (2) upgrades to the **entrywise** identity

\[
T_Q^{(k)}=\sigma T_Q^{(k)}
\tag{3}
\]

for such planar networks. Indeed, both sides lie in the tensor power of that nondegenerate subspace, where the kernel of \(C_k\) is zero. This is an invariance statement for the whole network, not an entrywise recurrence at each intermediate vertex. Intermediate transition graphs need not remain planar.

## Conversion to the Martin-sequence edge convention

For a base network \(Q\), define \(F_{Q,r}(\mathbf P)\) using \(k=2r\) ordered forests in which each original edge appears in exactly \(r\) colors, as in [five-twist.md](five-twist.md). Let \(Q^{[r]}\) replace each original edge by \(r\) distinct labeled copies. Then

\[
T_{Q^{[r]}}^{(2r)}=(r!)^{|E(Q)|}F_{Q,r}.
\tag{4}
\]

To see this, a forest cannot contain two parallel copies of the same edge. For each original edge, its \(r\) used colors therefore receive the \(r\) labeled copies bijectively, in \(r!\) ways, independently of every other edge.

If the original network is internally 4-regular, then \(Q^{[r]}\) is internally \(4r=2k\)-regular. If its paired boundary degrees agree, so do those after duplication. Applying (2), or (3) in the circular-planar case, and canceling the scalar in (4) proves the corresponding equality for \(F_{Q,r}\) for every positive integer \(r\). The transition graphs occurring during the proof need not be uniform edge duplications of a single base graph; they are handled by the labeled-edge convention throughout.

For the five-twist construction, the unit-weight quadrilateral-face condition makes the relative dual internally 4-regular, and invariance of the relevant outer-side edge totals makes its paired boundary degrees agree. These are exactly the hypotheses appearing in the proof of Theorem “thm:main” in the [supplied Schnetz source](../input/arxiv-2505.02578v1/source/main.tex). Transporting (3) back through the relative planar-dual forest map is the remaining separate step.

## Elementary support constraint

One useful all-index selection rule is also immediate. Suppose \(Q\) is internally 4-regular with \(v\) internal vertices, four boundary vertices, and total boundary degree \(D=\sum_i d_i\). Then \(|E(Q)|=2v+D/2\). If \(F_{Q,r}(\mathbf P)\ne0\), counting all forest edges in the \(2r\) colors gives

\[
r|E(Q)|=\sum_{i=1}^{2r}(v+4-|P_i|),
\qquad
\sum_{i=1}^{2r}|P_i|=r(8-D/2).
\tag{5}
\]

This constraint is preserved by the local quotient recurrence and by boundary permutation. It is useful for reducing a finite tensor calculation, but it is not required for the universal pairing proof above.
