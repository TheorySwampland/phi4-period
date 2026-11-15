# Exact joint contour corner

Date: 2026-11-15. The entry was read in full. This note replaces the joint-corner bounds in [six-loop-global-contour.md](six-loop-global-contour.md) by explicit finite word identities and positive normal factors. It also computes the local cutoff-coordinate cylinder. These are pieces of the relative contour comparison, not an independent proof of the graph-to-word map or of the full six-loop relation. The new derivation awaits review.

## Coordinate and word germ

Put

\[
a=1-x,\qquad b=y-1,\qquad
u=\log(1-a),\qquad v=\log(1+b).
\]

The half-rectangle has $0<a<b/(1+b)$. Near its joint corner take $a,b<1/2$. Define finite rational path coefficients

\[
\begin{aligned}
U(a)&=\int_0^1\frac{dt}{1-at},&
V(b)&=\int_0^1\frac{dt}{1+bt},\\
P(a)&=\int_{[0,1]^2}\frac{ds\,dt}{1-ast},&
Q(b)&=-\int_{[0,1]^2}\frac{ds\,dt}{1+bst},\\
T(a,b)&=\int_0^1\frac{t\,dt}{(1-at)(1+bt)}.
\end{aligned}
\tag{1}
\]

Their denominators are units on the displayed compact charts. They give the exact framed identities

\[
u=-aU,\quad v=bV,\quad
\operatorname{Li}_2(a)=aP,\quad
\operatorname{Li}_2(-b)=bQ,\quad
U-V=(a+b)T.
\tag{2}
\]

All products below mean tensor products of the indicated finite path objects.

For the higher polylogarithms it is helpful to remove the explicit branch logarithm first. Set $L_h=\log(1+h)$ and define the holomorphic finite word germs $J_n(h)$ by

\[
J_1=0,\qquad J_n(0)=\zeta^{\mathfrak m}(n),
\qquad
J_n'(h)=\frac{J_{n-1}(h)}{1+h}
+\frac{L_h^{n-1}}{(n-1)!h}quad(2\le n\le4).
\tag{3}
\]

These are finite rational iterated paths from $0$ to $h$, with the stated constant frames. The apparent quotient at $h=0$ is regular: writing $L_h=h\int_0^1dt/(1+ht)$ makes its second term $h^{n-2}$ times a product of unit-denominator paths. In particular $J_2(h)=\zeta^{\mathfrak m}(2)-\operatorname{Li}_2^{\mathfrak m}(-h)$.

On the coherently continued sheet one has the finite word identity

\[
\operatorname{Li}_n(1+h)
=J_n(h)-\frac{\log(-h)L_h^{n-1}}{(n-1)!}.
\tag{4}
\]

It follows by path differentiation and equality of the tangential endpoint frames. This is an identity between specified word objects; no numerical period injectivity is involved.

## Exact numerator division

Let $A,C$ denote the real-bank coefficients in the global contour note. The word relation (4) gives

\[
A=(v-u)(\log a+\log b)
-2\bigl(\operatorname{Li}_2(a)-\operatorname{Li}_2(-b)\bigr).
\tag{5}
\]

Write $L=\log a+\log b$ and put

\[
\alpha_0=VL+2Q,\qquad
\alpha_1=UL-2P.
\]

Then, with no asymptotic remainder,

\[
\boxed{A=b\alpha_0+a\alpha_1.}
\tag{6}
\]

The earlier endpoint coefficient $A_0=v\log a+B(v)$ is exactly $b\alpha_0$.

Define the antisymmetric holomorphic coefficient

\[
\begin{aligned}
\mathcal H(h,k)={}&6(J_4(h)-J_4(k))
-3(L_h+L_k)(J_3(h)-J_3(k))\\
&+\tfrac12(L_h+L_k)^2(J_2(h)-J_2(k)).
\end{aligned}
\]

Equation (4) gives the exact decomposition

\[
C=\mathcal H(-a,b)
+\tfrac12uv(u-v)(\log a+\log b).
\tag{7}
\]

The endpoint $C_0(v)$ in the global contour note is $\mathcal H(0,b)$. Set

\[
\begin{aligned}
\gamma_0(b)&=\int_0^1\partial_k\mathcal H(0,bt)\,dt,\\
\gamma_1(a,b)&=-\int_0^1\partial_h\mathcal H(-at,b)\,dt
+\tfrac12bUV(aU+bV)L.
\end{aligned}
\tag{8}
\]

These are again finite path expressions with no inverse normal powers. Equations (7)–(8) imply

\[
\boxed{C=b\gamma_0+a\gamma_1,\qquad C_0=b\gamma_0.}
\tag{9}
\]

The holomorphic divided differences in (8) do not cross an internal branch point: the branch logarithms were extracted explicitly in (4). The only singular coefficient functions remaining in (6) and (9) are the displayed finite powers of $\log a$ and $\log b$.

## Subtracted density

Keep the original definitions

\[
b_1=u-v,\qquad b_2=-uv(u-v)/2,
\]

\[
\mathcal D=-\frac{b_2(A^2-\pi^2b_1^2)+2ACb_1}{(a+b)ab},
\qquad
\mathcal S=\frac{2(C_0/b^2)vA_0}{a}.
\]

The factor written $\pi^2$ means the specified Tate coefficient when the formulas are read in realizations.

Put $a=b\tau$ and

\[
k=\frac{v-u}{a+b}=\frac{\tau U+V}{1+\tau}.
\]

The difference that was estimated in the analytic argument now has an exact path factor:

\[
\boxed{k-V=aT.}
\tag{10}
\]

Substituting (6), (9) and (10) gives

\[
\boxed{
\begin{aligned}
\mathcal D-\mathcal S={}&
2k(\alpha_1\gamma_0+\alpha_0\gamma_1
+\tau\alpha_1\gamma_1)
+2bT\alpha_0\gamma_0\\
&+\frac{b^2}{2}UVk\left[
(\alpha_0+\tau\alpha_1)^2
-\pi^2(1+\tau)^2k^2\right].
\end{aligned}}
\tag{11}
\]

Every coefficient in (11) is regular or logarithmic on the compact chart $0\le\tau\le1/(1+b)$, $0\le b<1/2$. In particular, there is no remaining $1/\tau$, $1/b$ or $1/a$ prefactor. The cancellation in (10) is essential for this assertion.

The top form has the exact normal form

\[
(\mathcal D-\mathcal S)\,da\wedge db
=b(\mathcal D-\mathcal S)\,d\tau\wedge db
=b^2\tau(\mathcal D-\mathcal S)\,d\log\tau\wedge d\log b.
\tag{12}
\]

Here $\log a=\log b+\log\tau$ by the positive path composition. Thus the coefficient in (12) has positive monomial order at both $b=0$ and $\tau=0$.

To interpret this as a relative cochain statement, expand each logarithm as an ordered rational path and resolve its endpoint flags. The finite local identity $s\log^j s$ is represented using ordered variables $s=t_0\cdots t_j$; on every face above $s=0$, the pulled-back coefficient vanishes or the form contains the normal differential. Unit-denominator paths in (1), (3) and (8) remain regular under these refinements. Therefore (12) has zero restriction on every added face above $b\tau=0$, including the iterated corner. This is a differential-representative and boundary-map calculation, not an inference from an analytic bound.

The leading formal coefficient, as a consistency check, is

\[
-12\zeta^{\mathfrak m}(3)(\tau+2)
\bigl(2\log b+\log\tau-2\bigr),
\]

because $U,V,P\to1$, $Q\to-1$, and $\gamma_0,\gamma_1\to-6\zeta^{\mathfrak m}(3)$. No leading coefficient is used in place of the exact identity (11).

## Endpoint one-form

Put $q=1/(1+b)$ and $c=b/(1+b)$. The motivic Euler relation gives

\[
\operatorname{Li}_2(q)-\zeta^{\mathfrak m}(2)
=-\operatorname{Li}_2(c)+v\log c
=b\left[-\frac{P(c)}{1+b}+V(\log b-v)\right].
\]

Call the bracket $\delta_0(b)$. The complete endpoint one-form is exactly

\[
\boxed{
\mathcal E(1+b)\,db
=b\gamma_0(b)
\left[4\delta_0(b)^2-\frac{\pi^2V(b)^2}{3}\right]db.
}
\tag{13}
\]

It is $b^2$ times a logarithmic one-form. The same finite flags give zero restriction at $b=0$ with its canonical endpoint frame.

## Cutoff-coordinate cylinder

A cutoff written at fixed angular radius uses $R=xy$, while the rectangular subtraction uses fixed $y$. Their relation near the endpoint is

\[
R-1=b_R=b-a(1+b)=bc,
\qquad c=1-\tau(1+b),\qquad a=b\tau.
\]

Choose the angular cutoff chart $a\le b/[4(1+b)]$, so $c\ge3/4$. This chart is used only for conversion of the small angular cutoff; it is not the separate radial face $R=1$.

The primitive of the subtraction is

\[
P_y(a,b)=-\frac{C_0}{b^2}(v\log a+B)^2
=-b\gamma_0(b)\alpha_0^2.
\]

Write $\ell=2\log b+\log\tau$ and define

\[
F(b,\ell)=-\gamma_0(b)[V(b)\ell+2Q(b)]^2.
\]

Thus $P_y=bF(b,\ell)$ and the fixed-$R$ counterpart is

\[
P_R=bcF(bc,\ell+\log c).
\]

The finite parameter cylinder $c_s=1-s\tau(1+b)$ gives

\[
F(bc,\ell+\log c)-F(b,\ell)=\tau J,
\]

\[
J=-(1+b)\int_0^1
\left[bF_b(bc_s,\ell+\log c_s)
+\frac{F_\ell(bc_s,\ell+\log c_s)}{c_s}\right]ds.
\tag{14}
\]

The factor $1/c_s$ is a unit. Formula (14) is a finite relative-path identity and retains the cutoff-cylinder coefficient itself.

Differentiating $b_R=bc$ and substituting (14) gives

\[
\begin{aligned}
P_R\,db_R-P_y\,db
=b^2\tau\bigg\{&
\left[\left(-(2+3b)+\tau(1+b)(1+2b)\right)F
+c(1-\tau(1+2b))J\right]d\log b\\
&-c(1+b)(F+\tau J)d\log\tau\bigg\}.
\end{aligned}
\tag{15}
\]

Thus the coordinate-change boundary difference vanishes on every component above the angular cutoff $a=b\tau=0$, including its intersection with $b=0$. The circle's additional Tate polynomial has holomorphic $b$ coefficients and is handled by the same polynomial-in-$\ell$ calculation. Equation (15) is the missing local cutoff-cylinder cancellation; it retains the primitive before taking the endpoint.

## Scope and certificate

The identities above supply the subtracted rectangular corner, its endpoint one-form, and the fixed-radius/fixed-rectangle cutoff conversion as finite relative cochain data. The full angular contour homotopy and the other boundary charts are assembled in the parent contour-realization route. No assertion about the original graph amplitude follows from this corner calculation alone.

[six_loop_contour_corner.py](six_loop_contour_corner.py) checks the finite polynomial identities behind (4), (10)–(12), and (15). Its [output](six-loop-contour-corner.json) separates these algebraic checks from the geometric flag interpretation.

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_contour_corner.py
```
