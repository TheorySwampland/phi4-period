# Pointwise independence of unit propagator patches

Research date: 2026-11-15. This is a proposed all-size obstruction to obtaining an admissible period pair from Gram relations and graph relabelings alone. Unlike the earlier seven- and eight-point exclusions, it has no vertex-count bound. It does not exclude integration by parts, nontrivial integrated identities of weighted graphs, or changes of integration variables. The proof is original to this exploration and remains subject to independent review.

## Statement with external coefficients

Let \(B\) be a set of external vertices and \(U\) a set of internal vertices. Give their coordinates independent variables in \(\mathbb C^D\), with \(D\geq2\), and write

\[
q_{ij}=(x_i-x_j)\cdot(x_i-x_j).
\]

The bilinear form is the complexification of the Euclidean metric. Let \(K_B\) be the field of rational functions in the external coordinate components. Consider distinct simple graphs \(G\) on \(B\sqcup U\), retaining only edges with at least one endpoint in \(U\). Assume that every graph has the same internal degree vector

\[
\deg_G(v)=k_v\leq D\qquad(v\in U).
\]

There is no condition on external degrees. Define

\[
R_G(x)=\prod_{e\in E(G)}q_e^{-1}.
\]

**Proposition.** The rational functions \(R_G\) are linearly independent over \(K_B\).

Edges entirely inside \(B\) must be omitted in this formulation: their monomials lie in the coefficient field and do not distinguish patch topology. A real-coordinate identity on a nonempty open domain also satisfies the proposition, since clearing denominators extends it to a polynomial identity over \(\mathbb C\).

## The local common-zero lemma

Fix \(1\leq k\leq D\) and \(k\) generic centers \(a_1,\ldots,a_k\in\mathbb C^D\). There is a point \(x\) such that

\[
(x-a_i)^2=0\quad(i=1,\ldots,k),
\]

the \(k\) gradients \(2(x-a_i)\) are linearly independent, and finitely many other generic center quadrics \((x-b_j)^2\) are all nonzero.

Here is an explicit nondegenerate configuration. For \(k\geq2\), choose

\[
a_1=0,\qquad a_i=e_{i-1}\ (2\leq i\leq k),
\qquad
x=\frac12\sum_{j=1}^{k-1}e_j+
\frac{i\sqrt{k-1}}2e_k.
\]

All \(k\) quadrics vanish. Their gradient differences span \(e_1,\ldots,e_{k-1}\), while the \(e_k\) component of \(x-a_1\) is nonzero, proving rank \(k\). For \(k=1\), take \(a_1=0\) and \(x=e_1+ie_2\). Choose the additional centers away from the finitely many null quadrics based at \(x\).

The implicit-function theorem preserves such a common zero and the nonvanishing additional denominators in a nonempty complex-open neighborhood of the center configuration: fix \(D-k\) local coordinates of \(x\) and solve for the other \(k\). This local open set suffices for the rational-identity argument below. Equivalently, subtracting the \(k\) equations leaves \(k-1\) affine linear constraints, followed by one quadratic equation in an affine space of dimension \(D-k+1\geq1\).

## Proof by deleting internal vertices

Suppose

\[
\sum_G c_G(x_B)R_G(x)=0,\qquad c_G\in K_B.
\tag{1}
\]

Induct on \(|U|\). If \(U\) is empty, there is at most one distinct retained graph, the empty graph, so the assertion is immediate.

Choose \(v\in U\). Every graph in (1) has exactly \(k_v\) neighbors at \(v\). The case \(k_v=0\) simply deletes an isolated vertex. Otherwise fix any neighbor set \(S\) of size \(k_v\) that occurs among the graphs. Factor each summand as

\[
R_G=
\left(\prod_{w\in N_G(v)}q_{vw}^{-1}\right)R_{G-v}.
\]

Multiply (1) by \(\prod_{w\in S}q_{vw}\). Regard all coordinates other than \(x_v\) as generic centers, and choose \(x_v\) using the common-zero lemma, with zero denominators precisely at \(S\) among the possible neighbors.

For a term with neighbor set \(T\ne S\), the resulting local factor is

\[
\frac{\prod_{w\in S\setminus T}q_{vw}}
{\prod_{w\in T\setminus S}q_{vw}}.
\]

Because \(|T|=|S|\), the numerator has at least one vanishing factor, while every denominator is nonzero. This term vanishes. The terms with \(T=S\) give

\[
\sum_{G:N_G(v)=S}c_G(x_B)R_{G-v}=0.
\tag{2}
\]

Equation (2) holds on a nonempty complex-open set of the remaining coordinates, and hence is an identity of rational functions. All denominators not incident to \(v\), including any denominators in \(c_G\), may be kept nonzero by shrinking the open set.

The graphs \(G-v\) in this group remain distinct: the deleted incident edges are already specified by \(S\). Their internal degree vector on \(U\setminus\{v\}\) is fixed and equals

\[
k'_w=k_w-\mathbf1_{w\in S},
\qquad 0\leq k'_w\leq D.
\]

Thus the induction hypothesis applies to (2), with the same coefficient field \(K_B\), and forces every coefficient in this group to vanish. Repeating for every occurring \(S\) proves the proposition. ∎

## Consequence for four dimensional Gram relations

Take \(D=4\), \(B=\varnothing\), and let \(U\) be the entire vertex set. Distinct labelled simple four-regular graph integrands are linearly independent over constants. Hence **no nonzero pointwise Gram relation, at any vertex count, can be supported entirely on positive unit-propagator four-regular graphs**.

The proof also applies to four-dimensional patches with fixed internal degrees at most four and arbitrary rational coefficients in external coordinates. External prefactors therefore do not create a pointwise Gram replacement between different such internal edge patterns.

This statement concerns the scalar rational integrands, before integration. It does not assert linear independence of their periods. Ordinary twists and other known period identities are fully compatible with it.

## Elimination by graph relabeling does not evade the obstruction

Suppose a pointwise Gram identity contains both unit patches and auxiliary weighted patches. Let a finite permutation group \(\Gamma\) relabel internal vertices, fix the external labels, and preserve the prescribed internal degree vector. Average the identity over \(\Gamma\).

If the weighted terms cancel solely because their coefficients sum to zero in each \(\Gamma\)-orbit, their average vanishes identically. The remaining unit terms would then form a pointwise identity between unit orbit sums. The proposition makes distinct unit orbit sums linearly independent, because different orbits have disjoint sets of labelled graphs. Their coefficients therefore vanish as well.

For completed four-regular graphs, the same argument uses the full permutation group of the vertices and constant coefficients. Thus a collection of Gram relations combined only with graph-isomorphism identifications cannot leave a nonzero relation among admissible unit graph periods.

This closes one possible algebraic strategy without requiring a rank computation for each higher-point Gram catalogue. It leaves open elimination using genuine integrated weighted identities, regularized integration by parts, contractions with contact terms, or nontrivial substitutions. Those operations are not permutation averaging and are not covered by the proposition.

## Relation to the existing exploration

The [earlier Gram note](gram-identity.md) excluded pointwise binomials, and showed explicitly that the first seven-point relation and the published eight-point span retain numerator graphs. The present proposition extends the pointwise exclusion to arbitrary linear combinations and all vertex counts within the unit, simple, fixed-internal-degree class. It also identifies the precise additional operation that a successful Gram-assisted construction would need: more than graph relabeling is required to remove the weighted sector after integration.

The use of complex common zeros is an algebraic separation argument. It makes no claim that a Euclidean integration contour passes through those zeros, and supplies no contour deformation or integration-by-parts identity.
