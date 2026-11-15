# Canonical completed triangle product

Date: 2026-11-15. The entry was reread in full. This note combines the recorded canonical two-sum and completion comparisons with an explicit completed-graph construction. It removes the earlier fixed-decompletion restriction to at most two copies of the selected six-loop amplitude. The new deduction awaits review and does not assume a canonical MZV evaluation of that amplitude.

## Result

Let $\mathcal C_2$ be the class of simple completed primitive four-regular graphs with two specified edge-disjoint triangles. For a completed graph $C$, write $P_C^{\mathfrak m}$ for the canonical amplitude of any decompletion; this is well defined by [canonical completion invariance](position-space-route.md).

The canonical amplitudes of $\mathcal C_2$ are closed under multiplication: the product of two of them is the canonical amplitude of another member of $\mathcal C_2$. The unit is supplied separately by the one-loop bubble. In particular, with

\[
\mathcal A_Z=\mathbb Q[I_{Z_n}^{\mathfrak m}:n\ge3],
\qquad J=I_{C_{6,3}\setminus\{1\}}^{\mathfrak m},
\]

one has the stronger inclusion

\[
\boxed{\mathcal A_Z[J]\subseteq V.}
\tag{1}
\]

Every monomial on the left, with arbitrary finite power of $J$, is represented by one canonical primitive $\phi^4$ graph. In particular, $J^m$ has a representative of loop order $5m+1$ for every $m\ge1$.

This is a product-realization theorem. It neither evaluates $J$ nor, by itself, proves Galois stability of the algebra. A canonical evaluation and its coaction remain separate inputs.

## Gluing rule

Let $C_1,C_2$ be simple completed primitive four-regular graphs on otherwise disjoint vertex sets. Choose triangles $T_i$ and a bijection between their vertices. Identify the three corresponding vertices, called the ports $P=\{p_0,p_1,p_2\}$, and delete all six original triangle edges. Denote the result by

\[
C=C_1\mathbin{\#_\triangle}C_2.
\]

There are no edges left between ports. Every port has two surviving incident edges from each factor, hence degree four. No other degree changes. The graph is simple because the only potential coincident edges under the identifications were the port-port triangle edges that have been deleted.

Removing three edges cannot disconnect either factor: its completed primitive cut criterion implies edge connectivity at least four. Therefore the glued graph is connected. Its size is

\[
|V(C)|=|V(C_1)|+|V(C_2)|-3,
\qquad
|E(C)|=|E(C_1)|+|E(C_2)|-6.
\tag{2}
\]

The three ports form a vertex separator between the two nonempty factor interiors.

## Primitive cut proof

For a vertex subset $S\subset V(C)$, write $S_i=S\cap V(C_i)$, with the ports interpreted in both factors, and let $k=|S\cap P|$. The exact cut identity is

\[
\boxed{
|\partial_C S|
=|\partial_{C_1}S_1|+|\partial_{C_2}S_2|-2k(3-k).}
\tag{3}
\]

Each removed triangle has $k(3-k)$ edges crossing the partition; every other edge is retained once.

Suppose $2\le|S|\le|V(C)|-2$.

* If $k=0$, each nonempty $S_i$ has boundary four when it is a singleton and at least six otherwise. Both $S_i$ empty would make $S$ empty. A single nonempty singleton would make $S$ a singleton. Thus their sum is at least six, or at least eight when both are singletons. Equation (3) gives the required bound. Complementation gives the $k=3$ case.
* If $k=1$, each $S_i$ contains the selected port and its complement contains the other two ports. Thus its cut is four only if $S_i$ is precisely that singleton port; otherwise its cut is at least six. If both cuts were four, then $S$ itself would be that singleton. Hence (3) gives at least $6+4-4=6$. Complementation gives the $k=2$ case.

Every nontrivial cut of $C$ therefore has at least six edges. By the completed cut criterion in [graph-route.md](graph-route.md), every decompletion of $C$ is a primitive logarithmic graph with maximum degree four. This proves the graph-class condition directly; no numerical period argument is involved.

## Canonical frame comparison

Delete one glued port, say $p_0$, and set

\[
H_i=C_i\setminus\{p_0\},\qquad G=C\setminus\{p_0\}.
\]

In $H_i$, the other two ports $p_1,p_2$ are trivalent, and their triangle edge $e_i=p_1p_2$ is present. Consequently it is an eligible edge for [the canonical two-sum identity](product-route.md). On the labeled edge sets,

\[
\boxed{G=H_1\mathbin{\oplus_2}H_2.}
\tag{4}
\]

Indeed, deleting $p_0$ removes the two incident triangle edges in each factor, and the two-sum removes the two remaining copies of $p_1p_2$. All other edges are exactly the ones retained by the completed construction.

The existing two-sum comparison is an identity of Brown's distinguished de Rham and simplex Betti frames, established on a common relative pair. Therefore

\[
I_G^{\mathfrak m}=I_{H_1}^{\mathfrak m}I_{H_2}^{\mathfrak m}.
\]

Canonical completion invariance identifies each of these with the canonical amplitude assigned to its completed graph. Thus

\[
\boxed{P_C^{\mathfrak m}=P_{C_1}^{\mathfrak m}P_{C_2}^{\mathfrak m}.}
\tag{5}
\]

No further integration comparison or endpoint limiting argument is introduced here. This uses only the already recorded canonical two-sum and completion maps. There is no automorphism or triangle-order symmetry factor: the ports, edges and positive simplex coordinates are labeled, and the two-sum has multiplicity one. Every bijection of the two triangles gives the same product amplitude by the same argument.

The completion comparison is used only for distinguished amplitudes. Equality of all relative graph motives with arbitrary de Rham frames is neither needed nor claimed.

## Retaining two marks

Assume $T_i$ is one of two edge-disjoint marked triangles in $C_i$, and let $U_i$ be the unused one. Two edge-disjoint triangles in a simple graph share at most one vertex: sharing two vertices would force their common edge.

Consequently every edge of $U_i$ survives deletion of $T_i$, and $U_i$ has at most one vertex among the ports. After gluing, the two surviving triangles $U_1,U_2$ can share at most one port and cannot share an edge. They provide two marks for the output graph.

This proves closure of $\mathcal C_2$ under (5). Repeating the construction realizes any finite product of its canonical amplitudes. For factors of decompletion loop orders $h_1,\ldots,h_r$, equation (2) gives

\[
h_{\mathrm{product}}=1+\sum_{i=1}^r(h_i-1).
\tag{6}
\]

The marked triangles need not share the vertex chosen for a previous decompletion. Before the next product, completion invariance allows a new chosen port to serve as the deleted vertex. That change is the additional operation absent from the earlier fixed-decompletion matching count.

## Six-loop marked factor

The version-locked [ancillary edge list](marked-product-source.json) for $C_{6,3}$ is

\[
\{12,13,14,17,23,24,28,35,36,45,46,57,58,67,68,78\}.
\]

Its triangles are exactly

\[
123,\qquad124,\qquad578,\qquad678.
\]

Choose $123$ and $578$. They are even vertex-disjoint, although edge-disjointness is all the construction needs. Hence $C_{6,3}\in\mathcal C_2$.

Each standard zigzag completion also lies in $\mathcal C_2$. For $C_N^{1,2}$ with $N\ge5$, the triangles $\{0,1,2\}$ and $\{2,3,4\}$ are edge-disjoint. Equivalently, the two eligible disjoint edges already recorded for a standard zigzag decompletion become two edge-disjoint triangles through its completion vertex. Its completed primitivity is the existing cut proof in [marked-product-route.md](marked-product-route.md).

Together with the unit bubble, (5)–(6) prove (1). A monomial

\[
J^m\prod_{n\ge3}(I_{Z_n}^{\mathfrak m})^{a_n}
\]

with finite support is represented at loop order

\[
1+5m+\sum_{n\ge3}a_n(n-1),
\]

when it is nonconstant. The empty monomial uses the one-loop bubble.

## Explicit third power

[triangle_product.py](triangle_product.py) implements the labeled construction and checks its exact two-sum decompletion. Starting with the two marked triangles of $C_{6,3}$, it constructs $J^2$ and then $J^3$, using a different port as the deleted vertex at the second step. The [retained output](triangle-product.json) contains the complete edge lists, port maps, retained triangle marks and cut histograms.

| Amplitude | Completed vertices | Completed edges | Decompletion loop order | Nontrivial unordered cuts checked | Minimum cut |
| --- | ---: | ---: | ---: | ---: | ---: |
| $J^2$ | 13 | 26 | 11 | 4,082 | 6 |
| $J^3$ | 18 | 36 | 16 | 131,053 | 6 |

The $J^3$ graph retains the triangles $(10,12,13)$ and $(15,17,18)$ in the script's labels, so it can be multiplied again. The complete source hash is recorded. No previously computed graph census or old period certificate was rerun.

Run:

```sh
uv run --no-project python research/phi4-motivic-coaction/work/triangle_product.py
```

The finite calculation is a reproducible illustration of the general construction, not its induction proof. The latter is supplied by (3), (4), and the retained-mark argument.

## Relation to the earlier limitation

The earlier [matching constraint](marked-product-route.md) is correct for successive eligible two-sums in fixed decompletions. A singly marked decompletion consumes its only eligible edge, so that construction can use at most two such factors. Every decompletion of $C_{6,3}$ individually has matching number one; that fact is unchanged.

However, the completed product still has unused triangles that can be exposed by a different decompletion. The completion comparison is now available canonically, and it resets the relevant edge-mark geometry before the next two-sum. Thus the earlier bound is not a bound on products after allowing completion at intermediate steps. The construction above explicitly realizes its formerly excluded third power and proves the arbitrary-power statement.

The analytic completed triangle product and the ring generated by two-triangle graph periods are recorded in Panzer–Schnetz, [*The Galois coaction on $\phi^4$ periods*, §5.2](https://arxiv.org/abs/1603.04289v2), with the [local source](../input/arxiv-1603.04289v2/source/coaction.tex) at the product-identity theorem and following paragraph. The present canonical conclusion uses the separately recorded framed two-sum and completion arguments; it is not inferred from the numerical theorem.

Nothing here proves product closure for every primitive amplitude, since triangle-free completions do not belong to $\mathcal C_2$. Nor does it identify the Galois conjugates of an arbitrary graph with generators of this algebra. The full conjecture remains open.
