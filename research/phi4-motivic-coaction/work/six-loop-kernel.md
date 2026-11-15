# Six-loop cut kernel

Date: 2026-11-15. Status: an explicit analytic cut model, a local endpoint correction, and a finite Stokes target. The subsequent [global contour calculation](six-loop-global-contour.md) proves the endpoint-corrected ordinary integral formula for the explicitly defined word-ladder model, including its joint corner and infinity. The canonical graph-to-word comparison and signed relation remain open. In particular, the mixed moment cannot be evaluated by dropping the endpoint arc in the all-triangle contour argument.

The entry was read in full. The canonical position-space comparison and fixed graph representatives are supplied by [position-space-route.md](position-space-route.md) and [marked-product-route.md](marked-product-route.md). The corresponding positive rational kernels are developed in the six-loop parent route; the polylogarithmic expressions below remain an analytic computational model until their framed transport is established.

## Two moments

Use the normalization $d^4x/\pi^2$ and define the triangle and two-step ladder functions by

\[
f(z)=\int\frac{d^4x}{\pi^2\,N(x)N(x-1)N(x-z)},
\qquad
g(z)=\int\frac{d^4x}{\pi^2}\frac{f(x)}{N(x)N(x-z)}.
\]

For the chosen completed graph representatives, the two periods have the moment forms

\[
m=P_{6,4}=\int\frac{d^4z}{\pi^2}f(z)^4,
\qquad
\ell=P_{6,3}=\int\frac{d^4z}{\pi^2}
\frac{f(z)^2g(z)}{N(z-1)}.
\tag{1}
\]

Write $w=\bar z$, $L=\log(zw)$, and $\Phi_1=(z-w)f$, $\Phi_2=(z-w)g$. The familiar analytic ladder expressions are

\[
\begin{aligned}
\Phi_1={}&2(\operatorname{Li}_2(z)-\operatorname{Li}_2(w))
-L(\operatorname{Li}_1(z)-\operatorname{Li}_1(w)),\\
\Phi_2={}&6(\operatorname{Li}_4(z)-\operatorname{Li}_4(w))
-3L(\operatorname{Li}_3(z)-\operatorname{Li}_3(w))\\
&+\frac{L^2}{2}(\operatorname{Li}_2(z)-\operatorname{Li}_2(w)).
\end{aligned}
\tag{2}
\]

Here $\operatorname{Li}_1(z)=-\log(1-z)$. The primary contour construction is Schnetz, [*Calculation of the φ⁴ 6-loop non-zeta transcendental*](https://arxiv.org/html/hep-th/9912149), equations (9), (14)–(18) and Proposition 8. Its measure is $d^4x/(4\pi^2)$, so each integrated vertex introduces a factor four when translating to (1). Its equation (18) assumes every ladder index is positive; that hypothesis excludes the $f_0(z)=1/N(z-1)$ factor in $\ell$.

## Finite rectangle

After angular contour deformation, use $0<x<1<y$, and define

\[
u=\log x,\quad v=\log y,\quad b=u-v,
\qquad
A=\operatorname{Re}\Phi_1(x,y+i0),\quad
C=\operatorname{Re}\Phi_2(x,y+i0).
\]

The explicit boundary values are

\[
\Phi_1^{\pm}=A\pm i\pi b,
\qquad
\Phi_2^{\pm}=C\pm i\pi b_2,
\qquad b_2=-\frac12uvb.
\tag{3}
\]

They follow directly from the polylogarithm discontinuities. The fourth moment has the convergent analytic rectangle formula

\[
\boxed{
m=-2\int_0^1dx\int_1^\infty dy\,
\frac{bA(A^2-\pi^2b^2)}{(x-y)^2}.
}
\tag{4}
\]

This retains the finite contour kernel before the infinite sums used in the historical evaluation. A change $x=e^{-a},y=e^c$ makes its rational measure

\[
\frac{dx\,dy}{(x-y)^2}
=\frac{e^{-(a+c)}}{(1-e^{-(a+c)})^2}\,da\,dc,
\qquad a,c>0,
\]

which is useful for numerical exploration but is not needed for a formal-period proof.

## The missing endpoint

For the mixed moment, a naive use of the same contour collapse would insert the discontinuity

\[
\Phi_1^{+\,2}\Phi_2^+
-\Phi_1^{-\,2}\Phi_2^-
=2\pi i\bigl[b_2(A^2-\pi^2b^2)+2ACb\bigr]
\]

over the denominator $(x-y)(1-x)(1-y)$. This is not an ordinary convergent double integral.

To see the precise problem, restrict by inversion symmetry to the half-rectangle

\[
D_+=\{y>1,\quad 1/y<x<1\}
\]

and put

\[
\mathcal D(x,y)=
-\frac{b_2(A^2-\pi^2b^2)+2ACb}
{(x-y)(1-x)(1-y)}.
\]

For fixed $y>1$, write $q=1/y=e^{-v}$ and define

\[
\begin{aligned}
B(v)&=2\operatorname{Li}_2(q)-2\zeta(2)-v\log(1-q),\\
C_0(v)&=6\operatorname{Li}_4(q)+3v\operatorname{Li}_3(q)
+\frac{v^2}{2}\operatorname{Li}_2(q)\\
&\hspace{1em}-3v\zeta(3)-\frac{\pi^2v^2}{12}-\frac{\pi^4}{15},\\
F_0(y)&=\frac{C_0(\log y)}{(y-1)^2}.
\end{aligned}
\tag{5}
\]

Then, as $x\uparrow1$,

\[
A=v\log(1-x)+B(v)+O((1-x)\log(1-x)),
\qquad C=C_0(v)+O((1-x)\log(1-x)).
\]

Consequently

\[
\boxed{
\mathcal D(x,y)
=\frac{2F_0(y)v}{1-x}
\bigl[v\log(1-x)+B(v)\bigr]
+O(\log^k(1-x))
}
\tag{6}
\]

for a finite $k$. The leading term has a logarithmic-square divergence after integration. In the original angular contour it is canceled by the small arc around the endpoint where $z=1$. Omitting that arc is an invalid shortcut, even though the original four-dimensional integral in (1) converges.

## Local arc correction

At radial coordinate $r>1$, the endpoint is at angular variable $t=1/r$. Put $\delta=t-1/r$; then $z-1=r\delta$. The local singular part of the angular integrand is a quadratic polynomial in $\log\delta$ divided by $\delta$. The elementary circle average

\[
\frac{1}{2\pi}\int_{-\pi}^{\pi}
(\log\epsilon+i\theta)^2\,d\theta
=(\log\epsilon)^2-\frac{\pi^2}{3}
\tag{7}
\]

determines its finite contribution. Combining it with the integral of the explicit divergent term in (6) leaves

\[
\boxed{
\mathcal E(y)=F_0(y)
\left[
4\bigl(\operatorname{Li}_2(1/y)-\zeta(2)\bigr)^2
-\frac{\pi^2}{3}\log^2y
\right].
}
\tag{8}
\]

The simplification uses

\[
B(v)+v\log(1-e^{-v})
=2\bigl(\operatorname{Li}_2(e^{-v})-\zeta(2)\bigr).
\]

Thus the endpoint-corrected candidate representation for the mixed moment is

\[
\begin{aligned}
\ell\stackrel{?}{=}
\int_1^\infty dy\bigg\{&
\int_{1/y}^1dx\left[
\mathcal D(x,y)
-\frac{2F_0(y)v[v\log(1-x)+B(v)]}{1-x}
\right]\\
&+\mathcal E(y)\bigg\}.
\end{aligned}
\tag{9}
\]

For each fixed $y>1$, the subtraction removes the nonintegrable endpoint explicitly. The local arc calculation gives the displayed coefficient and sign. The subsequent [global argument](six-loop-global-contour.md) supplies the joint-corner and large-$y$ bounds and proves (9) for the ordinary word-model moment. The framed interpretation of the limiting contour and its total comparison with the original graph remain open, so the question mark still applies to its use as a canonical graph identity.

Exploratory quadrature was used only to diagnose endpoint behavior; it converged slowly in poorly adapted coordinates and is not part of the certificate. No coefficient or normalization has been selected from the desired signed relation or a numerical fit. The displayed factors come from the explicit position-space measure, contour orientation, and local arc calculation. No high-precision validation or numerical period lifting is claimed.

## Finite differential target

The ladder expressions obey four exact identities, with subscripts denoting derivatives in $u,v$:

\[
C_{uv}=-A,
\qquad
A_{uv}=-\frac{x-y}{(1-x)(1-y)},
\]

\[
(\partial_u+\partial_v)A=(u+v)A_{uv},
\qquad
(\partial_u+\partial_v)C=-\frac{u+v}{2}A.
\tag{10}
\]

Moreover, $xy/(x-y)^2$ depends only on $u-v$. Equations (8)–(10) convert the signed relation into a specific finite two-variable Stokes problem with a known one-dimensional boundary expression. A useful next construction would identify a primitive for the combination of the bulk kernel in (4) and sixteen times the subtracted kernel in (9), retaining (8). Merely integrating the bare mixed discontinuity cannot establish the relation.

[six_loop_cut.py](six_loop_cut.py) checks the differential identities, the two polynomial jumps, the ladder monodromy coefficient, and (7). All eight checks pass; the [output](six-loop-cut.json) states that these checks do not establish a global contour theorem or a canonical lift.

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_cut.py
```

## Source boundary

Schnetz's [1999 paper](https://arxiv.org/html/hep-th/9912149) supplies the analytic ladder and contour framework. The mixed endpoint expansion and the local correction above are the present calculation. Broadhurst's [1985 report, §6.3, equation (6.12)](https://arxiv.org/html/1604.08027) describes finding the special combination and numerically verifying it to nine significant figures; that passage itself is not a canonical proof. No identity in this note is promoted from numerical equality to equality of Brown's canonical lifts.
