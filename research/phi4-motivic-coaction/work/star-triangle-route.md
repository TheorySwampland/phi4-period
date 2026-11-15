# Star-triangle transformation

Date: 2026-11-15. Status: exact rational identity for the integrand and positive integration domain. It identifies the additional divisor introduced by a familiar graph operation in four dimensions; it does not establish closure of the physical amplitude span.

## Setup

Let $G$ have a trivalent vertex with distinct neighbors $a,b,c$, and let $x_1,x_2,x_3$ be its incident Schwinger parameters. Delete the vertex and these edges to obtain a three-terminal core $K$. Use the forest-polynomial notation of the [Henneberg route](henneberg-route.md): $A=\Psi_K$, and $p,q,r,C$ are the two- and three-forest polynomials associated with the three terminals. Classifying spanning trees by the spokes they contain gives

\[
\Psi_G=A(x_1x_2+x_1x_3+x_2x_3)
+(q+r)x_1+(p+r)x_2+(p+q)x_3+C.
\]

Replace the star by a triangle, allowing parallel edges if a pair of terminals was already adjacent. Label the new edge opposite $a,b,c$ by $b_1,b_2,b_3$, respectively, and call the resulting graph $G_\triangle$. A spanning-tree classification gives

\[
\begin{aligned}
\Psi_{G_\triangle}={}&A b_1b_2b_3
+(q+r)b_2b_3+(p+r)b_1b_3\\
&+(p+q)b_1b_2+C(b_1+b_2+b_3).
\end{aligned}
\]

These are the standard parametric star-triangle polynomial identities; see Panzer, [*Feynman integrals and hyperlogarithms*](https://people.maths.ox.ac.uk/panzer/paper/phd.pdf), Lemma 2.4.23. The calculation below keeps the integration measure, which is essential for the present amplitude question.

## Positive rational map

Write $T=b_1+b_2+b_3$ and set

\[
x_1=\frac{b_2b_3}{T},\qquad
x_2=\frac{b_1b_3}{T},\qquad
x_3=\frac{b_1b_2}{T}.
\]

This is a rational isomorphism between suitable Zariski opens and a bijection of the positive octants. Its inverse is

\[
b_i=\frac{x_1x_2+x_1x_3+x_2x_3}{x_i}.
\]

Direct substitution and differentiation yield

\[
\Psi_G(x(b))=\frac{\Psi_{G_\triangle}(b)}{T},
\qquad
\det\frac{\partial(x_1,x_2,x_3)}{\partial(b_1,b_2,b_3)}
=\frac{b_1b_2b_3}{T^3}.
\]

Fix the projective gauge using an unchanged core edge, so all three spoke parameters remain free. The four-dimensional physical form consequently becomes

\[
\boxed{\quad
\frac{\Omega_G}{\Psi_G^2}
\longmapsto
\frac{b_1b_2b_3}{T}\,
\frac{\Omega_{G_\triangle}}{\Psi_{G_\triangle}^2}.
\quad}
\]

The same formula holds projectively because the map is homogeneous of degree one. Orientations can be chosen consistently with the positive Jacobian.

The executable [symbolic calculation](star_triangle.py) checks the inverse map, Jacobian, polynomial identity and measure factor exactly. Run it with

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/star_triangle.py
```

The [retained output](star-triangle.json) has zero residual in each identity. This verifies rational algebra, without making a claim about coaction coefficients.

## The extra divisor

The factor $b_1b_2b_3/T$ is forced by the four-dimensional measure. In particular, the transformed rational form has a possible pole on the additional hyperplane $T=0$, outside the graph hypersurface. The graph-polynomial identity does not remove this divisor: the recorded specialization of $\Psi_{G_\triangle}$ to $b_3=-b_1-b_2$ is generically nonzero. At a generic point of $T=0$, the numerator is also nonzero.

This gives a precise geometric explanation for the failure of a naive star-triangle move to preserve the physical integrand. A realization of the transformed period can be constructed by resolving the rational map and retaining the transformed polar and relative boundaries. The rational comparison mechanism in the [product route](product-route.md) controls the framing on that common model. It does not eliminate the additional polar divisor or identify the resulting class with the standard class of $G_\triangle$.

The edge and loop counts make the distinction visible independently. If $G$ is a primitive logarithmic target graph with $N_G=2h_G$, then

\[
N_{G_\triangle}=N_G,\qquad
h_{G_\triangle}=h_G+1.
\]

Thus $N_{G_\triangle}=2h_{G_\triangle}-2$. The triangle graph is superficially divergent with the standard four-dimensional integrand; the rational prefactor supplies the two missing degrees of homogeneity. Its terminal degrees are one higher than before, and can also exceed four.

For the tetrahedron, the triangle graph is the three-vertex graph with two edges between each pair. It has six edges and four loops. Even in this smallest example, the transformed expression is a convergent decorated integral, not the standard amplitude of another admissible graph.

## Relation to the Henneberg route

The [Henneberg pushforward](henneberg-route.md) integrates the three spoke variables and exposes logarithms of forest-polynomial ratios on the core. The star-triangle transformation retains those variables and exhibits an extra linear divisor instead. These are two descriptions of the same obstacle: an operation that is simple for the graph polynomial introduces additional relative or logarithmic data for the physical period.

Both descriptions suggest a concrete next task. One must represent the required classes associated with these extra divisors as finite rational combinations of canonical primitive amplitudes, or construct a coaction argument in which they cancel. The present identity specifies the data that such a construction must handle. It does not make that reconstruction automatic.
