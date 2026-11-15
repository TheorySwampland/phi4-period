# Graph reduction

Date: 2026-11-15.

Status: the graph-theoretic statements below have complete arguments, using one cited rigidity-circuit reduction theorem. The enumeration is exact up to graph isomorphism through eight loops. These results organize the input class; they do not establish an identity between canonical motivic amplitudes or prove coaction closure.

## Structural reduction

Let \(G\) satisfy the [authoritative problem](../input/08-phi4-motivic-coaction.md), and write \(n=|V_G|\), \(N=|E_G|\), and \(h=N-n+1\). Then

\[
N=2h=2n-2,\qquad n=h+1.
\]

The sole graph at \(h=1\) is the two-parallel-edge graph. A self-loop would already violate primitivity on its one-edge subgraph.

For \(h>1\), \(G\) is simple. Indeed, a self-loop or a pair of parallel edges would form a nonempty proper edge subgraph with \(N_\gamma\leq 2h_\gamma\).

For \(h>1\), every vertex has degree at least three. Suppose a vertex \(v\) has degree \(d\leq2\). The edge subgraph obtained by deleting its incident edges is nonempty because \(N\geq4\). Retain all \(n-1\) other vertices when computing its Betti number; isolated vertices do not change that number. If the remaining graph has \(c\geq1\) components, then

\[
h_\gamma=(N-d)-(n-1)+c=h-d+c\geq h-d+1.
\]

Consequently,

\[
N_\gamma-2h_\gamma\leq (2h-d)-2(h-d+1)=d-2\leq0,
\]

contradicting primitivity.

Thus every nonexceptional graph has degrees three and four, and

\[
\sum_{v\in V_G}(4-\deg v)=4n-2N=4.
\]

**Exactly four vertices are trivalent; all remaining vertices are four-valent.**

## Vertex-subset criterion

For a connected simple graph with \(N=2n-2\), the target primitivity condition is equivalent to

\[
e_G(S)\leq 2|S|-3
\quad\text{for every }S\subsetneq V_G,\quad 2\leq |S|\leq n-1. \tag{1}
\]

Here \(e_G(S)\) counts edges induced by \(S\).

For necessity, if the induced graph has \(c\) components and at least one edge, primitivity gives \(e_G(S)<2(|S|-c)\leq2|S|-2\). An edgeless set satisfies (1) directly.

For sufficiency, let a nonempty proper edge subgraph have edge-containing connected components \((S_i,F_i)\), \(1\leq i\leq c\). If \(S_i\) is a proper subset of \(V_G\), then (1) gives \(|F_i|\leq2|S_i|-3\). If a component spans \(V_G\), it is the sole component, and properness of the edge set gives \(|F_i|\leq N-1=2n-3\). In either case

\[
|F|\leq2\sum_i|S_i|-3c<2\sum_i|S_i|-2c.
\]

Since \(h_F=|F|-\sum_i|S_i|+c\), this is precisely \(|F|>2h_F\).

## Completion criterion

Add a vertex \(\infty\) and join it to the four trivalent vertices. The result \(\widehat G\) is a simple four-regular graph on \(h+2\) vertices.

For \(S\subseteq V_G\),

\[
|\delta_{\widehat G}(S)|=4|S|-2e_G(S).
\]

Every cut with at least two vertices on both sides has a unique side excluding \(\infty\), and that side satisfies \(2\leq|S|\leq n-1\). Therefore (1) is equivalent to

\[
|\delta_{\widehat G}(S)|\geq6
\quad\text{whenever both sides contain at least two vertices}. \tag{2}
\]

Conversely, deleting any vertex from a simple four-regular graph satisfying (2) gives a target primitive graph. The resulting graph is connected: if deletion disconnected it, a component with at least two vertices would yield a cut of size at most four, while a singleton component is impossible in a simple four-regular graph. Its degree and edge counts are the required ones.

This is purely a correspondence of graph classes. No equality of motivic amplitudes of different deletions is used here.

## Small loop

The structural reduction classifies the first cases without enumeration.

| Loop \(h\) | Graph class up to isomorphism | Reason |
| --- | --- | --- |
| 1 | Two-edge bubble | \(n=2\), \(N=2\); self-loops excluded |
| 2 | None | A simple graph on three vertices cannot have minimum degree three |
| 3 | \(K_4\) | Four vertices, all trivalent |
| 4 | Four-spoke wheel \(W_4\) | A simple five-vertex graph with degrees \(4,3,3,3,3\) is \(K_5\) minus two disjoint edges |
| 5 | Three distinct decompletions of two completions | The completions are complements of \(C_7\) and \(C_3\sqcup C_4\) |

For \(h=5\), a four-regular graph on seven vertices has a two-regular complement, so these are the only possibilities. Both meet (2): every cut can be tested on a side of size two or three, and simplicity gives \(4s-2e(S)\geq6\). The complement of \(C_7\) is vertex-transitive, while the complement of \(C_3\sqcup C_4\) has two vertex orbits. This gives three decompletions.

This classification does not by itself identify the corresponding canonical motivic amplitudes with zeta values.

## Rigidity connection

Condition (1), together with \(N=2n-2\), is exactly the combinatorial definition of a circuit of the generic two-dimensional rigidity matroid, also called a \((2,3)\)-circuit or Laman circuit. Thus, except for the bubble,

\[
\{\text{target primitive }\phi^4\text{ graphs}\}
=
\{\text{simple }(2,3)\text{-circuits with maximum degree }4\}.
\]

For the terminology and equivalence, see Jackson–Jordán, [*Connected rigidity matroids and unique realizations of graphs*](https://doi.org/10.1016/j.jctb.2004.11.002), Lemma 2.15; an [accessible author-paper copy](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/JacksonJordan:Rigidity.pdf) contains the statement on printed page 10. The equivalence needed here was proved directly above.

The non-elementary input is the Berg–Jordán admissible-node theorem: every three-connected rigidity circuit with at least five vertices has a trivalent vertex whose removal, followed by adding an edge between two of its neighbors, gives another rigidity circuit. Jackson–Jordán restate a stronger quantitative version as Theorem 5.8 on printed page 22, citing Berg–Jordán, *A proof of Connelly's conjecture on 3-connected circuits of the rigidity matroid*, JCTB 88 (2003), 77–97, Theorem 3.8.

The theorem applies to the exact graph class here. Moreover, its reduction preserves the \(\phi^4\) degree bound: removing the trivalent vertex decreases three degrees, and adding the new edge restores two of them without increasing any degree beyond its original value. The smaller circuit has minimum degree three, so the third neighbor necessarily had degree four in the original graph. The reduction lowers \(n\), \(N\), and \(h\) by \(1\), \(2\), and \(1\), respectively.

For a graph that is not three-connected, a two-vertex separation gives the alternative reduction below. The circuit property excludes a one-vertex separation: summing the proper-edge sparsity inequalities over its pieces would give \(N<2n-2\).

### Two-sum

Suppose \(\{a,b\}\) separates a circuit, with nonempty sides \(A\) and \(B\), no edges between \(A\) and \(B\), and \(V_G=A\sqcup B\sqcup\{a,b\}\). Applying (1) to \(A\cup\{a,b\}\) and \(B\cup\{a,b\}\), and comparing their total with \(N=2n-2\), forces \(ab\notin E_G\) and

\[
e_G(A\cup\{a,b\})=2|A|+1,\qquad
e_G(B\cup\{a,b\})=2|B|+1.
\]

Add \(ab\) separately to each side to obtain \(G_A\) and \(G_B\). Each has the circuit edge count. For a proper subset \(T\) in one side that contains \(a,b\), applying (1) to \(T\) united with the entire other side improves the old bound to \(e_G(T)\leq2|T|-4\); adding \(ab\) therefore still gives (1). Subsets not containing both endpoints are unchanged. Thus both children are circuits.

Every circuit has minimum degree three. Consequently,

\[
4\geq\deg_G(a)=\deg_{G_A}(a)+\deg_{G_B}(a)-2\geq4,
\]

and the same holds for \(b\). Both endpoints have degree three in both children; all other degrees are unchanged. Hence both children remain in the target \(\phi^4\) graph class. Their loop numbers satisfy

\[
h_G=h_{G_A}+h_{G_B}-1.
\]

These inequalities also imply that deleting \(a,b\) produces exactly two components in this bounded-degree class; three components would force degree at least six at an endpoint.

Reversing the operation identifies two trivalent endpoint pairs in two circuits and deletes the identified edge. This is a graph-theoretic two-sum.

### Inductive consequence

Every nonexceptional target graph can therefore be reduced to copies of \(K_4\) by a finite sequence of:

* Inverse Henneberg II moves on three-connected pieces.
* Splittings at two-vertex separations.

Each intermediate piece remains in the target graph class. This is an all-loop graph-construction theorem, rather than a finite-loop observation.

The missing step is motivic. The construction supplies no comparison between the distinguished de Rham and Betti framings before and after a Henneberg move. In particular, an induction claiming that every nontrivial conjugate belongs to strictly lower-loop amplitude spans would conflict with the known eight-loop obstruction discussed in the authoritative input. A useful motivic version must accommodate same-loop auxiliary graphs or use a mechanism that does not impose that stronger loop filtration.

## Exact enumeration

[graph_enumeration.py](graph_enumeration.py) uses nauty `geng` to generate every connected simple graph with \(n=h+1\), \(N=2h\), and degrees in \(\{3,4\}\), once up to isomorphism. It filters by (2), canonicalizes completions with `labelg`, and records one exact rigidity-circuit reduction for each graph. The graph6 key of every reduction child is required to occur in a lower-loop part of the same dataset.

Run from the repository root:

```sh
uv run --no-project --with networkx==3.7 research/phi4-motivic-coaction/work/graph_enumeration.py --max-loop 8
```

Tool provenance for this run: nauty 2.9.3 (`geng`, `labelg`, installed under `/opt/homebrew/bin`), NetworkX 3.7. The command completed successfully on 2026-11-15 and produced [graph-enumeration.json](graph-enumeration.json).

| Loop | Candidate graph | Primitive graph | Completion class | Three-connected graph reduced by Henneberg II | Graph split by two-sum |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 1 | 1 | Base \(K_4\) | 0 |
| 4 | 1 | 1 | 1 | 1 | 0 |
| 5 | 3 | 3 | 2 | 2 | 1 |
| 6 | 11 | 10 | 5 | 9 | 1 |
| 7 | 50 | 44 | 14 | 39 | 5 |
| 8 | 285 | 248 | 49 | 231 | 17 |

The exceptional counts are one graph at one loop and none at two loops. Completion classes are retained only as an index: all 248 distinct eight-loop decompletions remain separate amplitude candidates. Graph6 strings encode simple graphs; the multigraph bubble is stored separately by its repeated edge list.

The enumeration reaches the first known non-mixed-Tate loop order without assuming motivic completion, twist, or product identities. It gives an explicit finite input set and reduction history for exploring canonical framing maps there. It does not calculate any coaction.
