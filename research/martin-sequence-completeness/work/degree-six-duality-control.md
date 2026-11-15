# An exact degree-six duality control

Research date: 2026-11-15. Compressed weighted planar duality gives two six-regular multigraphs with equal basepoint periods in the natural homogeneous \(D=6s\) family but different Martin sequences. All formulas below are ordinary convergent beta integrals or direct coefficient identities. This is outside the four-regular graph problem and is not an admissible counterexample to it. The family uses exponent \(s\) on each labeled edge; no claim about a standard \(\phi^6\) propagator convention is intended.

## Completed graph and dual

Let \(G\) be \(K_4\) with each of its six edges doubled. Every vertex has degree six. Removing one vertex leaves a triangle with three compressed bundles of exponent \(2s\), in dimension \(D=6s\). Thus \(h=D/2=3s\).

The planar dual of the supported triangle is a dipole with three distinct parallel edges. Each gets exponent

\[
\beta=3s-2s=s.
\]

Each dual vertex has incident exponent sum \(3s\), so completion adds an edge of exponent \(3s\) from each to a new vertex. Aggregating the three parallel dipole edges gives a triangle with exponent \(3s\) on every side. Denote this completion by \(G^*\); as an ordinary base graph it is the triangle with every side tripled, again six-regular.

Every nontrivial completed cut of \(G\) is a \(2|2\) cut with exponent \(8s>6s\). The three-vertex target has no cut with at least two vertices on both sides. The direct integrals below also establish ordinary convergence for all positive \(s\).

## Homogeneous period normalization

For a positive planar decompletion with spanning-tree polynomial \(T\), use the normalization of [weighted planar duality](weighted-planar-duality.md):

\[
J=\frac{\Gamma(h)}{\prod_e\Gamma(\alpha_e)}
\int\Omega_{\log}\frac{\prod_e x_e^{\alpha_e}}{T(x)^h}.
\tag{1}
\]

For the source triangle, \(T=xy+xz+yz\) and \(\alpha=(2s,2s,2s)\). In the gauge \(z=1\), its raw projective integral is

\[
\int_0^\infty\!\int_0^\infty
\frac{x^{2s-1}y^{2s-1}}{(xy+x+y)^{3s}}\,dx\,dy.
\]

The substitutions \(x=1/u\), \(y=1/v\) turn it into the Dirichlet integral

\[
\int_0^\infty\!\int_0^\infty
\frac{u^{s-1}v^{s-1}}{(1+u+v)^{3s}}\,du\,dv
=\frac{\Gamma(s)^3}{\Gamma(3s)}.
\tag{2}
\]

These integrals converge absolutely for \(\Re s>0\). Multiplying by the source prefactor in (1) gives

\[
\boxed{J_G(s)=\frac{\Gamma(s)^3}{\Gamma(2s)^3}.}
\tag{3}
\]

Equivalently, for integer dimension \(6s\), the completed position-space integral is the ordinary one-vertex convolution with two propagators of exponent \(2s\); its beta factor is the same quotient.

For the raw dual dipole, \(T^*=x+y+z\) and \(\beta=(s,s,s)\). Its projective integral is already (2), and the prefactor is \(\Gamma(3s)/\Gamma(s)^3\). Hence

\[
\boxed{J_{G^*}(s)=1.}
\tag{4}
\]

The dual period factor is \(\Gamma(2s)^3/\Gamma(s)^3\), exactly as predicted by the raw edge-labelled duality formula. At the six-dimensional basepoint,

\[
J_G(1)=J_{G^*}(1)=1.
\]

The full families differ: for example \(J_G(2)=1/216\), whereas \(J_{G^*}(2)=1\).

## Exact Martin sequence

After \(r\)-fold edge replication, the source triangle has bundle multiplicities \(2r\) and half-degree \(h=3r\). Its coefficient is

\[
[x^{2r}y^{2r}z^{2r}](xy+xz+yz)^{3r}
=\frac{(3r)!}{(r!)^3},
\]

because each of its three spanning-tree monomials must occur exactly \(r\) times. The compressed integer coefficient formula therefore gives

\[
\boxed{
M(G^{[r]})=
\frac{((2r)!)^3}{(3r)!}\frac{(3r)!}{(r!)^3}
=\left(\frac{(2r)!}{r!}\right)^3.
}
\tag{5}
\]

For the raw dual dipole, the corresponding coefficient is

\[
[x^r y^r z^r](x+y+z)^{3r}
=\frac{(3r)!}{(r!)^3}.
\]

Its prefactor is \((r!)^3/(3r)!\), so

\[
\boxed{M((G^*)^{[r]})=1.}
\tag{6}
\]

This also follows directly from the source normalization for a regular loopless three-vertex graph. At a source vertex, the unique loopless transition has multiplicity \(r\) between each pair of its neighbors. It has \(((2r)!/r!)^3\) labeled pairings, and every transition produces the target triangle with side multiplicities \(3r\).

In particular, the first Martin values are \(8\) and \(1\), despite equal basepoint periods. The factorial duality ratio is \((r!/(2r)!)^3\); it is not obtained by evaluating the reciprocal Gamma factor at \(s=r\).

## Degree-four boundary

Both endpoint graphs here are six-regular, not four-regular. Their Gamma complement is \(c\mapsto3-c\), not the \(c\mapsto2-c\) complement in the scalar \(\phi^4\) rigidity theorem. Thus the degree-four hypothesis cannot simply be removed from that theorem or from the original problem.

As a further normalization check, direct Gamma limits give \(J_G(0)=8\) and

\[
J_G(-r)=8(-1)^r\left(\frac{(2r)!}{r!}\right)^3,
\]

whereas \(J_{G^*}\equiv1\). The parity visible here is absent from the four-regular interpolation formula. The control is fully explained by weighted duality and ordinary degree-six normalization; it makes no claim of a four-regular counterexample.
