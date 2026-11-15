# Cut rigidity of the exceptional transition cores

Research date: 2026-11-15. The generic symbolic cores obtained from \(P_{8,35}\) and \(P_{8,36}\) after one, two, or three independent vertex transitions are fixed, up to graph isomorphism, by every available compensated four-vertex twist. They have no three-vertex product cut and no planar decompletion. A general lemma also excludes nontrivial edge cuts identically equal to the regular degree \(4r\).

These results obstruct a termwise proof by the indicated direct graph moves. They do not exclude summation identities, parameter transformations beyond relabeling, special parameter faces, coefficient-level duality, or weighted Fourier-split constructions.

## Parameter and support convention

The graph family \(K_{G,U}\) is defined in [exceptional-pair.md](exceptional-pair.md): the independent set \(U\) is removed, every surviving old edge has multiplicity \(r\), and at each removed vertex \(u\) the three opposite matching types have multiplicities \(a_u,b_u,c_u\), where

\[
a_u+b_u+c_u=r.
\]

The generic parameter region means \(a_u,b_u,c_u>0\) for every \(u\). On this region every coefficient in the original nonnegative edge expressions remains positive, so the support graph is constant. Setting all triples to \((1,1,1)\) computes this support exactly; it is not a numerical approximation to a Martin invariant.

The [script](weighted_core_cut.py) enumerates all independent sets of sizes one through three in the four source graphs, all three- and four-vertex separators of each resulting support, and all planar vertex deletions. It also records the exact canonical cut forms in coordinates \((r,a_1,b_1,\ldots)\), with \(c_u=r-a_u-b_u\). Its [result](weighted-core-cut.json) contains the labeled witnesses.

## Generic support census

The four source graphs produce \(204\) cores in total. None has a three-vertex separator.

| Source | Removed vertices | Number of cores | Cores with a four-cut | Total four-cuts | Cores with a planar decompletion |
| --- | --- | --- | --- | --- | --- |
| \(P_{8,30}\) | 1 | 10 | 10 | 56 | 0 |
| \(P_{8,30}\) | 2 | 25 | 25 | 59 | 0 |
| \(P_{8,30}\) | 3 | 16 | 10 | 10 | 0 |
| \(P_{8,31}\) | 1 | 10 | 10 | 52 | 2 |
| \(P_{8,31}\) | 2 | 25 | 24 | 60 | 9 |
| \(P_{8,31}\) | 3 | 17 | 14 | 23 | 8 |
| \(P_{8,35}\) | 1 | 10 | 10 | 50 | 0 |
| \(P_{8,35}\) | 2 | 25 | 24 | 48 | 0 |
| \(P_{8,35}\) | 3 | 16 | 0 | 0 | 0 |
| \(P_{8,36}\) | 1 | 10 | 10 | 50 | 0 |
| \(P_{8,36}\) | 2 | 25 | 25 | 45 | 0 |
| \(P_{8,36}\) | 3 | 15 | 0 | 0 | 0 |

For the target labels \(35,36\), every four-cut occurring in the first two rows of removals has exactly two complementary components, one a singleton. In every case that singleton vertex had no neighbor in \(U\) in the original graph. Thus none of its four incident edges has been altered by a transition, and all four multiplicities remain exactly \(r\), as symbolic functions of the transition parameters.

For three removed vertices there is no four-cut at all on either target side.

## Why every target twist is trivial

Consider a four-vertex separator \(S\) isolating a vertex \(w\) whose four incident multiplicities equal \(r\). The contribution from the singleton side to each boundary degree is therefore \(r\). Permuting \(S\) by any double transposition merely permutes four equal spokes.

A compensated twist may first allocate edges between vertices of \(S\) to the chosen side to balance the paired boundary degrees. With the singleton spokes already balanced, the allocated boundary multigraph must itself have paired degrees equal. For \(\sigma=(12)(34)\), these equations force

\[
x_{13}=x_{24},\qquad x_{14}=x_{23}.
\]

Hence that boundary multigraph is also fixed by \(\sigma\). The singleton-side twist leaves the whole weighted graph unchanged.

Twisting the opposite side is equivalent, after globally relabeling the four boundary vertices by \(\sigma\), to twisting the singleton side. Consequently it produces an isomorphic weighted graph. A side with no interior vertices likewise produces only the four-vertex base case, where paired degree balance forces invariance.

The census therefore proves that every generic core of \(P_{8,35}\) or \(P_{8,36}\) obtained by one, two, or three independent transitions has a singleton orbit under compensated four-vertex twists, modulo graph isomorphism. This does not depend on a numerical parameter specialization.

In particular, a chain consisting only of valid compensated twists cannot enter one of these targets from a nonisomorphic weighted core: every twist is an involution, so reversing the last nontrivial step would contradict target rigidity. Combined with the prior exclusion of direct core isomorphism under the tested parameter permutations, this excludes adding twist chains to that particular termwise identification strategy.

## A general edge-cut lemma

**Proposition.** Let \(G\) be a cyclically six-edge-connected four-regular graph, let \(U\) be an independent vertex set, and give its simultaneous transition core the independent triples described above. If a cut of the remaining vertex set has at least two vertices on each side, its weight cannot be identically \(4r\) as a function of the triples.

**Proof.** Let \(A|B\) be such a cut. For a removed vertex \(u\), write \(j_u\) for the number of its original neighbors in \(A\). Its added matching edges contribute to the cut:

\[
\begin{array}{c|c}
j_u & \text{contribution}\\
\hline
0\text{ or }4 & 0\\
1\text{ or }3 & r\\
2 & 2(r-t_u)
\end{array}
\]

In the last line, \(t_u\) is the matching parameter pairing the two neighbors in \(A\) together and the two neighbors in \(B\) together. The other two matching types have two crossing edges each.

At fixed \(r\), each triple can vary independently of every other triple. Thus a cut expression involving a \(j_u=2\) term is nonconstant in \(t_u\); it cannot be identically \(4r\). There is no cancellation with another removed vertex because its parameters are independent.

Suppose then that no \(j_u\) equals two. Assign each removed vertex to the side containing the majority of its original neighbors. Because \(U\) is independent, the original cut obtained this way has no additional edges joining assigned removed vertices. The table shows that the core cut weight is exactly \(r\) times the size of this original cut. Both original sides still contain at least two vertices. Cyclic six-edge connectivity therefore makes its size at least six, so the core cut weight is at least \(6r\), not \(4r\). ∎

The exact canonical-form calculation finds no identically \(4r\) nontrivial edge cut in any of the \(204\) cores, in agreement with this general argument. The only constant multiples of \(r\) found are at least six.

The statement is about an identity in the parameters. A nonconstant cut form may equal \(4r\) on a special parameter hyperplane, and the factorization theorem may apply there. Such a special locus cannot provide a uniform generic factorization of the entire factorial sum.

## Boundary of direct duality

The support census rules out every planar decompletion on the two target sides. There is also an independent degree obstruction to applying ordinary decompletion duality to the actual expanded multigraph cores.

If decompletions of regular graphs of degrees \(d_1,d_2\) are planar dual, Euler's formula and the regular edge counts imply

\[
\frac1{d_1}+\frac1{d_2}=\frac12.
\]

Indeed, if the first completion has \(n_1\) vertices and its decompletion has \(e=d_1(n_1-2)/2\) edges, then the dual decompletion has \(e-n_1+3\) vertices. Completing the latter adds one vertex, so its regular edge count is \(e=d_2(e-n_1+2)/2\), giving the displayed relation.

For a transition core \(d_1=4r\), this forces

\[
d_2=2+\frac{2}{2r-1},
\]

which is not an integer for any \(r\geq2\). Thus even the planar supports found on the \(P_{8,31}\) side cannot be directly dualized into another regular completion at generic sequence index. The same degree restriction is stated in the supplied Panzer–Yeats source immediately before its duality corollaries.

This obstruction does not rule out duality on a compressed base polynomial. Parallel edges dualize to series chains, and a useful coefficient-level identity could retain those chains, change exponents, or introduce a different graph class. Those operations require an additional argument rather than the regular-graph duality corollary alone.

## Reproduction and scope

Run:

    uv run --with networkx research/martin-sequence-completeness/work/weighted_core_cut.py

The inputs are the version-locked graph records already used by [exceptional-pair.md](exceptional-pair.md). The computation concerns support separators, planarity, original adjacency to \(U\), and exact linear edge-cut forms. It does not recompute a finite prefix of the exceptional Martin sequences.

No proof or refutation of the exceptional all-index identities follows. The result narrows the route: a successful argument needs a summation transformation, a different reduction, or a coefficient identity outside the direct product/twist/whole-duality moves analyzed here.
