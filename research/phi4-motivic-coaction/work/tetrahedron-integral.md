# Tetrahedron integral certificate

## Result and status

There is an explicit finite reduction of the canonical tetrahedron integral to the standard iterated integral for $6\zeta(3)$. Its ingredients are rational algebraic maps, extraction of unit interval factors, integration over the same algebraic chain in a different order, and finite shuffle decompositions. Logarithms below are notation for integrals of $dz/z$ over specified positive paths; no numerical period identity or infinite series is used to identify the final motivic period.

This provides a proposed formal-period certificate for

\[
I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)
\]

in Brown's realization category. The explicit calculation is complete below. Its canonical interpretation uses the usual functoriality, product, and chain-linearity relations for relative-cohomology periods, as detailed in the last section, and remains subject to the research task's later review. The main certificate needs no integration by parts or regularized endpoint. The [symbolic certificate](tetrahedron-certificate.py) checks the rational identities and Jacobian, not that categorical interpretation.

## Kirchhoff polynomial

Label the vertices $0,1,2,3$ and edges by

\[
a=(2,3),\quad b=(1,3),\quad c=(1,2),\quad
x=(0,3),\quad y=(0,1),\quad z=(0,2).
\]

Direct spanning-tree complementation gives

\[
\Psi=
abc+ab(y+z)+ac(x+y)+bc(x+z)
+(a+b+c)(xy+xz+yz).
\]

The polynomial has sixteen monomials, one for each spanning tree. Use the positive projective chart $c=1$. With the orientation chosen so the period is positive,

\[
I=\int_{a,b,x,y,z>0}\frac{da\,db\,dx\,dy\,dz}{\Psi(a,b,1,x,y,z)^2}.
\]

This is a projective coordinate choice on the original simplex, with its boundary understood in the same resolved relative pair as Brown's canonical amplitude.

## First rational integration

Set

\[
Q=xy+xz+yz,\quad U=1+y+z,\quad V=x+y+Q,\quad
W=x+z+Q,\quad Z=Q.
\]

Then

\[
\Psi=a(Ub+V)+(Wb+Z).
\]

For the $a$-integral use the rational substitution

\[
\tau=\frac{a(Ub+V)}{Wb+Z},\qquad
\frac{da}{\Psi^2}
=\frac{d\tau}{(Ub+V)(Wb+Z)(1+\tau)^2}.
\]

The domain becomes the product of $\tau>0$ with the remaining positive domain. Setting $r=\tau/(1+\tau)$ changes $d\tau/(1+\tau)^2$ to $dr$ on $0<r<1$. This is the unit relative period of $(\mathbb A^1,\{0,1\})$. Extracting that product factor gives

\[
I=\int_{b,x,y,z>0}
\frac{db\,dx\,dy\,dz}{(Ub+V)(Wb+Z)}.
\]

Define

\[
\rho=x(1+y+z)+yz=x+Q.
\]

An exact polynomial identity is

\[
VW-UZ=\rho^2.
\]

The rational substitution $b=Vv/[U(1-v)]$ sends $0<b<\infty$ to $0<v<1$ and gives

\[
\frac{db}{(Ub+V)(Wb+Z)}
=\frac{dv}{UZ+\rho^2v}.
\]

Thus the integration can be denoted by a positive logarithm path:

\[
I=\int_{x,y,z>0}
\frac{dx\,dy\,dz}{\rho^2}
\log\frac{VW}{UZ}.
\tag{1}
\]

Here $\log(VW/UZ)$ means the rational period $\int_{UZ}^{VW}d\xi/\xi$, with both endpoints positive. In particular, (1) has not replaced a motivic graph amplitude by an independently chosen numerical logarithm.

## Rational domain transformation

Put

\[
y=su,\qquad z=s(1-u),\qquad
\rho=sq,\qquad p=u(1-u).
\]

Equivalently,

\[
x=\frac{s(q-sp)}{1+s}.
\]

The original positive domain is carried bijectively, on its interior, to

\[
0<u<1,\qquad s>0,\qquad q>sp.
\]

The absolute Jacobian is $s^2/(1+s)$, and

\[
V=s(q+u),\quad W=s(q+1-u),\quad
UZ=s^2(q+p).
\]

Consequently,

\[
I=\int_0^1du\int_0^\infty\frac{ds}{1+s}
\int_{sp}^{\infty}\frac{dq}{q^2}
\log\frac{(q+u)(q+1-u)}{q+p}.
\]

The same domain can be written $q>0$ and $0<s<q/p$. The logarithm is independent of $s$, and the rational $ds/(1+s)$ integral therefore gives

\[
I=\int_0^1du\int_0^\infty\frac{dq}{q^2}
\log\left(1+\frac qp\right)
\log\frac{(q+u)(q+1-u)}{q+p}.
\]

Finally set $q=pt$:

\[
I=\int_0^\infty\frac{\log(1+t)}{t^2}\,F(t)\,dt,
\tag{2}
\]

where

\[
F(t)=\int_0^1\frac{du}{u(1-u)}
\log R_u(t),\qquad
R_u(t)=\frac{(1+ut)(1+(1-u)t)}{1+t}.
\tag{3}
\]

All transformations to this point are rational on the interiors. Exchanging the order of $s$ and $q$ describes the same relative chain, with the algebraic inequality $sp<q$; it does not introduce an analytically defined replacement domain.

## Rational logarithm path and shuffle

The identity $F(t)=\log^2(1+t)$ admits a direct path-integral proof. For fixed $0<u<1$,

\[
R_u(s)=1+\frac{u(1-u)s^2}{1+s}
\]

is increasing on $s\geq0$ and $R_u(0)=1$. Pull back the positive logarithm path by the rational map $s\mapsto R_u(s)$:

\[
\log R_u(t)=\int_0^t\frac{R_u'(s)}{R_u(s)}\,ds.
\]

The required rational identity is

\[
\frac1{u(1-u)}\frac{R_u'(s)}{R_u(s)}
=\frac{s}{1+s}
\left(\frac1{1+us}+\frac1{1+(1-u)s}\right).
\tag{4}
\]

Substitute this into (3). The involution $u\mapsto1-u$ identifies the two summands. Next use $v=us$ to get

\[
F(t)
=2\int_0^t\frac{s\,ds}{1+s}
\int_0^1\frac{du}{1+us}
=2\int_{0<v<s<t}\frac{dv\,ds}{(1+v)(1+s)}.
\]

Decomposing the square $0<v,s<t$ into its two ordered triangles proves

\[
F(t)=
\left(\int_0^t\frac{dv}{1+v}\right)^2
=\log^2(1+t).
\tag{5}
\]

Equations (4)–(5) are a finite rational pullback and shuffle calculation. In particular, the proof does not infer a motivic identity from the numerical differential equation $F'(t)=2\log(1+t)/(1+t)$ and its initial value.

For comparison, that differential equation also has an explicit logarithmic primitive. After the symmetry step, its $u$-integrand is the $u$-derivative of

\[
B(u,t)=\frac2t\log(1+ut)
+\frac{2}{t(1+t)}\log(1+t-tu).
\]

The endpoint difference is $B(1,t)-B(0,t)=2\log(1+t)/(1+t)$. This supplies a secondary relative-Stokes certificate, but the all-rational path argument above is sufficient.

## Final iterated integral

Equations (2) and (5) give

\[
I=\int_0^\infty\frac{\log^3(1+t)}{t^2}\,dt.
\]

Expand the cube into its six shuffle simplices:

\[
I=6\int_{0<s_1<s_2<s_3<t<\infty}
\frac{dt}{t^2}
\frac{ds_1}{1+s_1}
\frac{ds_2}{1+s_2}
\frac{ds_3}{1+s_3}.
\]

The rational substitution $t=s_3/(1-w)$ has $0<w<1$ and $dt/t^2=dw/s_3$. The domain is a product in $w$, so its unit interval factor can be extracted:

\[
I=6\int_{0<s_1<s_2<s_3<\infty}
\frac{ds_1}{1+s_1}
\frac{ds_2}{1+s_2}
\frac{ds_3}{s_3(1+s_3)}.
\]

Next put $z_i=s_i/(1+s_i)$:

\[
I=6\int_{0<z_1<z_2<z_3<1}
\frac{dz_1}{1-z_1}
\frac{dz_2}{1-z_2}
\frac{dz_3}{z_3}.
\]

Finally reverse the path by the rational substitution

\[
v=1-z_3,\qquad r=1-z_2,\qquad s=1-z_1.
\]

It sends the ordered simplex to $0<v<r<s<1$ and gives

\[
I=
6\int_{0<v<r<s<1}
\frac{dv}{1-v}\frac{dr}{r}\frac{ds}{s}.
\tag{6}
\]

The right-hand side is six times the standard convergent iterated integral defining the canonical realization-category period $\zeta^{\mathfrak m}(3)$.

## Canonical interpretation

The proposed motivic certificate consists of the same operations on framed relative periods:

* Rational substitutions pull back the de Rham form and transport the specified Betti chain. Changes of projective chart and resolution are interpreted on a common algebraic refinement of the relative pair.
* The first $a$-integration extracts the unit interval relative period after two explicit rational substitutions.
* Every logarithm in the derivation is an abbreviation for a rational $d\xi/\xi$ integral over the displayed positive path. Products mean product chains. No logarithm or multiple-zeta lift is selected by its numerical value.
* The $s,q$ domain reordering and each shuffle step are finite decompositions of the same algebraic relative chains.
* The final $t$-integration extracts another unit interval factor after the rational map $t=s_3/(1-w)$. It needs no endpoint limiting argument.
* The final chain and rational form in (6) are the defining framed iterated integral for $\zeta^{\mathfrak m}(3)$.

Functoriality, linearity, and products of framed periods are valid in the category of realizations. Applying them on common resolved pairs for the explicit rational maps and chains gives $I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)$ directly. The unit interval factors have realization $\mathbb Q(0)$ with motivic period $1$, so extracting them is also an identity of framed periods. This passage does not assume injectivity of the numerical period map.

The original positive integral converges because $K_4$ is primitive logarithmic. All displayed positive rational path integrals and intermediate complete logarithms are nonnegative; their changes of order are also justified analytically by this positivity. Individual expressions obtained by splitting logarithms are only used for the optional primitive $B$, not for the main certificate.

## Reproduction

Run:

~~~sh
uv run --with sympy python research/phi4-motivic-coaction/work/tetrahedron-certificate.py
~~~

The script checks the sixteen spanning trees, the polynomial factorization, the exact interval pullback, the Jacobian and transformed ratio, and the rational identity (4). It writes [tetrahedron-certificate.json](tetrahedron-certificate.json). These checks concern the algebraic computation; the realization-category passage is the explicit argument in this note.
