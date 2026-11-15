# Five-twist boundary algebra

Research date: 2026-11-15. This initial route identified a proved obstruction to a naive boundary-partition recurrence.

Continuation: the obstruction described here has since been resolved in the universal gluing quotient. The [boundary quotient note](boundary-quotient.md) gives a proposed complete all-index proof for unit-weight direct five-twists, and the [integer dimension criterion](dimensional-lift.md) gives a second route through Mellin poles. The failed entrywise recurrence remains false and is retained below to identify the distinction.

## Source boundary

The supplied [five-twist source](../input/arxiv-2505.02578v1/source/main.tex), Theorem `thm:main`, proves a period identity for a planar four-terminal insertion whose internal faces satisfy a degree condition. For unit edge weights in dimension four, these internal faces are quadrilaterals. Relative planar duality turns the insertion into an internally 4-regular network, and an ordinary double transposition there corresponds to the desired reflection in the original insertion.

The [v2 revision](https://arxiv.org/html/2505.02578v2), immediately after equation (23), states that all direct identities within the four-regular class through eleven loops are already ordinary-twist consequences. The independent examples pass outside that class. The exceptional eight-loop pairs $P_{8,30},P_{8,36}$ and $P_{8,31},P_{8,35}$ are explicitly not explained by the five-twist. Thus a new proof of Martin invariance would need either a general identity or genuinely new higher-loop/in-between-class applications.

## Candidate formulation

Let $H=G\setminus\infty$, let $m=|E(H)|$, and write $\tau_H(x)=\sum_T\prod_{e\in T}x_e$. For a four-regular completion,

$$
a_r=[x_1^r\cdots x_m^r]\tau_H^{2r}
$$

counts ordered $2r$-tuples of spanning trees in which every original edge appears exactly $r$ times. The equivalent coefficient using the complementary graph polynomial gives the same number. The supplied Panzer–Yeats formula is $M(G^{[r]})=(r!)^m a_r/(2r)!$.

Cut $H$ into a planar insertion $Q$ and an exterior $E$ along four boundary vertices $B$. Restricting each spanning tree to either piece gives a spanning forest every component of which meets $B$. For an ordered tuple of boundary partitions $\mathbf P=(P_1,\ldots,P_{2r})$, define $F_Q(\mathbf P)$ to count such ordered forests in $Q$, with boundary partition $P_i$ in color $i$, and with every edge used exactly $r$ times.

If two boundary-rooted forests on pieces meeting only in $b=|B|$ vertices have boundary partitions $P,R$, their union is a spanning tree precisely when

$$
P\vee R=\{B\},\qquad |P|+|R|=b+1.
$$

The first condition expresses connectedness. The second follows from the edge count: the union has $|V(Q)|+|V(E)|-|P|-|R|$ edges and $|V(Q)|+|V(E)|-b$ vertices. Define $C(P,R)$ to be the indicator of these two conditions. Then the exact gluing formula is

$$
a_r=\sum_{\mathbf P,\mathbf R}F_Q(\mathbf P)F_E(\mathbf R)
\prod_{i=1}^{2r}C(P_i,R_i).
$$

This gives a finite, explicit target at each $r$. A relative planar-duality map on boundary-rooted forests, with the standard complementary noncrossing boundary partitions, is a natural way to transport this problem to the internally 4-regular dual insertion. Taking edge complements in each of $2r$ colors preserves the condition that each edge appears in exactly $r$ colors. The required partition-map convention and its compatibility with this particular gluing pairing still need a complete proof.

## False recursion lemma

A tempting argument would apply the Martin/Prüfer recurrence to each internal vertex of the dual insertion while preserving every $\mathbf P$, then reduce to a four-vertex multigraph. The final multigraph would have the degree constraints used in the established ordinary-twist proof. However, the required partitionwise recurrence is false, already for $r=1$.

Take the four-star with internal center $v$, boundary vertices $1,2,3,4$, and edges $v1,v2,v3,v4$. Color $v1,v2,v3$ with color one, and $v4$ with color two. Both color classes are spanning forests, including their isolated vertices, and every component meets the boundary. Their boundary partitions are

$$
P_1=123\mid4,
\qquad P_2=1\mid2\mid3\mid4.
$$

This tuple contributes one to $F_Q(P_1,P_2)$. Eliminating $v$ by any Martin transition leaves a perfect matching of the four boundary vertices. No subforest of a perfect matching can have a connected block containing three boundary vertices. Hence the same boundary-tensor entry is zero in every transition graph.

Therefore

$$
F_Q(\mathbf P)\ne\sum_{\tau}F_{Q_\tau}(\mathbf P)
$$

for this explicit $Q,\mathbf P$. This is a counterexample to the proposed auxiliary lemma, not to the main research proposition.

There is no contradiction with the paper's globally completed spanning-tree recurrence. If fixed exterior edges are also present, different partitions inside the patch can give the same connected tree after gluing. The local Prüfer bijection may change those patch partitions while preserving the complete tree condition. Its proof does not assert the stronger partitionwise property.

## Next algebraic target

The correct local object must retain the gluing pairing, or take a quotient by the relations invisible to admissible exterior completions. An explicit next task is to determine the subspace of boundary tensors generated by those completions, with the edge-usage condition in all $2r$ colors, and then test whether relative planar duality transports the ordinary-twist relation to the required reflection in that quotient.

At four terminals the uncolored partitions are finite (fifteen in total, fourteen noncrossing), so the basic gluing matrix is small. The real difficulty is the coupled edge-usage condition across the $2r$ colors and the restrictions that a four-regular completed exterior imposes. Replacing this by entrywise boundary-tensor invariance would discard an essential relation, as the four-star example proves.
