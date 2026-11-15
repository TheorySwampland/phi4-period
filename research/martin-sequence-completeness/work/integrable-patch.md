# Homogeneous scalar Yang Baxter patch

Research date: 2026-11-15. This note gives an explicit spectral obstruction and an exact topology census for a direct three-box scalar Yang–Baxter move on the exceptional eight-loop graphs. It does not exclude a train argument with an auxiliary spectral line, fusion, residues, or weighted intermediate graphs.

## Scalar kernel and exponent condition

Use the scalar conformal \(R\)-operator of Chicherin–Derkachov–Isaev, [arXiv:1206.4150v2, Section 5.1](https://arxiv.org/html/1206.4150v2#S5.SS1), equations (5.1), (5.32) and the integral kernel immediately following (5.32). Its four edges form a square: output edge \(x_1x_2\), vertical edges \(x_1y_1,x_2y_2\), and input edge \(y_1y_2\). Write \(w=u-v\). In the convention where a propagator of exponent \(\alpha\) is \((x_{ij}^2)^{-\alpha}\), its exponents are

\[
\begin{array}{c|c}
\text{edge}&\text{exponent}\\
\hline
x_1x_2&-w+(\Delta_1+\Delta_2-D)/2\\
x_2y_2&w+(\Delta_1-\Delta_2+D)/2\\
x_1y_1&w+(-\Delta_1+\Delta_2+D)/2\\
y_1y_2&-w+(D-\Delta_1-\Delta_2)/2
\end{array}
\tag{1}
\]

Their sum is \(D\). These formulas follow by substituting the source definitions \(u_+=u+(\Delta_1-D)/2\), \(u_-=u-\Delta_1/2\), and the analogous \(v_\pm\).

**Proposition.** In \(D=4s\), with \(s>0\), all four edges of this kernel have exponent \(s\) if and only if

\[
w=-s,\qquad \Delta_1=\Delta_2=D/2.
\tag{2}
\]

**Proof.** The sum of the input and output exponents is \(-2w\), so their common value \(s\) forces \(w=-s\). Equality of the two vertical exponents gives \(\Delta_1=\Delta_2\); equality of the input and output exponents gives \(\Delta_1+\Delta_2=D\). Substitution proves the converse. ∎

The scalar Yang–Baxter equation in the source is

\[
R_{12}(u-v)R_{23}(u)R_{12}(v)
=R_{23}(v)R_{12}(u)R_{23}(u-v).
\tag{3}
\]

Three nondegenerate homogeneous boxes on its left would require

\[
u-v=u=v=-s,
\]

which is impossible for \(s>0\). Thus a direct replacement of three unit-exponent boxes by the opposite Yang–Baxter topology is not an allowed scalar identity.

Allowing external edge factors does not repair this particular obstruction. In the nondegenerate three-box composition, each box has three edges incident to at least one integrated vertex and only one edge wholly on the six-point boundary. The three internal exponents are fixed to \(s\) by the unweighted graph. Since the four exponents in (1) sum to \(4s\), the boundary exponent must also be \(s\).

## The actual three-box topology

Writing out the left side of (3) gives three internal vertices \(a,b,c\), joined as a triangle, with two distinct boundary spokes at each:

\[
a:\{x_1,y_1\},\qquad
b:\{y_2,y_3\},\qquad
c:\{x_2,x_3\}.
\]

There are also the boundary edges

\[
x_1x_2,\qquad y_1y_2,\qquad x_3y_3.
\tag{4}
\]

Consequently, a nondegenerate patch is an internal triangle with six distinct boundary neighbors and a perfect matching joining each pair of spoke groups once. There are nine distinct vertices and twelve patch edges. The right side retains a triangle and redistributes the spokes to

\[
a:\{y_1,y_2\},\qquad
b:\{x_3,y_3\},\qquad
c:\{x_1,x_2\},
\]

with boundary edges \(x_1y_1,x_2x_3,y_2y_3\). Internal vertices are integration variables and can be relabeled freely.

## Exceptional graph census

The [script](integrable_patch.py) enumerates every triangle in each version-locked completed graph, checks the six distinct-spoke condition, and enumerates all matchings of the form (4). Because these graphs have ten vertices, the unique vertex outside such a nine-vertex patch can be used as the decompletion vertex. The count therefore covers every nondegenerate direct three-box patch in every decompletion of the four graphs.

It then applies the bare left/right topology substitution in all six strand labelings, deliberately ignoring the spectral obstruction, and checks exact graph isomorphism to the exceptional partner.

| Graph | Triangles | Triangles with six distinct spokes | Three-box patches | Formal labeled rewrites | Simple outputs | Partner hit |
| --- | --- | --- | --- | --- | --- | --- |
| \(P_{8,30}\) | 4 | 2 | 4 | 24 | 24 | 0 |
| \(P_{8,31}\) | 3 | 1 | 0 | 0 | 0 | 0 |
| \(P_{8,35}\) | 4 | 4 | 8 | 48 | 0 | 0 |
| \(P_{8,36}\) | 5 | 5 | 5 | 30 | 0 | 0 |

All formal outputs on the two target graphs have parallel edges; such completed graphs are outside the admissible domain at this vertex count. Twelve of the twenty-four simple outputs from \(P_{8,30}\) are isomorphic to their source. None is its exceptional partner.

For a concrete source witness, \(P_{8,30}\) has internal triangle \(\{5,6,7\}\), spoke groups

\[
\{1,8\},\quad\{3,9\},\quad\{4,10\},
\]

boundary matching \(\{13,49,8\,10\}\), and deletion vertex \(2\). It has the required topology but fails the exponent condition above.

The tempting triangle \(\{4,8,10\}\) in the common-core description of \(P_{8,31}\) has spoke groups \(\{1,2\},\{5,9\},\{6,7\}\). There is no boundary edge between the first and third groups, so it cannot be completed to the matching (4).

The [exact result](integrable-patch.json) retains all witnesses, rewrite counts, and the source hash. The calculation is a structural test, not an additional finite Martin prefix.

## Star star specialization

The continuum scalar star-star diagram is obtained by setting all spins to zero in [Olivucci, arXiv:2306.04503v3, Section 2](https://arxiv.org/html/2306.04503v3#S2). The diagram on PDF page 7 was inspected directly. In dimension \(D=4s\), one form has four star exponents

\[
(2s-v,\ u',\ v',\ 2s-u)
\]

at the ordered boundary vertices \(1,2,3,4\), and an external edge \(14\) with exponent \(u+v-2s\). The other side has star exponents

\[
(u,\ 2s-v',\ 2s-u',\ v)
\]

and the same extra exponent on external edge \(23\). The balance condition is \(u+v=u'+v'\).

The dimension-general scalar formula follows directly from the star-triangle relation, rather than an assumption about a noninteger-dimensional spinning model. Start with two internal vertices \(z,w\), edges \(z1,z4,zw,w2,w3\) of respective exponents \(u,v,c,u',v'\), and \(c=D-u-v\). Both internal vertices are unique because \(u+v=u'+v'\). Integrating \(z\) first gives the first four-star and an external \(14\) factor; integrating \(w\) first gives the second star and an external \(23\) factor. Their prefactor ratio is \(V(u',v',c)/V(u,v,c)\), where \(V\) is the scalar gamma quotient in the source star-triangle formula (5.31). There is an open convergent parameter region, and the final relation extends by analytic continuation wherever its four-star integrals exist.

Demanding that the four internal spokes on the first side all equal \(s\) forces \(u=u'=v=v'=s\). The external exponent vanishes, the second star is identical, and the scalar prefactor ratio is one. Thus this direct homogeneous star-star specialization is the identity of a star with itself.

Its star-triangle derivation passes through the index \(D-u-v=2s=D/2\), a singular uniqueness channel. The common singular gamma factor cancels in the final star-star ratio; discarding it on only one side would be invalid. The resulting four-star integrals themselves are convergent at separated external points, but their homogeneous equality supplies no nontrivial graph move.

## Boundary of the result

The ordinary fishnet graph-builder is obtained from a special spectral residue, not by replacing every constituent \(R\)-box with a regular unit box. Olivucci's equation (2.8) makes that distinction explicit in \(D=4\). The obstruction here therefore does not contradict fishnet integrability.

A remaining integrable route would have to specify an auxiliary line or weighted intermediate kernel, move it through the actual graph using a valid spectral relation, and remove it with its normalization and any distributional limit controlled. Fused boundary vertices or cancellations of coincident propagators also fall outside the nine-distinct-vertex census. No such construction connecting either exceptional pair has been obtained in this calculation.

Reproduce the census with:

    uv run --with networkx research/martin-sequence-completeness/work/integrable_patch.py
