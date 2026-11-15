# Transport of the modular simplex through its first block

Status: a finite canonical transport of the actual $G_8$ positive simplex through the first four ordered edge variables. The result is a sum of three convergent rational integrals over a smaller core and fixed squares. It does not yet identify the original amplitude with the previously studied $D_{11}$ positive chain, nor compute its full coaction orbit. The new derivation awaits independent review.

Prepared 2026-11-15 after rereading `ENTRY.md` and `STATUS.md`. The [unchanged $D_{11}$ calculation](modular-framing-route.md) is not rechecked here.

## Main result

For the explicit $G_8$ edge ordering below, deleting the first four edges leaves a twelve-edge core $L$. Let its terminal forest polynomials at vertices $2,3,4$ be

$$
a=\Psi_L,\quad
p_0=\Phi_L^{2|34},\quad q=\Phi_L^{3|24},\quad
r=\Phi_L^{4|23},\quad k_0=\Phi_L^{2|3|4}.
$$

Set

$$
m=q+r,\qquad D_0=ak_0=mp_0+qr.
$$

All these polynomials are positive on the positive core cell. With $\alpha_{16}=1$ and $\Omega_L$ its oriented projective measure, the canonical amplitude is the sum of the three realization periods represented by

$$
\Omega_L\wedge dv\wedge d\eta\;K_j(v,\eta),
\qquad (v,\eta)\in[0,1]^2,
\tag{1}
$$

where

$$
\begin{aligned}
K_p&=\frac{D_0-qr v}{m^2D_0v+(D_0-qr v)^2\eta},\\
K_q&=\frac{q}{m(D_0+q^2v\eta)},\\
K_r&=\frac{r}{m(D_0+r^2v\eta)}.
\end{aligned}
\tag{2}
$$

The equality is obtained from the actual original simplex by a positive rational inversion, three finite sectors and further rational changes of variables. Two unit intervals factor out in each sector. There is no inference from equality of numerical evaluations.

Each term inherits absolute convergence from a positive sector of the original primitive graph integral. The harmless fixed-base corner singularity of $K_p$ at $v=\eta=0$ has the form $1/(c_1v+c_2\eta)$ with positive constants and is integrable. The simultaneous core-boundary behavior is controlled by the original sector transport, rather than by separately discarding a logarithmic regulator.

This exhibits the first precise mismatch with bare denominator reduction. The latter gives, up to sign,

$$
D_2=(r\alpha_3+k)^2,\qquad D_3=rk,\qquad D_4=r(q+r).
\tag{3}
$$

These are rational coefficients or residue denominators within the transported objects. The physical framing also contains moving logarithmic or dilogarithmic paths. Dropping those paths already creates a divergent positive integral at $D_3$.

## Graph and forest data

Use the ordered graph from Brown–Schnetz, [1006.4064v5](https://arxiv.org/abs/1006.4064v5):

$$
34,14,13,12,27,25,58,78,89,59,49,47,35,36,67,69.
\tag{4}
$$

The first three edges form the triangle on vertices $1,3,4$. Write their parameters as $x=\alpha_1,y=\alpha_2,z=\alpha_3$. Fix the projective gauge on the unchanged edge $\alpha_{16}=1$.

Let $K$ be the graph remaining after deletion of the triangle, and define

$$
a=\Psi_K,\quad p=\Phi_K^{1|34},\quad
q=\Phi_K^{3|14},\quad r=\Phi_K^{4|13},\quad k=\Phi_K^{1|3|4}.
$$

The core is connected. Enumeration of its spanning forests gives the following counts of distinct squarefree complement monomials:

| Polynomial | Degree | Number of monomials |
| --- | --- | --- |
| $a$ | 5 | 285 |
| $p$ | 6 | 430 |
| $q$ | 6 | 180 |
| $r$ | 6 | 174 |
| $k$ | 7 | 644 |

All coefficients are one. The exact monomial lists are retained in [modular-simplex.json](modular-simplex.json), so the calculation is instantiated on the named graph, not only on unspecified parameters.

Classifying spanning trees by their intersection with the triangle gives

$$
\Psi_{G_8}
=axyz+(p+q)xy+(p+r)xz+(q+r)yz+k(x+y+z).
\tag{5}
$$

The three-terminal determinant identity is

$$
ak=pq+pr+qr.
\tag{6}
$$

The script verifies (5) against a direct enumeration of all 3785 spanning trees of $G_8$, and (6) by exact sparse polynomial multiplication. The monomial positivity and the nonzero counts prove positivity on the whole positive core cell.

## First two variables: the actual logarithmic path

For fixed $z$ and core variables, write

$$
\Psi=Axy+Bx+Cy+D,
$$

where

$$
A=az+p+q,\quad B=(p+r)z+k,\quad
C=(q+r)z+k,\quad D=kz.
$$

Using (6),

$$
BC-AD=(rz+k)^2=:S^2>0.
\tag{7}
$$

The rational coordinate

$$
\xi=\frac{Cy+D}{x(Ay+B)+Cy+D}
$$

sends $x\in(0,\infty)$ to a reversed unit interval and gives

$$
\frac{dx}{\Psi^2}\longmapsto
\frac{d\xi}{(Ay+B)(Cy+D)}.
$$

After removing this unit factor, set

$$
w=\frac{C(Ay+B)}{A(Cy+D)},\qquad
R=\frac{BC}{AD}=1+\frac{S^2}{AD}>1.
$$

As $y$ runs from $0$ to infinity, $w$ runs from $R$ to 1, and

$$
\frac{dy}{(Ay+B)(Cy+D)}
\longmapsto\frac{dw}{S^2w}.
\tag{8}
$$

Thus the true second-step fibre is $H^1(\mathbb G_m,\{1,R\})$ with its positive interval, not a unit. At the scalar level,

$$
\int_0^\infty\!\int_0^\infty\frac{dx\,dy}{\Psi^2}
=\frac{\log(BC/(AD))}{BC-AD}
=\frac{\log(1+S^2/(AD))}{S^2}.
\tag{9}
$$

The residue used in the bare denominator reduction instead evaluates at the pole $y=-B/A<0$ and produces $1/S^2$. Its dual Betti operation is a tube around a negative pole. Equations (8)–(9) expose the first explicit difference between that operation and positive-simplex pushforward. Near $S=0$ with $AD\ne0$, the actual logarithm cancels the apparent pole; the bare coefficient does not retain this cancellation.

At all remaining parameters equal to one, $(A,B,C,D,S)=(895,1248,998,644,818)$, with $BC-AD=818^2$. This specialization is only a compact check on the instantiated coefficients; the certificate is the exact polynomial identity (7).

## Three variables: finite positive sector transport

The first triangle permits an efficient complete treatment of $x,y,z$. Apply the positive birational inversion

$$
x=X^{-1},\qquad y=Y^{-1},\qquad z=Z^{-1}.
$$

The factor $(XYZ)^{-2}$ in the Jacobian cancels the denominator factor in $\Psi^2$. The transformed triangle form is

$$
\frac{dX\,dY\,dZ}{
\big[k(XY+XZ+YZ)+(q+r)X+(p+r)Y+(p+q)Z+a\big]^2}.
\tag{10}
$$

By (6), the denominator inside the square is

$$
k\bigl[(X+p/k)(Y+q/k)
+(X+p/k)(Z+r/k)+(Y+q/k)(Z+r/k)\bigr].
$$

This is exactly the algebraic form of the [previous Henneberg sector certificate](henneberg-route.md), with its coefficient $A$ replaced by $k$ and its constant $C$ replaced by $a$. Only positivity and (6) are used, so the different graph interpretation of the forest polynomials poses no problem.

For clarity, in the $p$-sector put $U=X+p/k$, $V=Y+q/k$, $W=Z+r/k$, impose $U/(p/k)\leq V/(q/k),W/(r/k)$, and set

$$
s=V/U,\quad t=W/U,\quad \lambda=q/p,
$$

$$
\xi=\frac{p}{kU},\qquad
\eta=\frac{\lambda+(\lambda+1)t}{(1+t)s+t},\qquad
w=\frac{(\lambda+1)(1+t)}{\lambda+(\lambda+1)t}.
$$

These rational coordinates give two unit intervals and

$$
\frac{dX\,dY\,dZ}{\Psi_{\rm transformed}^2}
\longmapsto
\frac{1}{kp}\,d\xi\,d\eta\,\frac{dw}{w},
\qquad
1<w<R_p=1+\frac{p^2}{ak}.
\tag{11}
$$

Cyclic permutation gives the other two positive sectors. Their internal boundaries carry opposite induced orientations. All maps are rational over $\mathbb Q$, and common resolution plus the specified global-form framing gives the same realization-period relations as in [product-route.md](product-route.md). The target chains inherit compactifications from the original Brown simplex. Therefore

$$
I_{G_8}^{\mathfrak m}=J_p^{\mathfrak m}+J_q^{\mathfrak m}+J_r^{\mathfrak m},
\tag{12}
$$

where $J_u$ is framed by

$$
\frac{\Omega_K}{ku}\wedge\frac{dw}{w},
\qquad 1\leq w\leq1+\frac{u^2}{ak}.
$$

Each is a convergent positive sector period. They are generalized realization periods; their individual membership in Brown's fixed-simplex graph-period space or in $V$ is not asserted. Their sum is the original canonical amplitude.

The bare denominator rule gives $D_3=rk$, since $D_2=(rz+k)^2$. Hence its rational differential is exactly the coefficient of the $r$-sector in (12) after suppressing the moving Kummer interval. The other two sectors and the interval are genuine physical framing data.

## Fourth variable and fixed square

In $K$, vertex 1 is a leaf, attached by the fourth edge $12$. Write $t=\alpha_4$ and remove that leaf to obtain $L$. Forest classification gives

$$
p=at+p_0,\qquad k=mt+k_0,\qquad m=q+r,
\tag{13}
$$

with $a,q,r$ independent of $t$, and

$$
ak_0=mp_0+qr=D_0.
$$

At all other core variables equal to one, the exact values are

$$
(a,p_0,q,r,k_0)=(285,145,180,174,290).
$$

Use the same rational coordinate in all three sectors:

$$
v=\frac{k_0}{k_0+mt},\qquad
t=\frac{k_0(1-v)}{mv},\qquad0<v<1.
$$

The $q$- and $r$-sector forms become, for $u=q,r$,

$$
\frac{\Omega_L}{um}\wedge\frac{dv}{v}\wedge\frac{dw}{w},
\qquad1<w<1+\frac{u^2}{D_0}v.
\tag{14}
$$

The moving interval collapses at $v=0$, the image of $\alpha_4=\infty$. In particular its scalar fibre period is

$$
-\frac{\operatorname{Li}_2(-u^2/D_0)}{um}.
$$

This notation records the explicit iterated integral (14); it is not an identification with an unknown constant graph evaluation. The rational substitution $w=1+(u^2/D_0)v\eta$ maps it to a fixed square and gives $K_q,K_r$ in (2), including the boundary cancellation.

In the $p$-sector, one has

$$
p=\frac{D_0-qr v}{mv},\qquad
\frac{dt}{kp}\longmapsto\frac{dv}{D_0-qr v},
$$

and the logarithmic endpoint is

$$
R_p(v)=\frac{(D_0+q^2v)(D_0+r^2v)}{m^2D_0v}
=1+\frac{(D_0-qr v)^2}{m^2D_0v}>1.
\tag{15}
$$

The rational substitution $w=1+(R_p(v)-1)\eta$ gives $K_p$ in (2). Its denominator is positive on the square interior, and $D_0-qr v\geq mp_0>0$. This proves the fixed-square description (1) for the actual first-four-edge pushforward.

## Boundary obstruction to the naive denominator chain

For a fixed positive point of the remaining core, the bare $D_3$ coefficient has

$$
\frac{1}{rk}=\frac{1}{r(mt+k_0)}
\sim\frac{1}{rm}\frac1t,
\qquad t\to\infty.
$$

Thus its positive $t$-integral diverges logarithmically. The actual $r$-sector instead has

$$
\frac{1}{rk}\log\!\left(1+\frac{r^2}{ak}\right)
\sim\frac{r}{am^2t^2},
$$

which is integrable. In the fixed-square model this cancellation is automatic: $K_r$ is regular at $v=0$. It is exactly the collapsing interval in (14) that the bare denominator has discarded.

Applying the published generic denominator rule to $D_3=r(mt+k_0)$ yields $D_4=\pm rm$. This is also the rational coefficient outside the relative dilogarithm in (14). A positive integral of that coefficient alone is not the transported canonical amplitude. The argument is an explicit boundary calculation; it does not depend on a numerical period comparison or an all-loop nonmembership claim.

## Computation and next step

[modular_simplex.py](modular_simplex.py) enumerates the exact forests and original spanning trees, verifies (5)–(7), the partial inversion, the two-variable rational Jacobians, the leaf identities, and the fourth-variable fixed-square formulas. It writes [modular-simplex.json](modular-simplex.json). Run `uv run research/phi4-motivic-coaction/work/modular_simplex.py`. All recorded rational residuals are identically zero.

The useful next step is now narrower than transporting an unspecified fifteen-dimensional simplex: continue from the three explicit fixed-square models over the twelve-edge core $L$, retaining their square boundaries and their collapse along core divisors. The denominator-reduction chain to $D_{11}$ tracks the bare $r$-branch coefficient; a full canonical comparison must carry its dilogarithmic framing and the other two sectors, or prove framed relations combining them. The first four-edge calculation supplies that input but does not perform the remaining seven reductions.
