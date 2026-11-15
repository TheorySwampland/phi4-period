# Compressed weighted planar duality

Research date: 2026-11-15. This is a proposed weighted-period identity with a direct projective-integral proof and a direct Martin coefficient corollary when both completions are nonnegative integer multigraphs. It differs from ordinary duality of an expanded regular multigraph, which was excluded in [the core cut note](weighted-core-cut.md). Parallel dual edges may be combined as position-space propagators, and the completed dual may have signed edges. The earlier [3,114-anchor eligibility scan](compressed-weighted-duality.md) found no applicable decompletion in its particular source set. The later [two-transition scan](double-transition-duality.md) did construct valid duals: 29 distinct outputs, including a new nonnegative ten-vertex state and a new signed eight-vertex state with total gamma counter zero. No direct exceptional \(31/35\) target was found.

## Hypothesis

Let \(G\) be a loopless weighted completed graph with incident exponent sum \(D=2h\) at every vertex and every nontrivial completed cut strictly greater than \(D\). Remove a vertex \(\infty\), leaving a connected planar graph \(H\). Treat each supported edge of \(H\) as one propagator with its total exponent \(\alpha_e\). Suppose

\[
0<\alpha_e<h.
\tag{1}
\]

For the core application, \(D=4r\), \(h=2r\), and these inequalities hold on a nonempty parameter chamber. They are inequalities of exponents; edge multiplicities are not expanded into separate unit edges.

Choose a planar embedding and its edge-labelled dual \(H^*\). Give the dual edge corresponding to \(e\) exponent

\[
\beta_e=h-\alpha_e.
\tag{2}
\]

Keep parallel dual edges distinct initially. Complete \(H^*\) by a fresh vertex, joining it to each dual vertex \(v\) with exponent

\[
\eta_v=2h-\sum_{e\ni v}\beta_e.
\tag{3}
\]

An identically zero completion edge is omitted. Negative \(\eta_v\) are allowed.

## Degree and size

If \(H\) has \(V\) vertices and \(E\) supported edges, then

\[
\sum_e\alpha_e=h(V-1),\qquad
V^*=E-V+2,\qquad
\sum_e\beta_e=h(V^*-1).
\]

The first identity follows from regularity of the original completion. Hence \(\sum_v\eta_v=2h\), and the new completion \(G^*\) is also \(2h\)-regular.

Its vertex count is

\[
n^*=E-V+3,
\]

which need not equal the old count \(n=V+1\). This is why an obstruction derived from counting *expanded unit edges* does not apply to this compressed weighted move.

## Convergence through the base polytope

The normalized vector \(\alpha/h\) lies in the relative interior of the graphic base polytope of \(H\). Here is a direct verification. For a nonempty proper edge subset \(A\), decompose its nontrivial components into vertex sets \(S_j\). If a component is not spanning, the completed-cut inequality gives

\[
\alpha(E_H(S_j))<h(|S_j|-1).
\]

Positivity of all \(\alpha_e\) bounds the weight of the edges of \(A\) in that component by the induced-edge weight. Summing gives \(\alpha(A)<h\,r_H(A)\). If \(A\) is spanning and connected, its being proper and all edge weights being positive instead give \(\alpha(A)<\alpha(E)=h(V-1)\). The total weight is exactly the matroid rank times \(h\).

Matroid duality sends a base vector \(x\) to \(\mathbf1-x\), so (2) gives a relative-interior base vector for the dual graphic matroid. In particular, for every proper nontrivial vertex subset \(S\) of \(H^*\),

\[
\beta(E_{H^*}(S))<h(|S|-1).
\tag{4}
\]

The completed cut of \(S\) in (3) has weight \(2h|S|-2\beta(E_{H^*}(S))\), hence exceeds \(2h\). Cuts containing the new completion vertex are handled by taking complements. Thus \(G^*\) satisfies the strict completed-cut criterion, including when some completion edges are negative.

Parallel dual edges can subsequently be aggregated: their position-space factors multiply to the single factor with summed exponent, and their contributions to cuts and degrees are unchanged. The gamma factor below is still computed from the original edge-labelled dual data.

## Exact period factor

Use the spanning-tree polynomial \(T_H\), rather than its complement convention. The position-space projective representation is

\[
P_\alpha(H)=
\frac{\Gamma(h)}{\prod_e\Gamma(\alpha_e)}
\int\Omega_{\log}\,
\frac{\prod_e x_e^{\alpha_e}}{T_H(x)^h},
\]

where \(\Omega_{\log}\) is the projective logarithmic measure. The exponent total makes the integrand projectively homogeneous.

Under the planar edge correspondence,

\[
T_{H^*}(x)=\left(\prod_e x_e\right)T_H(x^{-1}).
\]

Projective inversion preserves the positive logarithmic measure in absolute value. Substituting (2) therefore identifies the two projective integrals and proves

\[
\boxed{
P(G^*)=
\frac{\prod_e\Gamma(\alpha_e)}
{\prod_e\Gamma(h-\alpha_e)}\,P(G).
}
\tag{5}
\]

The completion edges do not enter this factor because the corresponding completion vertex is placed at infinity in each representation. Strict convergence justifies the ordinary integrals; no regularization is invoked.

For homogeneous core forms, the same proof works in each integer dimension \(4k\). Complex parameter identities follow on the ordinary holomorphic convergence tube after the real identity is established.

## Integer Martin corollary

Assume now that \(h\) is a positive integer and every edge weight in **both** completed graphs \(G,G^*\) is a nonnegative integer. Expand each weight into that many distinct parallel edges, obtaining ordinary loopless \(2h\)-regular multigraphs. The positive decompletion weights \(\alpha_e\) and raw dual weights \(\beta_e=h-\alpha_e\) are integers; zero completion weights are omitted. Keep the edge-labelled primal and dual propagators used in (2), even when several dual edges have the same endpoints.

The supplied spanning-tree coefficient theorem, label `thm martin as coeff` in [Panzer–Yeats](../input/arxiv-2304.05299v2/source/main.tex), gives the compressed form

\[
M(G)=\frac{\prod_e\alpha_e!}{h!}
[x^{\alpha}]T_H(x)^h.
\tag{6}
\]

Indeed, replace each compressed variable \(x_e\) by the sum of its \(\alpha_e\) distinct edge variables. Extracting every expanded variable once contributes \(\alpha_e!\). The same formula applies to \(G^*\) with \(\beta\).

Tree duality gives

\[
T_{H^*}(x)^h=\left(\prod_e x_e^h\right)T_H(x^{-1})^h,
\]

so \(\beta=h\mathbf1-\alpha\) implies

\[
[x^{\beta}]T_{H^*}(x)^h=[x^{\alpha}]T_H(x)^h.
\]

Consequently

\[
\boxed{
M(G^*)=\frac{\prod_e\beta_e!}{\prod_e\alpha_e!}\,M(G).
}
\tag{7}
\]

Under the strict cut hypotheses these Martin values are nonzero, so the same equation is a ratio identity. Applying it after \(r\)-fold replication gives

\[
\frac{M((G^*)^{[r]})}{M(G^{[r]})}
=\frac{\prod_e(r\beta_e)!}{\prod_e(r\alpha_e)!}
\qquad(r\geq1).
\tag{8}
\]

This is a direct combinatorial consequence, with no Mellin-pole interpolation or finite-prefix inference. Parallel aggregation leaves the expanded multigraph unchanged, but the displayed factorial products must retain the raw dual labels unless the coefficient expression is regrouped at the same time. The factorial counter has the opposite signs from the period-Gamma counter; the two evaluated factors are not generally numerical reciprocals because \(a!=a\Gamma(a)\).

If either completion has a negative weight, it is not an ordinary multigraph and (6)–(8) do not assign it a Martin invariant. The same stored counter then remains **period bookkeeping only**, even if its formal factorial notation is retained in a search. The [degree-six control](degree-six-duality-control.md) illustrates both factors exactly in a nonnegative integer example outside the four-regular problem.

## Uniform endpoint consequence

The proposed [scalar gamma rigidity theorem](scalar-gamma-rigidity.md) also covers finite strictly convergent chains that add this duality move to the existing star, twist, and reflection moves, when both endpoints are primitive uniform four-regular graphs. This is a consequence within that theorem's stated analytic framework, not a new independent proof of its premises.

At the physical normalization (D=4), every duality argument satisfies (0<\alpha_e<2), and its complementary argument is (2-\alpha_e). Scaling all exponents by (s) gives a complementary scalar gamma counter with the same vertex-count charge as the earlier moves. Thus a rational-weight chain meets the scalar theorem's hypotheses: its total counter is empty, its endpoint sizes agree, and its full Martin sequences agree. No separate assumption that the physical multiplier equals one is needed.

For real internal weights, fix the finite support and planar embedding at each step. The duality edge update and completion equations are rational linear constraints. Local positivity and the strict completed-cut inequalities are open rational linear constraints. The [finite-certificate rationalization argument](finite-certificate-rationalization.md) therefore applies without change; its real-slope transfer also makes the original real gamma counter empty. Allowing compressed duality consequently does not reopen the strictly convergent scalar-certificate counterexample mechanism.

This conclusion concerns uniform endpoints connected before any subsequent Barnes integration. Parameter-dependent core identities, additive relations, and regularized steps retain their separate scopes. The [degree-six control](degree-six-duality-control.md) shows why the four-regular endpoint condition cannot be omitted.

## Counter and scope

The factor in (5) is complementary under \(L\mapsto h-L\). Its argument-sum charge is

\[
\sum_e\alpha_e-\sum_e(h-\alpha_e)
=h(n-n^*),
\]

matching the existing vertex-count diagnostic. Thus it is compatible with the gamma bookkeeping used by the star and twist searches.

The proof assumes a positive decompletion, not just convergence of the signed completed source. Negative surviving edge exponents do not have the positive Schwinger representation used here. Also, distinct planar embeddings can give different dual supports. A scan using one embedding is exploratory unless an embedding-independence argument is supplied.

The earlier 3,114-anchor scan establishes only its stated eligibility exclusion. In contrast, the [successful two-transition scan](double-transition-duality.md) inspected 3,593 states, found 977 positive planar decompletions, and constructed the 58 whose duals had at most ten vertices. These produced 29 distinct graph/potential outputs, all with exact degree and cut checks; three outputs were globally nonnegative on the parameter cone. The signed outputs use (5), while their factorial counters have no direct combinatorial interpretation. The scan used one planar embedding per decompletion and did not construct the 919 larger eligible duals. No direct exceptional identity follows from it, but the move has now been exercised on actual eligible states rather than remaining only a formal generator.
