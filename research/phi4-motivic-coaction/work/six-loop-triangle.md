# Six-loop triangle and contact identity

Date: 2026-11-15. Status: exact graph factorization, a positive rational triangle kernel, and a framed Green/contact identity. These give a concrete Stokes target for the six-loop relation, but do not yet prove $P_{6,4}+16P_{6,3}=12P_3P_4$. New deductions await review.

## Ladder convention

Write $N(x)=\|x\|^2$, $e=(1,0,0,0)$, and use the position normalization $d\mu(x)=d^4x/\pi^2$. At the realization level this means division by $\mathbb T=-(\mathbb L^{\mathfrak m})^2/4$, as established in [position-space-route.md](position-space-route.md). Define actual position-space integral families

\[
F_0(z)=\frac1{N(z-e)},\qquad
F_{k+1}(z)=\int d\mu(w)\,
\frac{F_k(w)}{N(w)N(z-w)}.
\tag{1}
\]

Every occurrence of $F_k$ below can be expanded into its finite rational integral in $k$ four-vector variables. A closed polylogarithmic formula is not needed to define its framing.

The six-loop graphs have the factorizations

\[
P_{6,4}=\int d\mu(z)F_1(z)^4,
\qquad
P_{6,3}=\int d\mu(z)F_0(z)F_1(z)^2F_2(z).
\tag{2}
\]

For $P_{6,4}=K_{4,4}$, put three vertices in one partition at $\infty,0,e$. The fourth vertex in that partition is $z$, and the four other vertices integrate independently to $F_1(z)$.

For the completed $P_{6,3}$ edge list in [marked-product-source.json](marked-product-source.json), choose $\infty=4$, $0=3$, $e=8$, and $z=7$. Vertices 5 and 6 give two copies of $F_1(z)$. Vertices 1 and 2 form the two-step chain defining $F_2(z)$. The edge 7–8 gives $F_0(z)$. This is an exact coordinate factorization of the rational form, with no evaluation assumption. The canonical position comparison and completion identity therefore give the corresponding identities of framed periods.

There are also exact endpoint graph identifications

\[
F_2(e)=I_{K_4},\qquad F_3(e)=I_{W_4}.
\tag{3}
\]

At $z=e$, the two-chain graph has the five nonconstant propagators of the tetrahedron with $0,e$ fixed. The three-chain graph has the seven nonconstant propagators of the four-spoke wheel with center 0 and one rim vertex $e$. The missing edge $0e$ has value one in both cases. Thus (3) identifies the actual canonical frames, independently of their known zeta evaluations.

## Positive triangle kernel

For $A=N(z)$ and $B=N(z-e)$, Feynman parametrization gives

\[
F_1(z)=\int_{\alpha+\beta+\gamma=1\atop\alpha,\beta,\gamma>0}
\frac{d\alpha\,d\beta}
{\alpha\beta+\alpha\gamma A+\beta\gamma B}.
\]

This identity can be implemented with the same finite positive-cover quadric comparison as the position-space bridge. Translation of the integration variable is rational; scaling a completed square by its positive algebraic square root introduces four identical coordinates. The constant affine quadric period is $\mathbb T/2$, so the Feynman factor $\Gamma(3)=2$ cancels it after normalization. No general numerical-period injectivity is required.

Projective gauge $\gamma=1$ yields the positive rational integral

\[
F_1(z)=\int_{a,b>0}
\frac{da\,db}
{(1+a+b)((A+b)a+bB)}.
\]

Set $a=(1+b)v/(1-v)$, $0<v<1$, and define

\[
Q_b=(1+b)(A+b)-bB.
\]

The exact Jacobian identity is

\[
\boxed{F_1(z)=\int_0^\infty db\int_0^1dv\,
\frac1{bB+vQ_b}.}
\tag{4}
\]

Equivalently,

\[
F_1(z)=\int_0^\infty\frac{db}{Q_b}
\log\frac{(1+b)(A+b)}{bB},
\tag{5}
\]

where the logarithm means its actual positive rational path, as exhibited in (4). Write $z=x+iy$ for the plane containing the four-vector and $e$. Then

\[
Q_b=b^2+b(1+A-B)+A=(b+z)(b+\bar z)=(b+x)^2+y^2.
\]

In particular $Q_b\geq0$ on the real position domain. If it vanishes, the full quotient in (5) has a removable singularity; the fixed-interval form (4) keeps that cancellation intact. This is preferable to a segment formula with separately moving poles on the real axis.

The same kernel can be inserted into (1) to obtain a positive massive-triangle representation for $F_2$. Indeed, when $A=N(w)$ and $B=N(w-e)$,

\[
bB+vQ_b=(b+v)\bigl(N(w-\kappa e)+\mu^2\bigr),
\quad
\kappa=\frac{b(1-v)}{b+v},\quad
\mu^2=\frac{bv(1+b)^2}{(b+v)^2}.
\tag{6}
\]

The further reduction of this kernel is developed in [six-loop-relation-route.md](six-loop-relation-route.md).

## Rational contact form

The elementary four-dimensional contact identity has an algebraic normal form. For $q=N(u)$,

\[
\eta=*d(q^{-1})=-2\frac{\Omega_4(u)}{q^2},
\qquad d\eta=0\quad(u\neq0).
\]

Its integral over an oriented linking three-sphere is $-4\mathbb T$: the sphere is twice the projective quadric cycle, whose framed period is $\mathbb T$. After the measure normalization, the contact coefficient is exactly $-4$. Thus the identity conventionally written

\[
\Delta F_0=-4\delta_e,
\qquad
\Delta F_{k+1}=-\frac4{N(z)}F_k
\tag{7}
\]

has a relative-Stokes interpretation. The collision $w=z$ in (1) has a linking quadric fiber with the displayed Tate frame, and its diagonal restriction carries precisely $F_k(z)/N(z)$. This is a framed boundary map, not a numerical delta-function normalization chosen after evaluation.

## Green identity with the desired product boundary

Put $V(z)=1/N(z)$ and define

\[
\mathcal A=\int d\mu(z)\,VF_0(F_1F_3+F_2^2),
\qquad
\mathcal B=\int d\mu(z)\,F_0\nabla F_2\cdot\nabla F_3.
\tag{8}
\]

These are convergent generalized periods. Their individual membership in the physical amplitude span is not asserted. The product rule and (7) give

\[
\Delta(F_2F_3)
=-4V(F_1F_3+F_2^2)
+2\nabla F_2\cdot\nabla F_3.
\]

Apply relative Stokes to the Green three-form

\[
F_0*d(F_2F_3)-(F_2F_3)*dF_0
\tag{9}
\]

on the complement of the endpoint collision loci. The only nonzero contact term occurs at $z=e$. Its diagonal restriction is the product $F_2(e)F_3(e)$ and its normal quadric factor is $-4$, as above. Therefore

\[
-4\mathcal A+2\mathcal B=-4F_2(e)F_3(e),
\]

or

\[
\boxed{\mathcal A^{\mathfrak m}-\frac12\mathcal B^{\mathfrak m}
=I_{K_4}^{\mathfrak m}I_{W_4}^{\mathfrak m}.}
\tag{10}
\]

The endpoint conditions can be stated without selecting numerical limiting constants. At $z=e$, the two ladder endpoint chains in (3) converge. In (9), the term carrying $dF_0$ restricts to their product on the collision diagonal; the term carrying $F_0d(F_2F_3)$ has positive normal order and restricts to zero. At $z=0$, the only marginal ladder clusters are chains connecting the two approaching anchors. Their power count is zero, so resolving their nested flags produces logarithmic factors but no negative radial powers. The Green flux has at least two positive radial powers, which kill its restriction and residue on that boundary. At infinity, quaternion inversion gives the finite graph identity $F_k(z)=N(z)^{-1}F_k(z^{-1})$. The corresponding Green flux has at least four positive powers of the inverse radius. Thus its boundary restriction is zero as well.

Equivalently, expand every ladder into its rational configuration integral before applying (9), resolve the endpoint/collision flags, and use (7) on the linking quadric fibers. The zero and infinity statements then concern positive exceptional-divisor valuations multiplied by logarithmic forms. Only the $z=e$ normal Tate class survives. This describes the formal contact map needed for (10); it does not use a general principle that a numerically vanishing period is zero motivically. The new geometric derivation awaits review.

## Remaining signed relation

Combining (2) and (10), the desired signed relation is equivalent to the vanishing of the explicit finite combination

\[
\boxed{\int d\mu(z)\,
\left[
F_1^4+16F_0F_1^2F_2
-12VF_0(F_1F_3+F_2^2)
+6F_0\nabla F_2\cdot\nabla F_3
\right]=0.}
\tag{11}
\]

No primitive for (11) has been constructed here. The gradient term has a concrete rational kernel: opening its first ladder edges gives

\[
\nabla F_2(z)\cdot\nabla F_3(z)
=4\int d\mu(u)d\mu(v)\,
\frac{F_1(u)F_2(v)}{N(u)N(v)}
\frac{(z-u)\cdot(z-v)}{N(z-u)^2N(z-v)^2}.
\tag{12}
\]

The dot-product identity $2(z-u)\cdot(z-v)=N(z-u)+N(z-v)-N(u-v)$ suggests star-triangle/IBP manipulations, but its separate terms have critical doubled-propagator divergences. They must remain combined until a finite relative-Stokes or subtraction identity has been supplied. Splitting them into unregularized integrals would lose exactly the boundary information needed for the product term.

## Differential guide and evidence

For complex variables $z,w$ treated independently, put $\ell=\log z+\log w$ and $L_n=\operatorname{Li}_n(z)-\operatorname{Li}_n(w)$. The standard candidate ladder numerators

\[
\phi_1=2L_2-\ell L_1,\qquad
\phi_2=6L_4-3\ell L_3+\tfrac12\ell^2L_2
\]

satisfy the exact formal identities

\[
(z\partial_z+w\partial_w)\phi_1=-\ell\phi_0,
\qquad
(z\partial_z+w\partial_w)\phi_2=-\tfrac12\ell\phi_1,
\qquad
z\partial_z\,w\partial_w\phi_2=-\phi_1,
\]

where $\phi_0=(z-w)/[(1-z)(1-w)]$. These identities are useful guides to a complex Stokes primitive. They do not by themselves identify the canonical ladder frames with those closed polylogarithmic expressions; (1) and the positive kernels retain the actual frames.

[six_loop_triangle.py](six_loop_triangle.py) checks six exact kernel and differential identities, with [output](six-loop-triangle.json). Run `uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_triangle.py`. Those checks do not prove (11).

The ladder family and its analytic closed forms appear in Schnetz, [*Calculation of the φ⁴ 6-loop non-zeta transcendental*](https://arxiv.org/html/hep-th/9912149), Definitions 1–3 and Proposition 5. The constructions above keep the original rational integrals and contact data rather than using that paper's spectral expansion as a motivic identification. The full six-loop relation remains unresolved in this route.
