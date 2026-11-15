# Canonical tetrahedron route

## Result

A finite rational integral certificate now gives

\[
I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)
\tag{1}
\]

for the canonical amplitude specified in the task. This is a new derivation in the current exploration and awaits independent review. It identifies the actual relative-cohomology framing, rather than assigning a motivic lift to the known numerical value. The complete changes of variables, rational forms and domains are in [tetrahedron-integral.md](tetrahedron-integral.md); this note explains the realization-category implication and its consequence for the target space.

Combining (1) with the [canonical marked two-sum product construction](product-route.md) gives an infinite full-coaction-stable subalgebra

\[
\mathbb Q[\zeta^{\mathfrak m}(3)]\subseteq V.
\tag{2}
\]

For every $a\geq1$, an explicit iterated two-sum graph with $2a+1$ loops has canonical amplitude $6^a(\zeta^{\mathfrak m}(3))^a$. The constant is the one-loop bubble. Neither (1) nor (2) settles stability of the entire $V$.

## Finite certificate

The derivation begins with the canonical positive projective simplex and the global form $\Omega_{K_4}/\Psi_{K_4}^2$. It ends with

\[
6\int_{0<v<r<s<1}
\frac{dv}{1-v}\frac{dr}{r}\frac{ds}{s},
\tag{3}
\]

the standard convergent iterated-integral framing for $6\zeta^{\mathfrak m}(3)$.

The following stages are all explicit in the integral note.

* A projective chart and a rational rescaling of one edge variable factor out the unit interval period. The remaining four-dimensional rational form is obtained without integration by parts.
* A rational Möbius substitution in the next edge variable creates a positive logarithm path. The notation $\log R$ always means the actual rational integral $\int_1^R d\xi/\xi$ with its specified path.
* Rational domain coordinates and reordering of the same algebraic inequalities reduce the expression to

    \[
    \int_0^\infty \frac{dt}{t^2}
    \left(\int_0^t\frac{dv}{1+v}\right)F(t),
    \]

    where

    \[
    F(t)=\int_0^1\frac{du}{u(1-u)}
    \int_1^{R_u(t)}\frac{d\xi}{\xi},
    \qquad
    R_u(t)=\frac{(1+ut)(1+(1-u)t)}{1+t}.
    \]

* Pulling that logarithm path back by the rational map $s\mapsto R_u(s)$ gives

    \[
    \frac{1}{u(1-u)}
    \frac{R_u'(s)}{R_u(s)}
    =
    \frac{s}{1+s}
    \left(\frac{1}{1+us}+
    \frac{1}{1+(1-u)s}\right).
    \]

    The map is increasing for $s>0$, so it pushes its specified positive path to the required logarithm path with multiplicity one. Symmetry under $u\mapsto1-u$, followed by $v=us$, gives

    \[
    F(t)=2\int_{0<v<s<t}
    \frac{dv\,ds}{(1+v)(1+s)}
    =
    \left(\int_0^t\frac{dv}{1+v}\right)^2.
    \]

    The last equality is subdivision of a square into two triangles, so it is a chain relation, not a conclusion from an analytically solved differential equation.
* Subdivide the resulting cube of logarithm paths into its six ordered simplices. In the ordered domain $0<s_1<s_2<s_3<t<\infty$, the rational substitution

    \[
    t=\frac{s_3}{1-w},\qquad 0<w<1,
    \qquad \frac{dt}{t^2}=\frac{dw}{s_3}
    \]

    extracts another unit interval. Substituting $z_i=s_i/(1+s_i)$ and reversing the ordered path by $v=1-z_3$, $r=1-z_2$, $s=1-z_1$ gives (3).

Thus the main proof contains no infinite series, unproved identity of numerical periods, regularized endpoint, or vanishing boundary term justified only by a numerical limit. Its integral notation can everywhere be expanded into finite-dimensional rational forms and semialgebraic relative chains.

## Canonical implication

The relevant established formal-period relation is recalled in [canonical-lift-source.md](canonical-lift-source.md), using Huber–Müller-Stach, Definition 0.1. There is a direct map from a formal relative period symbol to Brown's realization-period ring:

\[
(X,D,\omega,\gamma)
\longmapsto
[H^d(X,D),\gamma,\omega]_{\mathcal H}^{\mathfrak m}.
\]

It respects algebraic functoriality, linearity, connecting maps and products because the corresponding pullback, boundary and Künneth maps are morphisms of realizations. Applying these relations does not require an injective numerical period map.

Here the first symbol is the task's canonical graph framing. The projective chart is a coordinate description of that same framing. Subsequent rational maps are interpreted on opens where their denominators do not vanish, and then on common resolved pairs. Their positive chains and all endpoint faces are specified in the integral note. A rational map need not have a rational inverse for this purpose: the pullback relation applies whenever its pushforward takes the displayed chain to the displayed target chain. This covers $s\mapsto R_u(s)$, which is one-to-one on the positive interval even though its inverse is not rational in general.

The two extracted factors are the canonical unit interval period

\[
[H^1(\mathbb A^1,\{0,1\}),[0,1],[dw]]^{\mathfrak m}=1.
\]

Its realization is $\mathbb Q(0)$ and its de Rham class is the connecting class of an endpoint function with difference one. Consequently those extractions preserve the framed period, by Künneth, rather than merely preserving its numerical value.

For rational maps that are undefined on endpoint faces, the boundary enlargement and common-resolution argument in [product-route.md](product-route.md) applies to the rational top-form representatives. Equivalently, one can retain the expanded rational path integrals and use the formal functoriality relation on resolved graph closures. The full logarithm path is retained throughout; no divergent summand is introduced by splitting its endpoint values. Shuffle subdivision uses algebraic diagonals as additional relative boundaries. The restriction of a top form to such a lower-dimensional boundary is zero, so the associated global-form relative cocycle is unchanged under boundary enlargement.

The final symbol is precisely the standard iterated-integral symbol (3). This supplies the canonical equality (1), subject to the ordinary later review of the recorded derivation. It does not assert that the full graph-period space $\mathcal{FP}^{\mathfrak m}(K_4)$ has dimension two; arbitrary de Rham frames remain a different question.

## Cyclic representation

The full, unnormalized coaction on the single odd zeta is

\[
\Delta_L\zeta^{\mathfrak m}(3)
=(\mathbb L^{\mathrm{dR}})^3
\otimes\zeta^{\mathfrak m}(3)
+\zeta^{\mathrm{dR}}(3)\otimes1.
\]

Here $\mathbb L^{\mathrm{dR}}$ is the full Tate character; it has not been set to one. Equation (1) therefore gives

\[
\Delta_L I_{K_4}^{\mathfrak m}
=(\mathbb L^{\mathrm{dR}})^3
\otimes I_{K_4}^{\mathfrak m}
+6\zeta^{\mathrm{dR}}(3)\otimes1.
\tag{4}
\]

The cyclic representation of the canonical amplitude is consequently

\[
\mathbb Q\,1\oplus\mathbb Q\,I_{K_4}^{\mathfrak m}.
\]

The nontrivial extension is not a numerical transcendence assumption: the real, nonzero odd-zeta extension class cannot lie in the purely imaginary line $(2\pi i)^3\mathbb Q$. The independent weights also distinguish the unit and the odd-zeta class in the realization-period ring.

With the graph classification through three loops, (4) proves full-group stability of that truncated amplitude span. This statement concerns a finite span of canonical amplitudes; it does not identify all bounded-weight graph periods.

## Infinite marked family

Choose two vertex-disjoint edges of $K_4$. Their endpoints are all trivalent. The marked two-sum construction preserves primitivity, logarithmic divergence and the degree-four bound, and retains two eligible disjoint marked edges for further iteration.

Let $G_1=K_4$ and obtain $G_{a+1}$ by a marked two-sum of $G_a$ and another $K_4$. The canonical product identity and the loop formula give

\[
I_{G_a}^{\mathfrak m}
=(I_{K_4}^{\mathfrak m})^a
=6^a(\zeta^{\mathfrak m}(3))^a,
\qquad
h(G_a)=2a+1.
\]

Since rational linear combinations are allowed in the definition of $V$, every power of $\zeta^{\mathfrak m}(3)$ belongs to $V$. Multiplicativity of the coaction and (4) give

\[
\Delta_L(\zeta^{\mathfrak m}(3))^a
=\sum_{j=0}^a
\binom aj
(\mathbb L^{\mathrm{dR}})^{3j}
(\zeta^{\mathrm{dR}}(3))^{a-j}
\otimes(\zeta^{\mathfrak m}(3))^j.
\]

Every right factor belongs to the same family. This proves the full-coaction stability asserted in (2), including the Tate factor.

No canonical evaluation of $W_4$ is inferred from the tetrahedron calculation alone. The subsequent [wheel certificate](wheel-four-route.md) supplies its separate finite proof and enlarges the stable algebra to $\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]$. This still does not establish multiplicative closure of all of $V$: the product construction is restricted to graphs with appropriate marked edges.

## Evidence and remaining target

[tetrahedron-certificate.py](tetrahedron-certificate.py) checks the sixteen spanning-tree monomials and nine exact polynomial, rational and Jacobian identities. Its successful output is recorded in [tetrahedron-certificate.json](tetrahedron-certificate.json). These checks substantiate the explicit algebra; the canonical interpretation is the geometric argument above, not something tested by that script.

The tetrahedron frame is no longer merely a numerical placeholder in the low-weight route. The remaining low-weight task is to control the other small graph periods and their skeleton extension data. In particular, this calculation does not prove

\[
W_7\mathcal{FP}^{\mathfrak m}_{0,0}
=\mathbb Q\oplus\mathbb Q\zeta^{\mathfrak m}(3).
\]

That larger-space statement, if established separately, would combine with (1) and the bubble to give the target closure through Hodge weight seven. The full all-graph coaction conjecture remains unresolved.

## Source

* The task's version-locked Brown source supplies the canonical graph object and framing, as cited in [realization-route.md](realization-route.md).
* Huber–Müller-Stach, [*On the relation between Nori Motives and Kontsevich Periods*, Definition 0.1](https://arxiv.org/html/1105.0865), supplies the formal-period functoriality framework. Its use here is detailed in [canonical-lift-source.md](canonical-lift-source.md).
* The explicit evaluation is the finite derivation in [tetrahedron-integral.md](tetrahedron-integral.md), with the two endpoint integrations replaced by rational unit-factor extraction and the intermediate logarithm identity replaced by rational path pullback and shuffle.
* The graph-family consequence uses the independent canonical derivation recorded in [product-route.md](product-route.md).
