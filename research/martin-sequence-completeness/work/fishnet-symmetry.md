# Laurent mutation and an exact two-edge certificate

Research date: 2026-11-15. This route seeks a transformation of the exceptional eight-loop graphs that preserves the entire Martin sequence. The positive result is a finite polynomial certificate involving two chosen edges. A direct homogeneous Yang–Baxter move and a single-coordinate mutation are too restrictive in this setting; neither obstruction excludes a longer inhomogeneous or birational construction.

## Two-edge coefficient certificate

Let \(H\) have \(m=2h\) edges and write its complementary graph polynomial in two selected variables as

\[
\Psi_H=a\,xy+b\,x+c\,y+d,
\]

where \(a,b,c,d\) are polynomials in the remaining variables \(z\). Put

\[
A=ad,\qquad B=bc.
\]

Then for every nonnegative integer \(r\),

\[
\boxed{
[x^r y^r]\Psi_H^{2r}
=(2r)!\sum_{t=0}^r
\frac{A^tB^{r-t}}{t!^2(r-t)!^2}.
}
\tag{1}
\]

Indeed, a contribution choosing \(t\) factors \(axy\) must choose \(r-t\) factors \(bx\), \(r-t\) factors \(cy\), and \(t\) factors \(d\). The multinomial coefficient gives (1).

Consequently, suppose two decompletions have the same edge count and, after relabeling their remaining edge variables, their unordered polynomial pairs satisfy

\[
\{a_1d_1,b_1c_1\}=\{a_2d_2,b_2c_2\}.
\tag{2}
\]

Taking the remaining diagonal coefficient in (1) proves equality of every Martin term after the common Panzer–Yeats normalization. This conclusion uses only a finite polynomial identity and the binomial expansion; it does not depend on the proposed analytic recovery theorem or on checking a sequence prefix.

The criterion is weaker than matching the four individual coefficients. Their irreducible factors may be redistributed between \(a,d\), or between \(b,c\), without changing (2).

## Positive rational transformation

When all four coefficients are nonzero and the ordered products \(A,B\) agree, define

\[
\kappa=\frac{a_2}{a_1}=\frac{d_1}{d_2},
\qquad
\lambda=\frac{b_2}{b_1}=\frac{c_1}{c_2}.
\]

Then

\[
\Psi_{H_2}(x,y,z)
=\kappa^{-1}\Psi_{H_1}(\kappa\lambda x,\kappa\lambda^{-1}y,z).
\tag{3}
\]

The scale factors are positive for positive background variables. The substitution is a positive rational bijection, since it fixes \(z\) and simply rescales \(x,y\). It preserves logarithmic volume: the Jacobian in logarithmic coordinates is triangular with diagonal entries one. For

\[
F_H=\frac{\Psi_H^2}{xy\prod z_e}
\]

equation (3) gives exact equality of the Laurent functions under this substitution. Thus all positive Mellin integrals agree as well.

Interchanging \(A,B\) is obtained first by \(x\mapsto x^{-1}\), which transforms the coefficient tuple to \((c,d,a,b)\), and then by the preceding rescaling. The coefficient proof (1) also handles zero coefficients without requiring these rational formulas.

The special common rescaling \(x,y\mapsto h(z)x,h(z)y\) sends

\[
(a,b,c,d)\longmapsto(ah,b,c,d/h).
\]

This is the simplest way a nonmonomial factor can move between two graph minors. The broader certificate (2), rather than this special form, is the actual target of the exceptional-pair search.

## Monomial obstruction

For a connected matroid \(M\) on \(m\) elements, the edge directions of its basis polytope are exactly the root lines

\[
\mathbb R(e_i-e_j)\qquad(i\ne j).
\tag{4}
\]

Every basis-polytope edge is a single basis exchange. If two bases differed in at least two exchanges, symmetric basis exchange would supply two other basis vertices with the same midpoint, excluding an edge. Conversely, any two elements of a connected matroid lie in a common circuit. Extend that circuit minus one element to a basis and exchange the other element; the resulting two bases form an edge in direction \(e_i-e_j\).

An invertible linear map preserving the set (4) induces an automorphism of the graphic matroid of \(K_m\). The dependent triples identify its triangles and hence incidence of its edges. For \(m\geq5\), the maximal stars are the cliques of size \(m-1>3\), so the automorphism is induced by a permutation of the \(m\) elements. After composing with that permutation, every root line is fixed. If \(e_i-e_m\) has multiplier \(c_i\), preservation of \(e_i-e_j\) forces \(c_i=c_j\). Thus the linear map is a common scalar times a coordinate permutation. An integral unimodular map has scalar \(+1\) or \(-1\).

For the graph Laurent polynomial, take \(M\) to be the dual of the cycle matroid, whose bases are the tree complements appearing in \(\Psi\). Its Newton polytope is the projected centered polytope

\[
2B(M)-\mathbf1.
\]

The projection from the sum-zero lattice to any \(m-1\) edge coordinates is a lattice isomorphism. Connectedness means every coordinate takes both values \(-1\) and \(1\), so an affine translation between such centered polytopes must vanish after the possible signed permutation. Therefore a unimodular monomial equivalence between two such graph Laurent polynomials forces their matroids to be isomorphic or dual.

The exceptional graphs have no three-vertex product cut, so every decompletion is three-vertex-connected. Whitney's reconstruction then makes a matroid isomorphism of decompletions a graph isomorphism, which would also identify the completions. The target graphs \(P_{8,35}\) and \(P_{8,36}\) have no planar decompletion, excluding a graphic dual identification. Thus a pure monomial transformation cannot explain either exceptional pair. The facts about these graphs are already recorded in the supplied source and [the geometry note](exceptional-geometry.md).

## Single-coordinate obstruction

Consider one coordinate \(x\) in a fixed projective edge chart and write

\[
\Psi=xA(z)+B(z),\qquad
F=\frac{(xA+B)^2}{x\prod z_e}.
\]

For a three-connected matroid, deleting or contracting one element gives a connected matroid. Their basis polynomials \(A,B\), after dehomogenizing a different edge, are irreducible nonunits in the Laurent polynomial ring \(R=\mathbb Q[z_e^{\pm1}]\). They are coprime: a common nonunit factor would factor \(\Psi\), contradicting connectedness.

Suppose a triangular positive rational substitution \(x\mapsto x f(z)\), fixing the other coordinates, takes \(F\) to another graph Laurent function with linear polynomial \(xA'(z)+B'(z)\). Comparing the squared \(x\)-coefficients shows \(f=C^2\) for a rational function \(C\), and then

\[
A'=CA,\qquad B'=C^{-1}B.
\tag{5}
\]

Factor valuations in the unique-factorization ring \(R\) imply

\[
C=u,\quad uB,\quad u/A,\quad\text{or}\quad uB/A,
\tag{6}
\]

where \(u\) is a Laurent monomial times a nonzero rational constant. Every other irreducible factor would have to divide both \(A'\) and \(B'\) with opposite exponents, which is impossible.

If the target matroid is also three-connected, \(A',B'\) are irreducible nonunits. The middle two cases in (6) give one unit coefficient and one reducible product \(AB\), so they are excluded. The remaining cases give

\[
\Psi'=uxA+u^{-1}B
\quad\text{or}\quad
\Psi'=uxB+u^{-1}A.
\]

The resulting Laurent functions are respectively obtained by the monomial substitutions \(x\mapsto u^2x\) and \(x\mapsto u^{-2}x^{-1}\). Hence a single-coordinate rational mutation between these three-connected graph forms is already a monomial equivalence and cannot connect either exceptional pair.

The irreducibility used here is elementary for a connected matroid. A factorization of a multiaffine basis polynomial partitions its variables between the factors, because a variable cannot occur in both factors. Its basis support would then be a Cartesian product, giving a matroid direct sum. Dehomogenization and passage to the Laurent ring do not create a nonunit factor when the original homogeneous polynomial is irreducible and has no monomial factor.

This obstruction concerns one coordinate in a graph edge chart. It does not rule out a sequence passing through nongraph Laurent polynomials, mutations in a more general lattice direction, or the two-edge factor redistribution in (2).

## Integrable patch boundary

The [integrable-patch exploration](integrable-patch.md) derives a separate obstruction from the scalar conformal \(R\)-kernel. In dimension \(D=4s\), making all four propagator exponents of a single box equal \(s\) fixes its spectral parameter to \(-s\). Three boxes in a Yang–Baxter relation carry parameters \(u-v,u,v\), which cannot all equal \(-s\). A direct homogeneous three-box move is therefore unavailable.

That note also examines the actual triangle-and-spoke patches of the four exceptional graphs and distinguishes the trivial homogeneous star–star specialization from a nontrivial inhomogeneous train argument. These are direct-patch exclusions only; no claim is made that integrability cannot relate the periods through a longer weighted construction.

## Scope of the remaining search

The [two-edge mutation search](two-edge-mutation.md) treats every decompletion and every unordered marked edge pair of each exceptional graph. There are 1,200 marked states per graph; automorphism reduction leaves 600, 417, 86, and 128 representatives for labels 30, 31, 35, and 36. The product pairs \(\{ad,bc\}\) are encoded by their irreducible matroid-factor structures under a common permutation of the remaining fourteen edge variables.

For both exceptional pairs, even the coarse factor invariants have disjoint sets of values. Thus no certificate of the form (2), using a single remaining-edge relabeling, exists. The exact calculation and its coverage are recorded in that note and its linked artifact. This does not test another finite prefix of the Martin sequence.

A more general birational change of the background variables, a multi-step mutation through nongraph Laurent functions, or a higher-edge partial-diagonal identity remains possible. The root exploration is pursuing the three-edge analogue separately. Neither the local integrable exclusions nor the two-edge calculation decide the full conjecture.
