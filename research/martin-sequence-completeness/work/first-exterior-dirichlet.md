# First-core exterior Dirichlet representation

This note gives a new positive parametric representation of the surviving first-core candidate. It retains the full dependence on the three finite boundary distances. It does not prove the candidate identity. The exterior reduction and its relation to the first-core identity are in [first-core-exterior.md](first-core-exterior.md); the exact forest support and compact positive formula are in [first-exterior-polynomial.md](first-exterior-polynomial.md).

## Graph and normalization

Put \(D=4r\), \(g_r(x)=|x|^{-2r}\), and \(d\mu(x)=d^Dx/\pi^{D/2}\). After fixing the fourth boundary point at infinity, both exterior graphs have three finite boundary vertices, five integrated vertices, twelve propagator edges, and one additional edge joining boundary points \(0,1\). The last edge has value one when \(q_{01}=|x_0-x_1|^2=1\). For arbitrary finite boundary locations its common contribution is \(q_{01}^{-r}\).

The twelve-edge source graph has boundary \((0,1,z)=(1,2,6)\), internal vertices \((X,Y,U,V,W)=(4,5,8,9,10)\), and ordered edge list

\[
(1,4),(1,5),(2,4),(2,9),(4,8),(4,10),
(5,6),(5,8),(6,9),(6,10),(8,9),(8,10).
\]

The target has boundary \((0,1,z)=(2,3,4)\), internal vertices \((A,B,C,D,E)=(6,7,8,9,10)\), and ordered edge list

\[
(2,6),(2,9),(3,7),(3,8),(4,6),(4,8),
(6,7),(6,10),(7,10),(8,9),(8,10),(9,10).
\]

All twelve edge exponents equal \(r\). Denote their conductances by \(s_1,\ldots,s_{12}\).

## Determinant cancellation

Let \(U(s)\) be the determinant of the five by five internal Dirichlet Laplacian. Let

\[
\Phi(s;q)=q_{01}\Phi_{01}(s)+q_{0z}\Phi_{0z}(s)+q_{1z}\Phi_{1z}(s).
\]

Gaussian integration gives

\[
\mathcal F_G(q)=\frac{q_{01}^{-r}}{\Gamma(r)^{12}}
\int_{\mathbb R_{>0}^{12}}
\prod_e t_e^{r-1}\,dt_e\,
U(t)^{-2r}\exp\!\left[-\frac{\Phi(t;q)}{U(t)}\right].
\tag{1}
\]

Here \(U\) has degree five and \(\Phi\) has degree six. Set \(t_e=\lambda s_e\), with \(\sum_e s_e=1\). The scale integral is

\[
\int_0^\infty\lambda^{2r-1}
e^{-\lambda\Phi(s;q)/U(s)}\,d\lambda
=\Gamma(2r)\left(\frac{U(s)}{\Phi(s;q)}\right)^{2r}.
\]

Consequently the first determinant cancels exactly:

\[
\boxed{\displaystyle
\mathcal F_G(q)=
\frac{q_{01}^{-r}\Gamma(2r)}{\Gamma(r)^{12}}
\int_{\Delta_{11}}
\frac{\prod_{e=1}^{12}s_e^{r-1}\,ds_1\cdots ds_{11}}
{\bigl(q_{01}\Phi_{01}(s)+q_{0z}\Phi_{0z}(s)+q_{1z}\Phi_{1z}(s)\bigr)^{2r}}.}
\tag{2}
\]

The twelve variables are positive and \(s_{12}=1-\sum_{e<12}s_e\). Formula (2) holds in the ordinary convergence domain, and therefore wherever both sides have the corresponding analytic continuation. It is an integral in the second forest polynomial alone, rather than the usual pair of graph polynomials.

Each \(\Phi_{ij}\) is the squarefree degree-six generating polynomial of spanning two-forests in which boundary vertices \(i,j\) belong to one tree and the remaining boundary vertex belongs to the other. Both trees meet the boundary. Thus its coefficient convention can be verified directly without a symbolic determinant expansion.

## Positive electrical change of variable

There is an explicit rational, positive change of variables for any internal degree-three star. If its conductances are \(x_1,x_2,x_3\), put \(S=x_1+x_2+x_3\) and

\[
y_{12}=\frac{x_1x_2}{S},\qquad
y_{13}=\frac{x_1x_3}{S},\qquad
y_{23}=\frac{x_2x_3}{S}.
\]

Write \(T=y_{12}y_{13}+y_{12}y_{23}+y_{13}y_{23}\). The inverse is

\[
x_1=T/y_{23},\qquad x_2=T/y_{13},\qquad x_3=T/y_{12}.
\]

This map is homogeneous of degree one, is bijective on the positive orthant, and has logarithmic Jacobian of absolute value one:

\[
\left|\det\frac{\partial(\log x_1,\log x_2,\log x_3)}
{\partial(\log y_{12},\log y_{13},\log y_{23})}\right|=1.
\tag{3}
\]

The Schur complement replaces the star by its electrical triangle and satisfies \(\Phi_{\rm old}=S\Phi_{\rm new}\), retaining every boundary distance. Furthermore,

\[
\frac{x_1x_2x_3}{S^2}
=\frac{y_{12}y_{13}y_{23}}{T}.
\tag{4}
\]

Therefore, in the projective logarithmic measure, replacing one star converts

\[
\frac{(x_1x_2x_3)^r}{\Phi_{\rm old}^{2r}}
\quad\longmapsto\quad
\frac{(y_{12}y_{13}y_{23})^r}
{T^r\Phi_{\rm new}^{2r}}.
\tag{5}
\]

There is no unspecified Jacobian or Gamma factor in this change. The extra quadratic denominator \(T^r\) is essential: ordinary electrical equivalence alone is not an identity between equal-exponent graph integrals.

For the source, eliminate the three independent degree-three vertices \(Y,V,W\). Their neighbor sets are \(\{0,z,U\}\), \(\{1,z,U\}\), and \(\{X,z,U\}\). This gives a graph with only two internal vertices \(X,U\), three added electrical triangles, and precisely three quadratic factors of the form \(T^r\). The edge parameters remain separate when different triangles produce parallel edges. For the target, eliminate \(B,D\), whose neighbor sets are \(\{1,A,E\}\) and \(\{0,C,E\}\). This gives three internal vertices \(A,C,E\) and two such quadratic factors. These are exact positive rational coordinate presentations of the two sides; identifying them requires a recoupling of the decorated network, not a bare electrical reduction.

## Precise transformation target

Define the projective logarithmic form

\[
\Omega(s)=\frac{\sum_i(-1)^{i-1}s_i\,
ds_1\wedge\cdots\widehat{ds_i}\cdots\wedge ds_{12}}
{\prod_i s_i}.
\]

After removing the common prefactor in (2), the full parameter dependence is

\[
\int_{\mathbb P_{>0}^{11}}
\left(\frac{\prod_es_e}{\Phi_G(s;q)^2}\right)^r\Omega(s).
\tag{6}
\]

One sufficient constructive certificate would be a positive projective birational map \(t=T(s)\), independent of the three distances, and a positive rational function \(\chi(s)\), with

\[
\Phi_{35,ij}(T(s))=\chi(s)\Phi_{31,ij}(s),\qquad
\prod_eT_e(s)=\chi(s)^2\prod_es_e,\qquad
|T^*\Omega|=|\Omega|.
\tag{7}
\]

All three colored polynomial identities are required. The star-to-triangle map gives an explicit available building block with its complete measure effect, but (7) has not been obtained.

The exact forest support sizes are

\[
(116,183,183)\quad\text{and}\quad(133,176,176).
\]

They already exclude an edge-variable permutation, even allowing a boundary-distance permutation. More generally, they exclude an invertible monomial torus substitution that identifies the all-\(r\) densities up to a common monomial factor: such a substitution maps distinct exponent vectors injectively and preserves the support size in each color. Setting one homogeneous edge variable to one does not identify two distinct degree-six monomials, so this statement also applies in a projective monomial chart. This obstruction does not exclude nonmonomial rational maps, integral identities, or an equality after further Mellin integration.

## Convex large-parameter diagnostic

At fixed positive distances, use logarithmic edge coordinates with one coordinate fixed and define

\[
L_G(x;q)=2\log\Phi_G(e^x;q)-\sum_e x_e.
\tag{8}
\]

It is a convex log-sum-exp function. Its gradient vanishes exactly when every edge has marginal inclusion probability one half under the positive forest distribution proportional to \(q_{ij}e^{m\cdot x}\). A positive stationary point is therefore a global minimizer. Write \(Z_G(r;q)\) for the integral in (6) and \(\kappa_G(q)=\inf_xL_G(x;q)\). If \(Z_G(r_0;q)<\infty\) for one positive \(r_0\), then

\[
\lim_{r\to\infty}-\frac1r\log Z_G(r;q)=\kappa_G(q).
\tag{9}
\]

Indeed \(Z_G(r;q)\le e^{-(r-r_0)\kappa_G(q)}Z_G(r_0;q)\), while integration on a fixed small neighborhood of a point with \(L_G<\kappa_G+\epsilon\) gives the converse exponential bound. This proves the required Laplace principle without presupposing a nondegenerate saddle. A rigorous difference of these minima at a realizable boundary shape would disprove the proposed all-dimensional exterior identity, without evaluating any period or Martin coefficient. A bounded exploratory saddle calculation is recorded separately; numerical values alone are not such a proof.

For a finite support with unit coefficients, any rational probability vector \(p_m\) satisfying \(\sum_mp_m m_e=1/2\) gives the rigorous dual bound

\[
\kappa_G(q=1)\geq -2\sum_mp_m\log p_m.
\tag{10}
\]

Together with the value at an explicit positive rational edge vector, this supplies a finite upper/lower certificate if the two capacities differ.

The single bounded equilateral experiment instead found matching algebraic critical points. Exact substitution, recorded in [first-exterior-polynomial.md](first-exterior-polynomial.md), proves that both capacities are

\[
e^{\kappa}=112896+46080\sqrt6,
\]

and both eleven-dimensional logarithmic Hessian determinants are

\[
\det H=\frac{55}{216}-\frac{2155\sqrt6}{20736}>0.
\]

At both critical points the normalized distance coefficients are

\[
\frac{(\Phi_{01},\Phi_{0z},\Phi_{1z})}{\Phi}
=\left(\frac23-\frac{\sqrt6}{6},
\frac16+\frac{\sqrt6}{12},
\frac16+\frac{\sqrt6}{12}\right).
\]

Thus the exponential scale, leading Gaussian amplitude, and first distance gradient all agree at the equilateral boundary. The Hessian is a covariance matrix; its positive determinant proves full affine support in the projective chart. Strict convexity then gives the unique minimum, and the interior gradient condition gives coercivity. Accordingly the usual leading Laplace term is justified here:

\[
Z_G(r;1,1,1)\sim
e^{-r\kappa}\frac{(2\pi/r)^{11/2}}{\sqrt{\det H}}.
\]

This matching local data constrains a possible recoupling but does not supply one. A separate [degree-two auxiliary coefficient](first-exterior-residue.md) also matches exactly. There was no further optimizer run, higher asymptotic coefficient calculation, or higher auxiliary coefficient scan.
