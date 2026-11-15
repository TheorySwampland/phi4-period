# Four-spoke wheel reduction

## Status

This route supplies two exact positive rational reductions for the four-spoke wheel. The first integrates opposite rim edges and produces a four-dimensional product of logarithm paths. The second converts the Henneberg sector $J_p$ into a compact ordered-domain integral and then a triangle integral with explicit rational paths. The second reduction is evaluated in [wheel-four-route.md](wheel-four-route.md), completing $I_{W_4}^{\mathfrak m}=20\zeta^{\mathfrak m}(5)$.

The substitutions and polynomial identities are checked by [wheel-four-opposite.py](wheel-four-opposite.py), with the successful eighteen-check output in [wheel-four-opposite.json](wheel-four-opposite.json). The checks establish the displayed algebra, not a completed canonical evaluation. The formal-period interpretation uses the same finite rational-map, unit-factor and chain relations as the tetrahedron certificate.

## Opposite rim edge

Label the rim edges $a,b,c,d$ cyclically, with spokes $x,y,z,w$ between successive faces. A cycle-basis matrix for the Kirchhoff polynomial is

\[
M=
\begin{pmatrix}
a+x+y&-y&0&-x\\
-y&b+y+z&-z&0\\
0&-z&c+z+w&-w\\
-x&0&-w&d+w+x
\end{pmatrix},
\qquad \Psi_{W_4}=\det M.
\]

Set

\[
S=b+y+z,\quad T=d+x+w,\quad
R=\frac{yz}{S}+\frac{xw}{T},
\]

\[
A=\frac{by}{S}+\frac{dx}{T},\qquad
B=\frac{bz}{S}+\frac{dw}{T}.
\]

The Schur complement in the opposite faces gives

\[
\Psi_{W_4}=ST\big((a+R+A)(c+R+B)-R^2\big).
\]

All quantities $A,B,R,S,T$ are positive on the positive domain. A rational unit-factor extraction in $a$, followed by a Möbius logarithm path in $c$, gives

\[
\int_{a,c>0}\frac{da\,dc}{\Psi_{W_4}^2}
=
\frac{1}{S^2T^2R^2}
\log\left(1+\frac{R^2}{AB+R(A+B)}\right).
\tag{1}
\]

The integration notation in (1) is shorthand for those finite rational operations, as in the tetrahedron calculation; the complete logarithm is retained.

Use rational variables

\[
b=\frac{\ell(1+\eta)}{\eta},\quad
y=\ell(1+\eta)u,\quad
z=\ell(1+\eta)(1-u),
\]

\[
d=\frac{m(1+\xi)}{\xi},\quad
x=m(1+\xi)v,\quad
w=m(1+\xi)(1-v).
\]

Here $\ell,m,\eta,\xi>0$ and $0<u,v<1$. The absolute measure identities are

\[
\frac{db\,dy\,dz}{S^2}
=\frac{d\ell\,d\eta\,du}{1+\eta},
\qquad
\frac{dd\,dx\,dw}{T^2}
=\frac{dm\,d\xi\,dv}{1+\xi}.
\]

The transformed coefficients are

\[
A=\ell u+mv,\quad B=\ell(1-u)+m(1-v),
\]

\[
R=\ell\eta u(1-u)+m\xi v(1-v).
\]

Choose the rational projective gauge $\ell+m=1$ and write $\ell=r$, $m=1-r$. With

\[
\alpha=ru(1-u),\qquad \beta=(1-r)v(1-v),
\qquad A=ru+(1-r)v,
\]

the original wheel period becomes

\[
I_{W_4}
=
\int_{(0,1)^3}dr\,du\,dv
\int_{\eta,\xi>0}
\frac{d\eta\,d\xi}
{(1+\eta)(1+\xi)R^2}
\log\left(1+\frac{R^2}{A(1-A)+R}\right),
\quad R=\alpha\eta+\beta\xi.
\tag{2}
\]

Now put $\eta=Rk/\alpha$, $\xi=R(1-k)/\beta$, $0<k<1$. The $k$-integral is an elementary positive logarithm path:

\[
\int_0^1
\frac{dk}{(\alpha+Rk)(\beta+R(1-k))}
=\frac{1}{R(R+\alpha+\beta)}
\log\frac{(\alpha+R)(\beta+R)}{\alpha\beta}.
\]

This gives the four-dimensional form

\[
I_{W_4}
=
\int_{(0,1)^3}dr\,du\,dv\int_0^\infty
\frac{dR}{R^2(R+\alpha+\beta)}
\log\frac{(\alpha+R)(\beta+R)}{\alpha\beta}
\log\left(1+\frac{R^2}{A(1-A)+R}\right).
\tag{3}
\]

## Column coordinate

There is a useful second rational parametrization of the three unit-interval variables in (3). Regard

\[
\begin{pmatrix}
ru&r(1-u)\\
(1-r)v&(1-r)(1-v)
\end{pmatrix}
\]

as a positive table with total sum one. Its first column sum is $A$. Let its column-conditional coordinates be $x,y\in(0,1)$. Then

\[
r=Ax+(1-A)y,\quad
u=\frac{Ax}{r},\quad
v=\frac{A(1-x)}{1-r}.
\]

The absolute Jacobian is

\[
dr\,du\,dv=\frac{A(1-A)}{r(1-r)}\,dA\,dx\,dy.
\]

Put $R=A(1-A)t$ and define

\[
B_0=x(1-x)y(1-y),
\qquad E_0=A x(1-x)+(1-A)y(1-y),
\]

\[
E=E_0+t\,r(1-r).
\]

The factorization

\[
(xy+rt)((1-x)(1-y)+(1-r)t)=B_0+tE
\]

reduces (3) to

\[
I_{W_4}
=\int_0^1\frac{dA}{A(1-A)}
\int_0^\infty\frac{dt}{t^2}
\log\frac{(1+At)(1+(1-A)t)}{1+t}\ H_A(t),
\tag{4}
\]

\[
H_A(t)=\int_0^1\int_0^1
\frac{dx\,dy}{E}\log\left(1+\frac{tE}{B_0}\right).
\]

Equivalently, the remaining kernel has the entirely rational representation

\[
H_A(t)=\int_0^1dx\int_0^1dy\int_0^t
\frac{ds}{B_0+sE_0+st\,r(1-r)}.
\tag{5}
\]

The outer logarithm in (4) is exactly the tetrahedron logarithm kernel. However, $H_A(t)$ is not independent of $A$: as $A\to0$, its integrand has a logarithmic endpoint divergence in $y$. Therefore replacing $H_A(t)$ by a pure function of $t$ is not justified.

The polynomial in (5) has a generically nonsquare discriminant in $A$. At the endpoint $s=t$, the discriminant becomes the square

\[
t^2(x-y)^2(t+2xy-x-y+1)^2.
\]

This records a concrete algebraic simplification at the logarithm endpoint, but it does not provide a linear integration order for the interior $s$-integral.

## Compact Henneberg sector

The parent route's remaining sector is

\[
J_p=\int_{X,Y>0}\frac{dX\,dY}{XT}
F(X,Y)\log\left(1+\frac{X^2}{T}\right),
\qquad T=XY+X+Y,
\]

\[
F(X,Y)=\int_0^Xdv\int_0^Yds\ \frac1{v+s+vs}.
\]

Set

\[
x=\frac1{1+X},\qquad
y=\frac1{1+Y},\qquad
y=\frac{1-z}{1-xz}.
\]

Equivalently,

\[
X=\frac{1-x}{x},\qquad
Y=\frac{z(1-x)}{1-z},
\qquad 0<x,z<1.
\]

The outer measure and logarithm become

\[
\frac{dX\,dY}{XT}
=\frac{dx\,dz}{(1-x)(1-z)},
\qquad
1+\frac{X^2}{T}=\frac{1-z+xz}{x}.
\tag{6}
\]

The kernel $F$ has a direct positive path reduction, without invoking a numerical dilogarithm identity. In reciprocal rectangle coordinates,

\[
F=\int_x^1\frac{dk}{k}
\int_y^1\frac{dw}{w(1-kw)}.
\]

Substitute

\[
w=\frac{1-r}{1-xr},\qquad 0<r<z.
\]

Then

\[
F=(1-x)\int_0^z\frac{dr}{1-r}
\int_x^1\frac{dk}{k(1-xr-(1-r)k)}.
\]

The inner Möbius coordinate

\[
\nu=\frac{k}{1-xr-(1-r)k}
\]

satisfies

\[
\frac{d\nu}{\nu}
=\frac{1-xr}{k(1-xr-(1-r)k)}\,dk,
\qquad
\frac{\nu(1)}{\nu(x)}=\frac1{xr}.
\]

Thus

\[
F=(1-x)\int_0^z
\frac{-\log(xr)}{(1-r)(1-xr)}\,dr.
\tag{7}
\]

Combining (6) and (7), and then putting $q=xr$, gives a compact positive ordered-domain representation:

\[
J_p=
\int_{0<q<r<z<1}
\frac{dq\,dr\,dz}
{r(1-r)(1-q)(1-z)}
(-\log q)
\log\frac{r(1-z)+qz}{q}.
\tag{8}
\]

Both logarithms in (8) have explicit rational paths. In particular,

\[
\log\frac{r(1-z)+qz}{q}
=\int_z^1\frac{r-q}{r(1-t)+qt}\,dt.
\]

The sole nonstandard denominator in this expanded positive representation is the bilinear form $r(1-t)+qt$, on the ordered domain $0<q<r<z<t<1$. The triangle reduction below, followed by the logarithmic kernel calculation in the companion route, now handles that denominator.

For comparison, integrating (7) in standard dilogarithm notation gives

\[
F=\operatorname{Li}_2(z)-\operatorname{Li}_2(xz)
+\log(xz)\log\frac{1-z}{1-xz}.
\]

Consequently, another compact form, with $q=xz$, is

\[
J_p=
\int_{0<q<z<1}
\frac{dq\,dz}{(z-q)(1-z)}
\left[
\operatorname{Li}_2(z)-\operatorname{Li}_2(q)
+\log q\log\frac{1-z}{1-q}
\right]
\log\frac{z(1-z+q)}q.
\]

This notation is convenient for hyperlogarithm calculations. Equation (7) is the more direct formal-period certificate for the kernel because it already specifies its rational form and Betti path.

## Evaluation target

There is a direct rational route from (8) to a dilogarithm on a triangle. First write its final logarithm as

\[
\log\frac{r(1-z)+qz}{q}
=(r-q)(1-z)\int_0^1
\frac{d\lambda}{q+\lambda(r-q)(1-z)}.
\]

This cancels the factor $1-z$ in (8). Put $q=rs$ and $z=1-(1-r)u$. The absolute Jacobian is $r(1-r)$, and the domain becomes the unit cube in $r,s,u$. Thus

\[
J_p=\int_{(0,1)^4}
\frac{(1-s)(-\log(rs))\,dr\,ds\,du\,d\lambda}
{(1-rs)(s+\lambda u(1-s)(1-r))}.
\]

For $K=(1-s)(1-r)$, the product of the two rational interval paths satisfies

\[
\int_0^1\int_0^1\frac{du\,d\lambda}{s+K\lambda u}
=\frac{1}{K}\mathcal L_2(K/s).
\]

This is the defining positive logarithm path for $\mathcal L_2$, obtained by a rational interval substitution and reordering; its factor $K$ cancels the displayed $1-s$, leaving $1/(1-r)$. Finally set $a=rs$, $b=r$. The absolute Jacobian is $1/b$, giving

\[
J_p=\int_{0<a<b<1}
\frac{da\,db\,(-\log a)}{b(1-b)(1-a)}
\mathcal L_2\!\left(\frac{(b-a)(1-b)}a\right),
\qquad
\mathcal L_2(z)=-\operatorname{Li}_2(-z).
\tag{9}
\]

There is a finite pentagon reduction of the dilogarithm in (9). For positive $\alpha,\beta,\gamma$ with $\alpha+\beta+\gamma=1$, put

\[
x=\frac{\alpha}{1-\beta},\qquad
y=\frac{\beta}{1-\alpha},\qquad
L=\log\frac{(1-\alpha)(1-\beta)}{\gamma}.
\]

Then

\[
\begin{aligned}
\mathcal L_2(\alpha\beta/\gamma)
={}&\operatorname{Li}_2(x)+\operatorname{Li}_2(y)
-\operatorname{Li}_2(\alpha)-\operatorname{Li}_2(\beta)\\
&-\log(1-\alpha)\log(1-\beta)+\frac12L^2.
\end{aligned}
\tag{10}
\]

For a direct formal-integral proof, differentiate with respect to $\alpha$ while keeping $\beta$ fixed. The derivative of each side, using the defining rational logarithm paths for the dilogarithms, is

\[
\frac{1-\beta}{\alpha\gamma}\,
\log\frac{(1-\alpha)(1-\beta)}{\gamma}.
\]

Both sides vanish at $\alpha=0$. Integrating this common rational-path differential from that algebraic endpoint is a relative Stokes identity; it is not an inference from equality of numerical periods. All arguments $x,y,\alpha,\beta$ are in $(0,1)$.

In (9), take $\alpha=b-a$, $\beta=1-b$, $\gamma=a$, and then $b=B$, $a=B(1-u)$. This gives

\[
J_p=\int_0^1dB\int_0^1du\
\frac{-\log(B(1-u))}
{(1-B)(1-B+Bu)}
\mathcal L_2\!\left(\frac{u(1-B)}{1-u}\right).
\tag{11}
\]

The positive rational path formula

\[
\mathcal L_2\!\left(\frac{u(1-B)}{1-u}\right)
=\int_B^1\frac{dv}{1-v}
\log\frac{1-uv}{1-u}
\]

is immediate by an algebraic substitution in the defining dilogarithm path. Equation (10) also expresses it through the cubical letters $B,u,1-B,1-u,1-Bu$. This is a concrete starting point for a finite $\mathcal M_{0,5}$ bar-word calculation. Such a word calculation has not been completed here.

A sufficient final normal form would be

\[
I_{W_4}=\frac16\int_0^\infty
\frac{\log^5(1+t)}{t^2}\,dt.
\]

The same finite cube subdivision, rational unit extraction and path reversal used in the tetrahedron certificate would then give $5!/6=20$ copies of the defining $\zeta^{\mathfrak m}(5)$ simplex. No equality of the wheel with this proposed one-dimensional form has been established in this note.

In the Henneberg decomposition $I_{W_4}=2J_p+J_r$, the sector route has a direct certificate for $J_r=2\zeta^{\mathfrak m}(5)$. The companion wheel route completes the finite evaluation of (8) to $9\zeta^{\mathfrak m}(5)$.

## Primary computation source

Bogner–Brown, [*Feynman integrals and iterated integrals on moduli spaces of curves of genus zero*, §5.3](https://arxiv.org/html/1408.1862v2), reports a seven-step parametric computation of the same wheel with their moduli-space integration algorithm. It gives the output $20\zeta(5)$ and timings, but the inspected text does not contain the intermediate wheel transcript.

The associated Maple implementation and manual were retrieved from the [author's archived MPL package](https://data.mendeley.com/datasets/f88kw6wzfk/1). The included examples do not supply that missing wheel transcript, and Maple is not installed in the present environment. This is a useful algorithmic reference, not a substitute for the explicit canonical certificate still required.
