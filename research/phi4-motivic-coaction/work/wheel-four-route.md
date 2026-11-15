# Canonical four-spoke wheel

## Result

The finite calculation below completes the canonical realization-period evaluation

\[
\boxed{I_{W_4}^{\mathfrak m}=20\zeta^{\mathfrak m}(5).}
\tag{1}
\]

This is a new derivation recorded in the current exploration and awaits independent review. Its operations are specified rational maps, finite chain subdivisions, products, and one compact relative-Stokes relation whose endpoint classes are zero. It does not select a motivic lift from the known numerical wheel value.

Together with the tetrahedron certificate and the marked two-sum product identity, it gives

\[
\boxed{\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]
\subseteq V}
\tag{2}
\]

as a full-coaction-stable subalgebra. The all-graph coaction conjecture remains unresolved.

The proof is assembled from three explicit calculations:

* [wheel-four-method.md](wheel-four-method.md) gives the rational reduction of the rim sector to a triangle integral.
* [wheel-four-integral.md](wheel-four-integral.md) proves the central-sector evaluation and the finite weight-five MZV relation.
* The logarithmic kernel calculation below evaluates the remaining triangle integral.

## Sector reduction

The canonical Henneberg construction in [henneberg-route.md](henneberg-route.md), followed by the exact core-coordinate change in the sector note, gives

\[
I_{W_4}^{\mathfrak m}
=2J_p^{\mathfrak m}+J_r^{\mathfrak m}.
\tag{3}
\]

The equality of the two rim sectors is an actual coordinate interchange preserving their forms and chains. Define

\[
T=XY+X+Y,\qquad
F(X,Y)=\int_0^Xdv\int_0^Yds\,\frac{1}{v+s+vs}.
\]

The sectors have the explicit representations

\[
J_r=\int_{X,Y>0}\frac{dX\,dY}{T}
F(X,Y)\log\left(1+\frac1T\right),
\]

\[
J_p=\int_{X,Y>0}\frac{dX\,dY}{XT}
F(X,Y)\log\left(1+\frac{X^2}{T}\right).
\tag{4}
\]

Each logarithm throughout this note denotes its specified rational logarithm path. Displaying an evaluated logarithm does not change the framed object.

The sector certificate maps $J_r$ to four individually convergent iterated-integral words and uses two displayed cubical rational identities to prove

\[
J_r^{\mathfrak m}=2\zeta^{\mathfrak m}(5).
\tag{5}
\]

For $J_p$, the method note uses reciprocal coordinates, a Möbius logarithm path, finite reordering of the positive domain, and unit-square factors to obtain

\[
J_p=
\int_{0<a<b<1}
\frac{da\,db\,(-\log a)}{b(1-b)(1-a)}
\mathcal L_2\!\left(\frac{(b-a)(1-b)}a\right),
\tag{6}
\]

where

\[
\mathcal L_2(z)=
\int_{0<v<t<z}\frac{dv}{1+v}\frac{dt}{t}
=-\operatorname{Li}_2(-z).
\]

The first expression specifies the rational form and the path for $\mathcal L_2$; the second is optional numerical notation. The direct route to (6) requires no dilogarithm functional identity.

## Triangle coordinate

In (6), use

\[
a=\frac1{1+s},\qquad
b=\frac{1+(1-u)s}{1+s},
\qquad s>0,\quad0<u<1.
\]

The absolute Jacobian is $s/(1+s)^3$. Put

\[
q=u(1-u),\qquad
z_u(s)=\frac{q s^2}{1+s},\qquad
L(s)=\log(1+s).
\]

Then (6) becomes

\[
J_p=\int_0^\infty\frac{L(s)}s\,ds
\int_0^1
\frac{\mathcal L_2(z_u(s))}
{u(1+(1-u)s)}\,du.
\]

The elementary partial fraction identity

\[
\frac1{u(1+(1-u)s)}
=\frac1{1+s}
\left(\frac1u+\frac{s}{1+(1-u)s}\right)
\]

and the symmetry $u\mapsto1-u$ therefore give

\[
J_p=\int_0^\infty
\frac{L(s)}{s(1+s)}
\left(\frac12 H(s)+K(s)\right)\,ds,
\tag{7}
\]

where

\[
H(s)=\int_0^1\frac{\mathcal L_2(z_u(s))}{u(1-u)}\,du,
\qquad
K(s)=\int_0^1
\frac{s}{1+su}\mathcal L_2(z_u(s))\,du.
\tag{8}
\]

Both kernels have finite rational path reductions.

## First kernel

For fixed $u\in(0,1)$, the rational map $t\mapsto z_u(t)$ increases from $0$ to $z_u(s)$ on $[0,s]$. Pulling back the outer path in the definition of $\mathcal L_2$ gives

\[
\mathcal L_2(z_u(s))
=\int_0^s
\frac{t+2}{t(1+t)}
\log(1+z_u(t))\,dt.
\]

This is path functoriality, not an inference from a numerical differential equation. The tetrahedron certificate proved the finite rational identity

\[
\int_0^1\frac{du}{u(1-u)}
\log\left(1+\frac{u(1-u)t^2}{1+t}\right)
=\log^2(1+t).
\]

Consequently,

\[
\boxed{
H(s)=\int_0^s
\frac{t+2}{t(1+t)}\log^2(1+t)\,dt.}
\tag{9}
\]

All paths in this substitution are positive; no divergent summand or limiting value has been introduced.

## Cubic kernel

The second kernel has the finite identity

\[
\boxed{K(s)=\frac16\log^3(1+s).}
\tag{10}
\]

Here is a proof that keeps the endpoint data.

For $s>0$, write

\[
A(u)=\log(1+su),\qquad
B(u)=\log(1+s(1-u)),\qquad L=\log(1+s).
\]

The rational factorization

\[
1+z_u(s)=
\frac{(1+su)(1+s(1-u))}{1+s}
\]

identifies its logarithm path with $A+B-L$. Also,

\[
\frac{\partial}{\partial u}\mathcal L_2(z_u(s))
=\left(\frac1u-\frac1{1-u}\right)
(A+B-L).
\]

Apply the product rule and relative Stokes on the compact $u$-interval to

\[
A(u)\mathcal L_2(z_u(s)).
\]

At both endpoints $z_u(s)=0$, and the defining two-dimensional path of $\mathcal L_2(0)$ is the zero chain. Thus the endpoint classes vanish before applying the numerical period map. In particular, this step is not an argument that an unspecified motivic expression tends numerically to zero.

Putting $g(u)=1/u-1/(1-u)$ gives

\[
K(s)=-\int_0^1g(u)A(u)(A(u)+B(u)-L)\,du.
\]

The term $gAB$ is integrable and changes sign under $u\mapsto1-u$, so its integral is zero by a rational chain involution. Keep the remaining terms together:

\[
K(s)=\int_0^1g(u)A(u)(L-A(u))\,du.
\tag{11}
\]

No separate integral of $gA$ or $gA^2$ is used: those pieces would have an endpoint divergence.

Now set

\[
x=\frac{s}{1+s},\qquad w=(1-u)x,\qquad
\ell(t)=-\log(1-t).
\]

Then $A=\ell(x)-\ell(w)$, $L-A=\ell(w)$, and (11) becomes

\[
K(s)=K_1(x)-K_0(x),
\]

\[
K_1(x)=\int_0^x
\frac{(\ell(x)-\ell(w))\ell(w)}{x-w}\,dw,
\qquad
K_0(x)=\int_0^x
\frac{(\ell(x)-\ell(w))\ell(w)}{w}\,dw.
\]

Both displayed integrals converge separately. The rational involution

\[
v=\frac{x-w}{1-w},\qquad
w=\frac{x-v}{1-v}
\]

reverses $[0,x]$ and satisfies

\[
\frac{dw}{x-w}=-\frac{dv}{v(1-v)},
\qquad
\ell(w)=\ell(x)-\ell(v).
\]

It therefore gives

\[
K_1(x)=K_0(x)
+\int_0^x
\frac{\ell(v)(\ell(x)-\ell(v))}{1-v}\,dv.
\]

Expand $\ell(v)$ as its path on $0<a<v$ and $\ell(x)-\ell(v)$ as its path on $v<b<x$. The remaining expression is exactly one ordered cube:

\[
K_1(x)-K_0(x)
=\int_{0<a<v<b<x}
\frac{da\,dv\,db}{(1-a)(1-v)(1-b)}
=\frac{\ell(x)^3}{6}.
\]

The last equality is finite shuffle subdivision. This proves (10).

The only Stokes step in this kernel proof takes place on a compact interval with collapsed endpoint paths. It can equivalently be written after expanding the logarithm and dilogarithm as rational forms on their product simplices; the product rule is then the usual relative cochain differential. For $u$ approaching an endpoint, $z_u(s)$ has a simple zero. In normalized variables $v=z_u(s)\eta$, $t=z_u(s)\xi$, the dilogarithm form becomes

\[
\frac{z_u(s)\,d\eta\,d\xi}
{(1+z_u(s)\eta)\xi},
\qquad0<\eta<\xi<1.
\]

Its endpoint restriction is zero, confirming the collapsed-chain description at the level of the relative form as well.

To remove the apparent corner factor $1/\xi$ entirely, put $\eta=\xi h$. The same path becomes the fixed unit-square form

\[
\frac{z_u(s)\,dh\,d\xi}{1+z_u(s)\xi h},
\qquad 0<h,\xi<1.
\]

This is regular along the entire square for $z_u(s)\geq0$ and is identically zero on both $u$-endpoint faces. The accompanying logarithm is also a fixed rational interval integral,

\[
A(u)=\int_0^1\frac{su}{1+su\theta}\,d\theta.
\]

Thus the product-rule Stokes relation can be formed on a compact unit cube with rational integrands and literally zero endpoint restrictions.

## Weight-five word

Use $x=s/(1+s)$ and $y=t/(1+t)$ in (7)–(10). Then

\[
\frac{ds}{s(1+s)}=\frac{dx}{x},
\qquad
\frac{t+2}{t(1+t)}\,dt
=\left(\frac2y+\frac1{1-y}\right)dy.
\]

Writing $\ell(x)=-\log(1-x)$, equation (9) gives

\[
H(s)=2\int_0^x\frac{\ell(y)^2}{y}\,dy
+\frac{\ell(x)^3}{3}.
\]

Together with (10), this reduces (7) to

\[
J_p=
\mathcal A+\frac13\int_0^1\frac{\ell(x)^4}{x}\,dx,
\tag{12}
\]

\[
\mathcal A=
\int_0^1\frac{\ell(x)}x\,dx
\int_0^x\frac{\ell(y)^2}{y}\,dy.
\]

The fourth logarithmic power is a shuffle cube. Rational path reversal identifies its ordered word with the defining word for $\zeta^{\mathfrak m}(5)$, giving

\[
\left[\int_0^1\frac{\ell(x)^4}{x}\,dx\right]^{\mathfrak m}
=24\zeta^{\mathfrak m}(5).
\]

The sector note proves the remaining finite identity

\[
\mathcal A^{\mathfrak m}
=6\zeta^{\mathfrak m}(4,1)
+2\zeta^{\mathfrak m}(3,2)
=\zeta^{\mathfrak m}(5).
\tag{13}
\]

For clarity, the second equality follows by subtracting two convergent descriptions of the same product:

\[
\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(3)
=6\zeta^{\mathfrak m}(4,1)
+3\zeta^{\mathfrak m}(3,2)
+\zeta^{\mathfrak m}(2,3)
\]

from finite shuffle subdivision, and

\[
\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(3)
=\zeta^{\mathfrak m}(2,3)
+\zeta^{\mathfrak m}(3,2)
+\zeta^{\mathfrak m}(5)
\]

from the explicit positive cubical rational identity displayed in the sector note. No regularized double-shuffle relation is required.

Equations (12)–(13) give

\[
\boxed{J_p^{\mathfrak m}=9\zeta^{\mathfrak m}(5).}
\]

Combining this with (3) and (5) proves (1).

## Canonical framing and boundary

The starting sector identity (3) was obtained from the canonical graph amplitude by finite positive subdivision and rational maps, retaining both the de Rham form and the Betti chain. The triangle integral (6) has the same explicitly framed interpretation.

All changes in (6)–(13) are rational path pullbacks, products, coordinate involutions, finite subdivisions, and the one compact Stokes relation specified above. The formal-period framework in [canonical-lift-source.md](canonical-lift-source.md) maps each such relation to Brown's category because pullback, connecting and Künneth maps are morphisms of realizations. Rational maps are resolved with their boundary divisors on common models; complete path expressions are retained when splitting their separate values would diverge.

The final iterated-integral word is the standard canonical $\zeta^{\mathfrak m}(5)$ frame. Thus (1) is not inferred from equality of numerical evaluations. Nor does the proof compute the entire graph-period representation of $W_4$ with arbitrary de Rham classes.

## Full coaction and graph family

The full single-zeta coaction is

\[
\Delta_L\zeta^{\mathfrak m}(5)
=(\mathbb L^{\mathrm{dR}})^5\otimes
\zeta^{\mathfrak m}(5)
+\zeta^{\mathrm{dR}}(5)\otimes1.
\]

It follows that

\[
\Delta_L I_{W_4}^{\mathfrak m}
=(\mathbb L^{\mathrm{dR}})^5\otimes
I_{W_4}^{\mathfrak m}
+20\zeta^{\mathrm{dR}}(5)\otimes1.
\]

Together with the tetrahedron, the two canonical amplitudes therefore generate a full-coaction-stable algebra. The Tate characters have been retained.

The graph classification through four loops contains only the bubble, $K_4$ and $W_4$ (there is no two-loop target). Hence the full-group stability of the canonical amplitude span through four loops follows as well:

\[
V_{\leq4}
=\operatorname{span}_{\mathbb Q}
\{1,\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)\}.
\]

The marked two-sum construction supplies a target graph for every nonconstant monomial

\[
(I_{K_4}^{\mathfrak m})^a(I_{W_4}^{\mathfrak m})^b
=6^a20^b(\zeta^{\mathfrak m}(3))^a
(\zeta^{\mathfrak m}(5))^b,
\qquad a,b\geq0,\quad a+b>0.
\]

Its loop order is

\[
h=3a+4b-(a+b-1)=2a+3b+1.
\]

The unit comes from the bubble. This proves the inclusion (2) using finite rational linear combinations in the specified $V$, without assuming multiplicative closure of all of $V$.

The result enlarges the established stable canonical family. It does not prove the bounded-weight classification of all graph periods, the canonical evaluation of other wheel or zigzag graphs, or the full conjecture.

In particular, the MZV-weight-at-most-$11$ part of the algebra in (2) has the eight monomials

\[
1,\quad \zeta^{\mathfrak m}(3),\quad
\zeta^{\mathfrak m}(5),\quad
(\zeta^{\mathfrak m}(3))^2,\quad
\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5),\quad
(\zeta^{\mathfrak m}(3))^3,\quad
(\zeta^{\mathfrak m}(5))^2,\quad
(\zeta^{\mathfrak m}(3))^2\zeta^{\mathfrak m}(5).
\]

Their distinct MZV weights are $0,3,5,6,8,9,10,11$, so they are linearly independent as motivic periods. Thus eight directions of the earlier sixteen-dimensional tabulated MZV certificate now have canonical graph realizations. This is an inclusion statement, not an assertion that these exhaust the amplitudes in those weights.

## Computation and source

* [wheel-four-opposite.py](wheel-four-opposite.py) and its [output](wheel-four-opposite.json) record the rational core/triangle maps and auxiliary opposite-rim calculation.
* [wheel-four-certificate.py](wheel-four-certificate.py) and its [output](wheel-four-certificate.json) record the central-sector map, convergent cubical identities and auxiliary weight-five shuffle calculation.
* [wheel-four-kernel.py](wheel-four-kernel.py) and its [output](wheel-four-kernel.json) record the new triangle, kernel and Möbius identities used above. These symbolic checks concern the algebra; the relative framing and compact Stokes relation are the explicit argument in this note.
* The canonical starting graph construction, formal-period relations and product construction are documented in [henneberg-route.md](henneberg-route.md), [canonical-lift-source.md](canonical-lift-source.md) and [product-route.md](product-route.md). The proof here does not use the published numerical wheel evaluation as an input.
