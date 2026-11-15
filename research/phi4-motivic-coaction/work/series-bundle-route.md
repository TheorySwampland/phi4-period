# Series bundle route

Date: 2026-11-15. The entry was reread in full. This is a new constructive extension of the five-edge theta calculation; no independent review of that calculation or the earlier duality route was performed.

## Status

The proposed result is a full open-variety and boundary comparison for edge subdivision, stronger than the published equality of graph-period spaces. The local elementary-transform calculation, core-subgraph correspondence, common blowup order, and initial indeterminacy calculation below have explicit arguments. A final-flag argument is given to address the additional global coverage issue. The resulting general bundle statement remains a **candidate awaiting review**, particularly its simultaneous-projection/flag lemma and the global inverse constructed from it. It must not yet be used as an established all-graph skeletal-generation theorem.

Even if the bundle statement is accepted, compatibility of individual face maps requires the endpoint-complex construction. In particular, the collision face has a connecting morphism; a zero stalk of the resulting extension-by-zero sheaf does not mean that its partial boundary map disappears.

## Proposed comparison

Let $G$ be a finite connected massless motic graph, and let $e$ be an edge that is not a bridge. Write $G_s$ for its subdivision, replacing $e$ by an ordered pair $a,b$ with a new bivalent vertex. Tadpoles are allowed. Let

\[
U_G=P^G\setminus Y_G,
\qquad
U_{G_s}=P^{G_s}\setminus Y_{G_s}.
\]

For every proper nonempty motic edge subset $\gamma\subsetneq E_G$, denote its boundary divisor by $D_\gamma$. This includes $D_{\{f\}}=D_f$ when $f$ is a tadpole; blowing up that Cartier center does not change the ambient variety, but its divisor still enters the formulas. Let $H$ be the pullback of the hyperplane class from $\mathbf P^{E_G}$, and set

\[
T_e=\sum_{\substack{\gamma\subsetneq E_G\text{ motic}\\e\in\gamma}}D_\gamma,
\qquad
L_e=\mathcal O(H-T_e).
\]

The candidate isomorphism is

\[
U_{G_s}\cong\operatorname{Tot}(L_e)|_{U_G}.
\]

The pulled-back coordinate $\alpha_e$ is divisible by the canonical section of $T_e$. Its quotient defines a section $s_e$ of $L_e$. If $e$ is not a tadpole, its zero divisor is the strict coordinate divisor $D_e$. If $e$ is a tadpole, the singleton term already removes $D_e$ from this divisor, and $s_e$ is nowhere zero. This distinction is necessary.

The two new coordinate boundary components become the endpoint divisors $u=0$ and $u=s_e$. Every other source boundary component is the pullback of its corresponding base component: a motic subset containing $e$ corresponds to its subdivided subset, and one excluding $e$ is unchanged. When $e$ is not a tadpole, the base divisor $D_e$ itself is accounted for by collision of the endpoint sections, rather than by a vertical boundary component. When $e$ is a tadpole, $D_e=D_{\{e\}}$ is vertical.

## Core correspondence

In type $(0,0)$, motic means that each edge lies in a cycle. A motic subgraph of $G_s$ cannot contain exactly one of $a,b$: the new bivalent vertex would become incident to just one selected edge, which would be a bridge. Conversely, replacing $a,b$ by $e$, or replacing $e$ by $a,b$, preserves the cycle condition.

Thus there is an inclusion-preserving bijection

\[
\gamma\longmapsto\gamma_s
=\begin{cases}
\gamma,&e\notin\gamma,\\
(\gamma\setminus\{e\})\cup\{a,b\},&e\in\gamma,
\end{cases}
\]

between motic subsets, preserving $h_\gamma$. It also applies to the full graph and to singleton tadpoles.

Both blowup constructions may use one common reverse-inclusion linear order on this poset. Indeed, incomparable coordinate centers intersect in the center belonging to the union of their edge sets. That union is motic and has already been blown up, or is the full edge set and has empty projective center. Their strict transforms are consequently disjoint when they become eligible. Adjacent incomparable centers therefore commute. This relates the common order to Brown's increasing-dimension order without changing the resulting model.

## Elementary transform

Let $M$ be smooth, $Z\subset M$ a smooth center, $L$ a line bundle, and $A\subset M$ a divisor containing $Z$. There is a natural open embedding

\[
\operatorname{Tot}(\pi^*L(-E))
\hookrightarrow
\operatorname{Bl}_{Z\cap 0_L}\operatorname{Tot}(L),
\qquad
\pi:\operatorname{Bl}_Z M\longrightarrow M.
\]

Here $Z\cap0_L$ denotes the zero section over $Z$, and $E$ is the exceptional divisor of the base blowup, interpreted as the original Cartier divisor when $Z$ has codimension one.

Locally write $I_Z=(z_1,\ldots,z_c)$ and let $u$ be the line coordinate. The source blowup has homogeneous direction coordinates $[z_1:\cdots:z_c:u]$. The open subset where some $z_i$ direction is nonzero is exactly the displayed total space: in the $z_i=t$ chart,

\[
z_j=t\xi_j,\qquad u=tU.
\]

Its complement is the strict transform of $\operatorname{Tot}(L)|_Z$. This complement is contained in the strict transform of the inverse image of $A$, because the latter contains $\operatorname{Tot}(L)|_Z$ before blowing up. If an equation $F$ of $A$ has multiplicity $m>0$ along $Z$, then on the displayed chart

\[
F=t^mF',
\]

and the strict transformed divisor is the inverse image of the strict transformed base divisor $F'=0$. The omitted pure-fiber direction has all $z_i$ directions zero and lies on the transformed divisor. This is the precise local reason that the graph comparison works when $h_\gamma>0$.

For a center equal to the full inverse image of $Z$, ordinary flat base change instead gives

\[
\operatorname{Bl}_{p^{-1}Z}\operatorname{Tot}(L)
\cong\operatorname{Tot}(\pi^*L).
\]

These are statements about open varieties, before choosing a Betti class.

## Application to the coordinate center

The linear sum projection

\[
[a:b:(\alpha_f)_{f\ne e}]
\dashrightarrow
[a+b:(\alpha_f)_{f\ne e}]
\]

is undefined only at $p=[1:-1:0:\cdots:0]$. Off $p$ its source is the total space of $\mathcal O(1)$ over the original base projective space. Choose $u=a$ and $\alpha_e=a+b$.

If $\gamma$ excludes $e$, its source coordinate center is the full inverse image of the base center. If $\gamma$ contains $e$, its source center is the zero section over the base center, since $a=b=0$ is equivalent to $u=\alpha_e=0$. The elementary transform therefore contributes exactly one twist $-D_\gamma$ in the second case, and none in the first.

The graph-polynomial identity is

\[
\Psi_{G_s}(a,b,\alpha)=\Psi_G(a+b,\alpha).
\]

The multiplicity at a motic coordinate center is $h_\gamma>0$. On the bundle charts, the strict graph equation thus remains the strict base equation, independent of $u$.

Iterating the open embeddings gives a natural candidate open immersion

\[
\iota:\operatorname{Tot}(L_e)\hookrightarrow P^{G_s},
\]

over the corresponding partial coordinate models, with graph-divisor pullback equal to the base graph divisor. At each step the expected center inside this open subset is the closure of the same dense original coordinate center, so the full-fiber/zero-section description is retained under strict transform.

There is a genuine global issue: a discarded locus lying in the graph divisor at one stage might meet a later center, whose exceptional points could escape the later strict transform. It is insufficient simply to repeat that the discarded locus used to lie in the divisor. The next two arguments are intended to address this issue directly.

## Initial indeterminacy

Let $R$ be the union of the edges lying on cycles of $G\setminus e$. Since $e$ is not a bridge, $G\setminus e$ is connected, and removing its bridges does not change its cycle rank. Hence

\[
h_R=h_G-1.
\]

$R$ is the largest motic subset excluding $e$. Contracting $R$ in $G$ yields a connected graph of cycle rank one with no bridge, so $G/R$ is a cycle containing $e$, possibly a one-edge tadpole.

If $R$ is empty, $G$ itself is a cycle and the claim follows directly from $\Psi_{G_s}=a+b+\sum_{f\ne e}\alpha_f$: the point $p$ lies in the graph hyperplane.

Otherwise every source coordinate center through $p$ is indexed by a motic $\gamma\subseteq R$, and the center indexed by $R$ is the first such center in the common order. All points above $p$ lie in its divisor $D_R$. Subsequent centers through $p$ are strict transforms of larger geometric linear spaces, not subvarieties contained in $D_R$; thus inverse image of this Cartier divisor remains its strict transform, including the exceptional fibers over its intersections with those centers. Centers not through $p$ have no effect on its inverse image. For singleton-tadpole $R$, the same assertion uses the coordinate divisor $D_R$ without a nontrivial blowup.

Brown's face decomposition gives

\[
D_R\cong P^R\times P^{G_s/R}.
\]

The second factor is the one-loop cycle obtained by subdividing $e$ in $G/R$, and has no proper motic blowup centers. Above $p$, its projective coordinates are $[1:-1:0:\cdots:0]$, which lie on its graph hyperplane. The graph-divisor factorization on $D_R$ therefore proves

\[
\pi_{G_s}^{-1}(p)\subseteq Y_{G_s}.
\]

This argument controls the entire inverse image, not just the generic point of its first exceptional divisor.

## Simultaneous projection and flag lemma

The proposed global coverage argument uses a concrete description of the coordinate wonderful model. For each motic subset $\gamma$, include the rational coordinate projection to $\mathbf P(\mathbf Q^\gamma)$; for the full set this is the original projective point. The iterated blowup is the closure of the simultaneous graph of these projections. One obtains this description inductively: the graph of a coordinate projection is the corresponding blowup, and previously extracted common exceptional factors do not change its projective ratios.

At a point of the final model, the proper motic boundary divisors through that point form a chain

\[
\varnothing=\delta_0\subsetneq\delta_1\subsetneq\cdots
\subsetneq\delta_r\subsetneq\delta_{r+1}=E_{G_s}.
\]

Include singleton motic divisors in this chain. Non-motic coordinate divisors may also pass through the point, but do not change the motic chain. The graph-divisor restriction factors through the projective graph polynomials of the layers $\delta_i/\delta_{i-1}$.

The needed coordinate lemma is the following. If $\gamma_s$ is motic and $i$ is the first index with $\gamma_s\subseteq\delta_i$, then its projective coordinate vector is the restriction of the vector on the layer $\delta_i/\delta_{i-1}$ to $\gamma_s\setminus\delta_{i-1}$, with zeros in the positions $\gamma_s\cap\delta_{i-1}$. This restricted vector is nonzero. Otherwise the point would lie on the additional motic boundary indexed by $\gamma_s\cup\delta_{i-1}$, contradicting that the displayed chain contains all motic boundary components through the point. This is also read directly from the flag charts in Brown §5.3: the deeper-layer parameters have extra vanishing factors, and the first surviving layer supplies the projective ratios.

Now suppose that folding $a,b$ to $a+b$ makes this projective $\gamma_s$-coordinate undefined. It must equal $[1:-1:0:\cdots:0]$ on the positions $a,b$ and the remaining edges. In particular $a,b\notin\delta_{i-1}$. By the union and quotient properties of motic subgraphs,

\[
K=(\gamma_s\cup\delta_{i-1})/\delta_{i-1}
\subseteq H_i=\delta_i/\delta_{i-1}
\]

is motic and contains both $a,b$. Contraction of edges excluding $a,b$ does not contract their new bivalent vertex, so they remain a series pair in $H_i$ and $K$.

After unsubdividing that pair, every parameter of the core subgraph $K$ is zero: its $e$ parameter is $a+b=0$, and all its other parameters were zero in the cancellation vector. Since $h_K>0$, every spanning-tree-complement monomial of the graph polynomial contains at least one parameter of $K$. Therefore $\Psi_{H_i}=0$ at the point. The face factorization places the point in $Y_{G_s}$, a contradiction.

Consequently, at every point outside $Y_{G_s}$, folding is defined simultaneously for every motic coordinate projection. Compatibility holds on the dense original open and hence on its closure. This gives the candidate global folding morphism

\[
f:U_{G_s}\longrightarrow P^G.
\]

This flag lemma is the main new global step and the part most deserving a separate review. It is not replaced by the weaker initial-indeterminacy argument.

## Global inverse and divisor bookkeeping

For a motic subset $\gamma$, the pulled-back coordinate ideal on its wonderful model has divisor

\[
\operatorname{div}(I_\gamma)
=\sum_{\substack{\delta\text{ proper motic}\\\delta\supseteq\gamma}}D_\delta.
\]

Singleton motic divisors are included. The simultaneous folding coordinates in the preceding lemma show that the folded ideal has the same local principal generator as the corresponding source ideal. Descending induction in the subset poset therefore gives

\[
f^*D_\gamma=D_{\gamma_s},\qquad f^*\mathcal O(H)=\mathcal O(H_s)
\]

on $U_{G_s}$. The homogeneous coordinate $a$ is divisible by the product of the source divisors $D_{\gamma_s}$ for $e\in\gamma$. Its quotient is a regular section of $f^*L_e$ and supplies the inverse fiber coordinate $u$.

The resulting map to $\operatorname{Tot}(L_e)$ is inverse to $\iota$ on the dense original open. Equality of the compositions extends by separatedness. The strict graph divisor also matches: the two graph polynomials agree under folding, the multiplicity at $\gamma$ is $h_\gamma=h_{\gamma_s}$, and the extracted divisor factors agree. Hence $f$ lands in $U_G$, giving the proposed isomorphism.

This global inverse is intended to settle the persistence problem without assuming that discarded sets remain harmless under arbitrary later blowups. Its validity rests on the explicit simultaneous-projection/flag lemma above.

## Boundary and framing

The total coordinate divisor of $a$ consists of its strict endpoint divisor and all motic source divisors containing $a,b$. Dividing by the latter gives $u=0$. The same calculation for $b$ gives $u=s_e$. Other coordinate components and all motic components are vertical, except that a non-motic base singleton $\{e\}$ is represented by collision of these endpoints.

For a non-tadpole edge, the elementary relative pushforward has the endpoint complex

\[
\mathbb Q_{U_G}
\xrightarrow{(1,1)}\mathbb Q_{U_G}^{\oplus2}
\xrightarrow{(1,-1)|_{D_e}}\mathbb Q_{D_e\cap U_G}
\]

in degrees $0,1,2$. It reduces to extension by zero across $D_e$, shifted by $-1$. Adding the vertical boundary produces the base relative cochain complex, shifted by $-1$. The singleton-tadpole case has no collision locus; its base divisor is already vertical. These are ordinary direct-image calculations, not compactly supported direct images.

The collision term retains a partial face map. Its inclusion corresponds, after canceling the diagonal endpoint summand, to the connecting map of the extension-by-zero triangle. Thus a full skeletal argument must retain this map rather than replacing the collision face by zero.

Over the positive base interior, $0\leq a\leq\alpha_e$ is the ordered interval fiber. Its relative class transports the positive simplex framing with the expected degree shift and no Tate twist. This identifies the graph-period comparison if the candidate bundle theorem is accepted; it does not by itself assemble arbitrary global skeletal extension data.

## Source

* Brown, [*Feynman amplitudes, coaction principle, and cosmic Galois group*](https://arxiv.org/abs/1512.06409v3), [local source](../input/arxiv-1512.06409v3/source/CoactionPhysics22.tex), §§3, 5 and 6: motic union/quotient properties, coordinate blowups and flag charts, and boundary product/factorization.
* Tapušković, [*The cosmic Galois group, the sunrise Feynman integral, and the relative completion of $\Gamma_1(6)$*](https://arxiv.org/abs/2303.17534), §3: the existing subdivision morphism and graph-period comparison. The stronger total-space statement in this note is a new proposed derivation, not attributed to that paper.
* The elementary-transform argument, maximal-core calculation, simultaneous-folding argument, and boundary bookkeeping are the exploratory derivations recorded here.
