# Four-spoke wheel sector

## Result

The central Henneberg sector of the canonical four-spoke wheel has the finite rational-period evaluation

\[
\boxed{J_{K,r}^{\mathfrak m}=2\zeta^{\mathfrak m}(5).}
\]

The proof below identifies its rational form and chain with four convergent iterated-integral words, then reduces them by rational path reversal and two explicit cubical identities. No numerical period injectivity, infinite series, divergent term, or regularized endpoint is used. As with the other new arguments in this exploration, the recorded derivation awaits later review.

The two other sectors are equal by symmetry and are handled in a companion calculation:

\[
I_{W_4}^{\mathfrak m}=2J_{K,p}^{\mathfrak m}
+2\zeta^{\mathfrak m}(5).
\]

The completed [companion route](wheel-four-route.md) gives $J_{K,p}^{\mathfrak m}=9\zeta^{\mathfrak m}(5)$ and hence the canonical wheel value $20\zeta^{\mathfrak m}(5)$. That route reduces the rim sector to $8\zeta^{\mathfrak m}(5)+A^{\mathfrak m}$; the final section below provides the exact identity $A^{\mathfrak m}=\zeta^{\mathfrak m}(5)$. This note retains the central-sector and weight-five word calculations.

## Rectangular core kernel

Use the tetrahedron core and parameters in [henneberg-route.md](henneberg-route.md), with projective gauge $k=1$. Set

\[
B=v+s+vs,\qquad
X=\frac pr=v+\frac Bw,\qquad
Y=\frac qr=s+\frac Bu,\qquad
T=XY+X+Y.
\]

The inverse is

\[
u=\frac{B}{Y-s},\qquad
w=\frac{B}{X-v},
\]

and the positive core domain becomes

\[
X,Y>0,\qquad 0<v<X,\qquad 0<s<Y.
\]

The forest polynomials transform as

\[
r=\frac{B^2}{(X-v)(Y-s)},\qquad
A=\frac{BT}{(X-v)(Y-s)},\qquad
C=rB.
\]

Here $C$ denotes the three-forest polynomial; a different integration coordinate will be introduced later. Holding $v,s$ fixed, the absolute Jacobian gives

\[
\frac{du\,dw}{Ar}=\frac{dX\,dY}{BT},
\qquad
\frac{r^2}{AC}=\frac1T.
\]

Consequently the central sector is

\[
J_r=\int_{X,Y>0}\frac{dX\,dY}{T}
\log\left(1+\frac1T\right)F(X,Y),
\tag{1}
\]

where the rectangle kernel is the convergent rational integral

\[
F(X,Y)=\int_0^X\int_0^Y\frac{dv\,ds}{v+s+vs}.
\tag{2}
\]

The logarithm in (1) remains the path $\int_1^{1+1/T}d\xi/\xi$ from the Henneberg framed construction.

For the other two sectors, the same map gives

\[
J_p=\int_{X,Y>0}\frac{dX\,dY}{XT}
\log\left(1+\frac{X^2}{T}\right)F(X,Y),
\]

and $J_q$ is obtained by interchanging $X,Y$. Since $F(X,Y)=F(Y,X)$, their framed periods are equal.

## Rational ordered-simplex map

Introduce four reciprocal coordinates

\[
p_0=\frac1{1+X},\quad q_0=\frac1{1+Y},\quad
a_0=\frac1{1+v},\quad b_0=\frac1{1+s}.
\]

Their domain is

\[
0<p_0<a_0<1,\qquad 0<q_0<b_0<1.
\]

The rational form underlying (1)–(2) becomes

\[
\frac{dp_0\,dq_0\,da_0\,db_0}
{p_0q_0a_0b_0(1-p_0q_0)(1-a_0b_0)}
\log\frac1{1-p_0q_0}.
\]

Now set

\[
U=p_0q_0,\qquad R=a_0b_0,\qquad
D=a_0,\qquad C=R\frac{p_0}{a_0}.
\]

The inverse is explicitly rational:

\[
a_0=D,\qquad b_0=\frac RD,\qquad
p_0=\frac{DC}{R},\qquad
q_0=\frac{RU}{DC}.
\tag{3}
\]

The inequalities are precisely

\[
0<U<C<R<D<1.
\]

For example, $p_0<a_0$ is equivalent to $C<R$, $q_0<b_0$ to $U<C$, and $b_0<1$ to $R<D$. The logarithmic Jacobian is unimodular:

\[
\frac{dp_0\,dq_0\,da_0\,db_0}{p_0q_0a_0b_0}
=\frac{dU\,dC\,dR\,dD}{UCRD}
\]

with positive orientation under (3).

Finally, write the logarithm as its rational path

\[
\log\frac1{1-U}=\int_0^U\frac{da}{1-a}.
\]

The complete five-dimensional chain is now a standard ordered simplex:

\[
\boxed{
J_r^{\mathfrak m}
=\left[
\int_{0<a<U<C<R<D<1}
\frac{da}{1-a}
\frac{dU}{U(1-U)}
\frac{dC}{C}
\frac{dR}{R(1-R)}
\frac{dD}{D}
\right]^{\mathfrak m}.}
\tag{4}
\]

Square brackets in (4) mean the realization period of the displayed rational form and chain, not selection of a motivic lift by its numerical value.

## Four convergent words

Write $\omega_0=dt/t$ and $\omega_1=dt/(1-t)$, and list words in ascending integration-variable order. Since

\[
\frac{dt}{t(1-t)}=\omega_0+\omega_1,
\]

equation (4) expands into

\[
J_r^{\mathfrak m}
=I^{\mathfrak m}(10000)
+I^{\mathfrak m}(10010)
+I^{\mathfrak m}(11000)
+I^{\mathfrak m}(11010).
\]

In the usual decreasing-summation index convention this is

\[
J_r^{\mathfrak m}
=\zeta^{\mathfrak m}(5)
+\zeta^{\mathfrak m}(2,3)
+\zeta^{\mathfrak m}(4,1)
+\zeta^{\mathfrak m}(2,2,1).
\tag{5}
\]

All four words begin with $1$ and end with $0$, so all integrals converge individually. Rational path reversal $t_i\mapsto1-t_{n+1-i}$ reverses a word and interchanges $0,1$. In particular,

\[
\zeta^{\mathfrak m}(2,1)=\zeta^{\mathfrak m}(3),\qquad
\zeta^{\mathfrak m}(2,2,1)=\zeta^{\mathfrak m}(3,2),\qquad
\zeta^{\mathfrak m}(2,1,2)=\zeta^{\mathfrak m}(2,3).
\tag{6}
\]

## Finite cubical reduction

Only two convergent stuffle relations are needed. They are consequences of the explicit rational identities below on unit cubes, so the use of stuffle here does not rely on rearranging infinite series.

For a tuple $(n_1,\ldots,n_d)$ of weight $N$, the rational cubical change from its ordered iterated integral gives the integrand

\[
f_{n_1,\ldots,n_d}
=\frac{\prod_{j<d}P_j}{\prod_{j\leq d}(1-P_j)},
\qquad
P_j=x_1\cdots x_{n_1+\cdots+n_j}
\]

on $[0,1]^N$. Block permutations are rational maps preserving the cube and its orientation after the associated form sign is taken into account.

First, the identity

\[
\frac1{(1-A)(1-B)}
=\frac{A}{(1-A)(1-AB)}
+\frac{B}{(1-B)(1-AB)}
+\frac1{1-AB}
\tag{7}
\]

with $A=x_1x_2$ and $B=x_3x_4x_5$ gives

\[
P:=\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(3)
=\zeta^{\mathfrak m}(2,3)
+\zeta^{\mathfrak m}(3,2)
+\zeta^{\mathfrak m}(5).
\tag{8}
\]

Second, use $A=x_1x_2$, $B=x_3x_4$, $C=x_5$ in the rational identity

\[
\begin{aligned}
\frac{B}{(1-A)(1-B)(1-BC)}
={}&
\frac{A^2B}{(1-A)(1-AB)(1-ABC)}
+\frac{B^2A}{(1-B)(1-AB)(1-ABC)}\\
&+\frac{B^2C}{(1-B)(1-BC)(1-ABC)}
+\frac{AB}{(1-AB)(1-ABC)}
+\frac{B}{(1-B)(1-ABC)}.
\end{aligned}
\tag{9}
\]

The five right-hand terms are the cubical integrands for $(2,2,1)$ in block orders $(A,B,C)$ and $(B,A,C)$, then $(2,1,2)$, $(4,1)$, and $(2,3)$. Therefore

\[
\begin{aligned}
\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(2,1)
={}&2\zeta^{\mathfrak m}(2,2,1)
+\zeta^{\mathfrak m}(2,1,2)\\
&+\zeta^{\mathfrak m}(4,1)
+\zeta^{\mathfrak m}(2,3).
\end{aligned}
\]

Using only the path reversals (6), this becomes

\[
P=
2\zeta^{\mathfrak m}(3,2)
+2\zeta^{\mathfrak m}(2,3)
+\zeta^{\mathfrak m}(4,1).
\tag{10}
\]

Equations (8) and (10) imply

\[
\zeta^{\mathfrak m}(4,1)
=2\zeta^{\mathfrak m}(5)-P.
\]

Substituting in (5), with (6) and (8), proves

\[
J_r^{\mathfrak m}=P+\zeta^{\mathfrak m}(4,1)
=2\zeta^{\mathfrak m}(5).
\]

Every term of (7) and (9) is a positive, individually convergent cubical integral in the stated use. Thus neither relation calls for a subtraction of divergent periods.

## Auxiliary final word reduction

The companion $p$-sector calculation uses

\[
A=\int_0^1\frac{dx}{x}\,L_x
\int_0^x\frac{dy}{y}\,L_y^2,
\qquad L_t=-\log(1-t)=\int_0^t\frac{da}{1-a}.
\tag{11}
\]

Keep every logarithm as its specified rational path. The square gives

\[
L_y^2=2\int_{0<b<c<y}\frac{db\,dc}{(1-b)(1-c)}.
\]

There is a fixed chain $b<c<y<x$ with letters $1100$, and the additional variable $a$ lies anywhere in $0<a<x$. Subdivide into its four possible positions in that chain. The first three yield the word $11100$ and the last yields $11010$, with the common factor $2$. Therefore

\[
A^{\mathfrak m}
=6I^{\mathfrak m}(11100)+2I^{\mathfrak m}(11010)
=6\zeta^{\mathfrak m}(4,1)+2\zeta^{\mathfrak m}(3,2),
\tag{12}
\]

where the last equality is the rational path reversal already used above.

The ordinary shuffle of the ascending words $10$ and $100$ has the exact multiplicities

\[
10\mathbin{\shuffle}100
=6(11000)+3(10100)+(10010).
\]

Thus the same product $P=\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(3)$ has the finite shuffle expansion

\[
P=
6\zeta^{\mathfrak m}(4,1)
+3\zeta^{\mathfrak m}(3,2)
+\zeta^{\mathfrak m}(2,3).
\tag{13}
\]

Subtracting the explicit cubical relation (8) from (13) gives

\[
6\zeta^{\mathfrak m}(4,1)
+2\zeta^{\mathfrak m}(3,2)
=\zeta^{\mathfrak m}(5).
\]

Combining with (12) proves

\[
\boxed{A^{\mathfrak m}=\zeta^{\mathfrak m}(5).}
\]

This step uses only a four-cell subdivision, the ten-cell shuffle product, the rational path reversals, and the cubical identity (7). Every word remains convergent. Consequently, a framed identity $J_{K,p}^{\mathfrak m}=8\zeta^{\mathfrak m}(5)+A^{\mathfrak m}$ immediately yields $J_{K,p}^{\mathfrak m}=9\zeta^{\mathfrak m}(5)$ and then $I_{W_4}^{\mathfrak m}=20\zeta^{\mathfrak m}(5)$.

## Canonical scope

The starting object is the framed Henneberg sector defined in [henneberg-route.md](henneberg-route.md). Its passage to (4) uses rational invertible substitutions, a specified logarithm path, and exact rational-form identities. The subsequent reduction uses rational path reversal, cubical changes of variables, coordinate permutations, and linearity. These are relations of framed realization periods under the framework recorded in [canonical-lift-source.md](canonical-lift-source.md).

The calculation proves a statement about this particular framed generalized period. It does not assert that every Henneberg sector lies in the target amplitude span or carries a separately factored $C_{0,0}$ action. The full wheel evaluation and its canonical coaction are addressed in the companion route.

For a general motivic treatment of the same cubical method, see Soudères, [*Motivic double shuffle*, §§1.3 and 4](https://arxiv.org/abs/0808.0248v3). The two identities required here have been displayed explicitly, so no general double-shuffle conjecture is being invoked.

## Reproduction

Run:

~~~sh
uv run --no-project --with sympy python research/phi4-motivic-coaction/work/wheel-four-certificate.py
~~~

The script verifies the core transformation, logarithmic endpoint, ordered-chain Jacobian, both rational cubical identities, path-reversal word identities, the exact shuffle multiplicities, the auxiliary ordered-chain decomposition, and both finite final linear combinations. It writes [wheel-four-certificate.json](wheel-four-certificate.json). Its scope is those exact algebraic checks; the framed interpretation is the geometric argument above.
