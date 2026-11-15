# Literature route

Date: 2026-11-15. Scope: the canonical primitive φ⁴ amplitude span in the full realization category fixed by [the problem](../input/08-phi4-motivic-coaction.md). The entry and the input authority statement were read in full. This is an exploratory record, not an independent verification of the cited papers.

## Outcome

The targeted literature search did not locate a proof or counterexample to the specified proposition. This is a statement about the search, not proof that no resolution exists. A useful result beyond the three supplied papers is Tapušković’s construction of a motivic morphism for edge subdivision. It supplies one of the graph-period relations proposed in Brown’s programme, while leaving the conversion to the physical primitive amplitude span unresolved.

## Source

| Primary source | Relevant result | Boundary for this task |
| --- | --- | --- |
| [Tapušković, arXiv:2303.17534v1](https://arxiv.org/html/2303.17534), Proposition 1.2 / Proposition 3.3, Corollary 1.3 / Corollary 3.4, §1.4 | A morphism from the motive of an edge-subdivided graph to the original graph motive tensored with the trivial interval motive gives identities of framed motivic periods. The paper identifies this with Brown’s proposed invariance under edge subdivision in the constant case. | The comparison uses changed de Rham forms. Subdivision changes the physical graph class. It is not the whole series-parallel programme, and §1.4 explicitly leaves global de Rham-form spanning unresolved. |
| [Brown, arXiv:2101.04419v4](https://arxiv.org/html/2101.04419v4), Theorem 9.3, §9.5, §9.5.1, §10.2 | Stokes relations for canonical invariant-form graph integrals hold motivically; an example relates the canonical forms on the five-spoke wheel and five-loop zig-zag. | §9.5 still asks Galois stability of the canonical-form span, and §9.5.1 distinguishes it from the physical integrand span. A numerical reduction involving the four-spoke wheel is distinguished from a constructed cohomological relation. |
| [Belkale–Brosnan, *Matroids, motives, and a conjecture of Kontsevich*](https://math.umd.edu/~pbrosnan/Papers/motivesduke.pdf), Theorem 0.6 | Classes of graph complements generate an appropriately localized Grothendieck ring as a module. | Graphs are unrestricted and the theorem concerns classes modulo stratification. It does not preserve the simplex Betti framing or the distinguished physical de Rham framing. |
| [Borinsky–Schnetz, *Graphical functions in even dimensions*, arXiv:2105.05015v3](https://arxiv.org/abs/2105.05015v3), revised 2026-06-08 | Analytic graphical-function theory, updated to incorporate a technical erratum. | No general theorem identifying all resulting evaluations with Brown’s canonical motivic amplitudes was located. |
| [Borinsky–Schnetz, *Recursive computation of Feynman periods*, arXiv:2206.10460v2](https://arxiv.org/abs/2206.10460v2) | Recursive transformation rules and extensive φ³ period calculations provide further evidence for coaction structure and related number content. | Evidence and an evaluation method do not establish the selected full φ⁴ assertion. |
| [Schnetz, *φ³ theory at six loops*, arXiv:2505.15485v2](https://arxiv.org/abs/2505.15485v2), §1; also supplied locally | Results are described as consistent with the coaction conjectures. | The article does not claim a general proof of primitive φ⁴ coaction closure. |

The 2026 papers [*A Graphical Coaction for FRW Wavefunction Coefficients*](https://arxiv.org/abs/2603.25703) and [*A Graphical Coaction for FRW Integrals from Partial/Relative Twisted (Co)homology*](https://arxiv.org/abs/2606.13627) concern cosmological wavefunction integrals and decorated graph constructions. Their stated theorems do not identify the fixed Brown amplitude span or prove its stability.

## Subdivision obstruction

The following elementary deduction explains why the new subdivision theorem is an auxiliary relation rather than a direct production rule for generators of V.

**Lemma.** Apart from the one-loop double-edge graph, every graph admitted by the problem is simple and has minimum vertex degree at least three.

**Proof.** A self-loop has one edge and first Betti number one, so it violates the required strict inequality as a proper subgraph. It cannot be the whole graph because its edge count is not twice its Betti number. A parallel pair has two edges and first Betti number one, so it also violates the strict inequality unless it is the whole graph. A degree-one vertex contributes an edge whose deletion leaves the loop number unchanged; the remaining nonempty edge subgraph then has one fewer edge than twice its loop number. For a degree-two vertex with distinct neighbours, delete its two incident edges. If the rest remains connected, its loop number drops by one and its edge count is exactly twice that loop number. If the rest disconnects, its loop number does not drop and the inequality fails even more strongly. The remaining edge set is nonempty outside the double-edge exception. Each case contradicts primitivity. ∎

Subdivision changes the counts by

\[
(|E|,|V|,h)\longmapsto(|E|+1,|V|+1,h).
\]

Consequently a subdivision of an admissible graph leaves both the condition |E|=2h and the minimum-degree condition. Reinterpreting the resulting integral in another dimension does not put it into the specified four-dimensional span. Any use of subdivision in a proof therefore needs a further rational linear identity with admissible amplitudes, proved with the correct framings.

## All-order result already available

Brown’s supplied source, §9.3, proves

\[
W_2\mathcal H^{\mathfrak m}_{0,0}=\mathbb Q,
\]

using Hodge-theoretic weights. Hence every element in the Galois orbit span of a primitive amplitude that lies in weight at most two is rational and belongs to V, since the double-edge graph gives the unit. This is an unconditional low-weight constraint on every loop order. It is not a proof that the entire orbit belongs to V.

Brown’s §9.5 proposal to reach

\[
W_7\mathcal H^{\mathfrak m}_{0,0}
=\mathbb Q\oplus\mathbb Q\zeta^{\mathfrak m}(3)
\]

is conditional on graph-period relations in his programme. The newly located subdivision result is relevant, but does not by itself establish the whole series-parallel relation, all needed low-graph computations, or the identification of physical framings. The weight-seven statement must remain conditional in this research record.

## Follow-up

* Use the subdivision morphism as a concrete model for constructing identities of relative cohomology with controlled simplex framing. Investigate edge duplication and duality separately; do not label the full series-parallel relation proved from subdivision alone.
* Try to construct Brown’s suggested relative-cohomology comparison between the canonical invariant form on the five-spoke wheel and the physical four-spoke wheel amplitude. A successful explicit comparison would establish a bridge between two currently distinct families of motivic graph integrals.
* For an actual closure proof, target only the cyclic Galois subrepresentation generated by a physical class. Spanning every class in the full graph motive is stronger than necessary and encounters the known issue of non-global relative de Rham classes.
* For a non-mixed-Tate example, the sunrise calculation demonstrates that additional graph operations can represent genuine conjugates. Transferring this mechanism to the constant primitive φ⁴ setting requires a new construction; the generic-mass sunrise itself is outside the problem.

## Search record

Searches on 2026-11-15 combined “phi4”, “phi^4”, “motivic”, “coaction conjecture”, “cosmic Galois”, “graphical functions”, “canonical integrals”, and year terms 2024, 2025, 2026. Candidate results were checked against primary papers or author manuscripts. Search-engine update timestamps were not treated as publication dates: several old Brown and Panzer–Schnetz items appeared with recent crawl or repository-update dates. The important new-to-this-unit references were discovered by following structural terms, not by a date-only search.

The graphical-function/canonical-integral branch was explored with a delegated agent. Its source-linked findings are incorporated above. No general resolution was inferred from an abstract, a numerical evaluation, a graph-hypersurface class, or stability of an enlarged period space.
