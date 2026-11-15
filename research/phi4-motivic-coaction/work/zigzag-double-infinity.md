# Double append infinity

## Result and scope

For the actual double retained Dirichlet kernel, the infinity part of the lifted base homotopy has zero added boundary contribution. The calculation covers comparable and incomparable rates of the two outer points, the moving diagonal at common infinity, and the cylinder transition $\lambda\sim |w|^{-1}$.

The result concerns

\[
\Omega_a(w,q;z,\zeta)\wedge
\Omega_b(z,\zeta;Z,\Xi)\,H
\]

and its differential, with $q=\bar w$, $\zeta=\bar z$, $w,z$ in the upper half-plane, and the final point $Z$ fixed in the upper half-plane, $\Xi=\bar Z$. Here

\[
\Omega_a(w,q;z,\zeta)
=\frac{\kappa_D(w,q;z,\zeta)}
{(w-a)(q-a)}\,dw\wedge dq,
\]

\[
\kappa_D(w,q;z,\zeta)
=\log\frac{(w-\zeta)(q-z)}{(w-z)(q-\zeta)},
\qquad a,b\in\{0,1\}.
\]

The primitive $H(\beta,\lambda,w,q)$ is the actual finite base-cylinder tail from [zigzag-first-append.md](zigzag-first-append.md), not an arbitrary fiberwise representative.

This is a new recorded boundary calculation awaiting review. It supplies the infinity charts for the second append. Finite anchor/real-axis charts and the moving central residue must still be assembled with the companion calculations before asserting the complete second-append comparison.

## Exact common-scale kernel

Use the positive algebraic radial covers

\[
w=\frac{u}{r},\qquad q=\frac1{ru},
\qquad
z=\frac{v}{s},\qquad \zeta=\frac1{sv},
\]

where $r,s>0$ and $u,v$ lie on the upper unit semicircle. The rational area factors are

\[
\frac{dw\wedge dq}{(w-a)(q-a)}
=\frac{2\,dr/r\wedge du/u}{M_a(r,u)},
\qquad
M_a(r,u)=(1-ar/u)(1-aru),
\]

and the identical expression with $(s,v,b)$ for the second point. These $M$ factors are units at common infinity.

In the chart $r=s\tau$, put

\[
A=(u-\tau v)(u^{-1}-\tau/v),
\]

\[
N=(u-\tau/v)(u^{-1}-\tau v),
\qquad
C=(v-v^{-1})(u^{-1}-u).
\]

Then the first Dirichlet path has the exact form

\[
N-A=\tau C,\qquad
\kappa_1=\log(N/A)
=\tau C\int_0^1\frac{dt}{A+t\tau C}.
\tag{1}
\]

Its dependence on the common scale $s$ has cancelled completely. On the real chain,
$A=|u-\tau v|^2$ and $N=|u-\tau\bar v|^2$, so the entire logarithm is retained as one positive path.

For the second kernel, define

\[
C_Z(v)=(Z-\Xi)(v^{-1}-v),
\]

\[
B_Z(s,v)=(1-sZ/v)(1-s\Xi v).
\]

Since $Z$ is fixed,

\[
\boxed{
\kappa_2=sC_Z(v)
\int_0^1\frac{dt'}{B_Z(s,v)+t'sC_Z(v)}.}
\tag{2}
\]

The denominator is a unit at $s=0$. This explicit common-scale factor is the essential cancellation. Replacing either Dirichlet path by its separate full-plane logarithms would conceal it.

## Comparable and separated scale

The rational four-form before its two logarithms is, up to the fixed orientation,

\[
\frac4{M_aM_b}
\frac{dr}{r}\wedge\frac{du}{u}
\wedge\frac{ds}{s}\wedge\frac{dv}{v}.
\]

### Inner point farther away

In $r=s\tau$,

\[
\frac{dr}{r}\wedge\frac{du}{u}
\wedge\frac{ds}{s}\wedge\frac{dv}{v}
=
\frac{d\tau}{\tau}\wedge\frac{du}{u}
\wedge\frac{ds}{s}\wedge\frac{dv}{v}.
\]

For $\tau$ away from zero and infinity, $\kappa_1$ is a Kummer logarithm with no rational inverse normal power. Equation (2) gives a positive common-scale coefficient $s$ in the logarithmic differential lattice. Thus the common infinity face has zero relative restriction after the logarithm-path flags are included.

For $\tau\to0$, $A$ is a unit and (1) gives an additional explicit factor $\tau$. More precisely, the complete product is

\[
\frac{4CC_Z}{M_aM_b}
\left(\int_0^1\frac{dt}{A+t\tau C}\right)
\left(\int_0^1\frac{dt'}{B_Z+t'sC_Z}\right)
d\tau\wedge\frac{du}{u}\wedge ds\wedge\frac{dv}{v}.
\tag{3}
\]

Both interval denominators are units on this endpoint chart. The pullback to either normal face $s=0$ or $\tau=0$ is zero because its normal differential occurs in (3).

### Outer point farther away

In the complementary chart $s=r\sigma$, the first logarithm has the same expression as (1), with $\sigma$ replacing $\tau$: the ratio $N/A$ is invariant under $\tau\mapsto\tau^{-1}$. Consequently $\kappa_1$ has a factor $\sigma$ when $\sigma\to0$, while $\kappa_2$ has the factor $r\sigma$.

Against the rational logarithmic measure

\[
\frac{dr}{r}\wedge\frac{du}{u}
\wedge\frac{d\sigma}{\sigma}\wedge\frac{dv}{v},
\]

their product has coefficient $r\sigma^2$. Equivalently, it is a regular unit-path coefficient times

\[
\sigma\,dr\wedge\frac{du}{u}\wedge d\sigma\wedge\frac{dv}{v}.
\tag{4}
\]

Thus both common infinity and the separated-scale endpoint have zero framed restriction. There is no uncovered intermediate relative rate between $r$ and $s$; the two blowup charts are the finite resolution of the ideal $(r,s)$.

If only one point goes to infinity while the other remains in a compact finite region, the same formulas simplify further. For $w\to\infty$, the first path has a factor $r$, exactly as in the completed first append. For $z\to\infty$ with $w$ finite, both Dirichlet paths have a factor $s$, so the second rational area form leaves $s\,ds$.

## Moving diagonal at common infinity

The only interior angular singularity in the comparable-scale chart is

\[
\tau=1,\qquad u=v.
\]

Write $\eta=u/v$, and use the rational angular coordinate

\[
\eta=\frac{1+it}{1-it},\qquad
d=\frac{1-\tau}{1+\tau}.
\]

Then

\[
A=\frac{(1+\tau)^2}{1+t^2}(d^2+t^2).
\tag{5}
\]

Away from the real-axis endpoints of the semicircle, $N$ is a unit at this diagonal. The positive radial cover $d=\rho D$, $t=\rho T$, $D^2+T^2=1$, gives

\[
\kappa_1=-2\log\rho+\log(\text{unit}).
\]

The pair measure $d\tau\wedge du/u$ has the ordinary factor $\rho\,d\rho$ in these coordinates. Therefore its logarithmic coefficient has order two in $\rho$. Multiplying the first logarithm by the second kernel leaves the positive common-scale factor $s$ as well.

The finite ordered-path representation of $\log\rho$ gives the same flag calculation as in the coefficient Green theorem. It introduces no inverse power that could consume either the common-scale or diagonal coefficient.

The more restrictive situation $w-z$ finite while both points diverge corresponds to $\rho$ of order $s$, or smaller. Blow up $(\rho,s)$ in the two charts $\rho=s\alpha$ and $s=\rho\alpha$. The logarithm becomes a sum of logarithms of these coordinates; the already positive normal coefficients pull back to positive monomials. Thus these absolute-separation rates are covered, not inferred from a fixed angular estimate.

## Diagonal meeting the real axis

The numerator and denominator of (1) vanish together only at the real-axis diagonal endpoints. Near $u=v=1$, use

\[
u=\frac{1+ip}{1-ip},\qquad
v=\frac{1+iq}{1-iq},
\qquad p,q\geq0,
\]

and the same $d=(1-\tau)/(1+\tau)$. Exact algebra gives

\[
A=
\frac{(1+\tau)^2}{(1+p^2)(1+q^2)}
\big[d^2(1+pq)^2+(p-q)^2\big],
\]

\[
N=
\frac{(1+\tau)^2}{(1+p^2)(1+q^2)}
\big[d^2(1-pq)^2+(p+q)^2\big].
\tag{6}
\]

Blow up the joint ideal $(d,p,q)$ using the positive radial cover

\[
d=\rho D,\quad p=\rho P,\quad q=\rho Q,
\qquad D^2+P^2+Q^2=1,\quad P,Q\geq0.
\]

The common factor $\rho^2$ cancels inside the complete logarithm. Its remaining numerator at $\rho=0$ is

\[
D^2+(P+Q)^2=1+2PQ,
\]

which is a positive unit on the whole real exceptional shape. The remaining denominator is

\[
D^2(1+\rho^2PQ)^2+(P-Q)^2.
\]

It has only the ordinary moving-diagonal center $D=P-Q=0$. A second radial cover in
$D(1+\rho^2PQ)$ and $P-Q$ again gives a single logarithmic normal factor and an ordinary radial Jacobian. The first three-variable blowup contributes $\rho^2d\rho$ to $d\tau\,dp\,dq$. No rational inverse normal power appears.

The corner $u=v=-1$ is carried to this one by the algebraic involution

\[
u\mapsto-1/u,\qquad v\mapsto-1/v.
\]

It preserves $A,N$ and their ratio. The common infinity scale is independent of all these ratio/angular blowups and retains its positive coefficient from (2). Thus the real-diagonal corner does not restore a lost infinity contribution.

This calculation uses the full Kummer ratio. The bare interval coefficient $(A+t\tau C)^{-1}$ should not be separated from its numerator $\tau C$ at $A=C=0$.

## Cylinder transition and auxiliary tail

The base primitive uses

\[
a_0=\tfrac12+\lambda(w-\tfrac12),\qquad
b_0=\tfrac12+\lambda(q-\tfrac12).
\]

Its previously proved finite models distinguish $\lambda/r\to0$, finite $\lambda/r$, and $\lambda/r\to\infty$. In the transition $\lambda=r\ell$, $H$ and its full coefficient differential have the regular-logarithmic model with

\[
a_0\to\tfrac12+\ell u,\qquad
b_0\to\tfrac12+\ell/u.
\]

At $\ell=0$ there is the explicit diagonal zero. At $\ell=\infty$ the divided-log tail and its small/middle/large flags give zero restrictions uniformly in the compactified $\beta$-parameter. These are actual rational auxiliary models in [zigzag-infinity-corner.md](zigzag-infinity-corner.md), not estimates of an evaluated primitive.

All relative rates of $r,s,\lambda$ can be resolved by the six ordered-scale charts. For any ordering $(x_1,x_2,x_3)$ of $(r,s,\lambda)$ with $x_1\leq x_2\leq x_3$, use

\[
x_1=t_1t_2t_3,\qquad
x_2=t_2t_3,\qquad
x_3=t_3,\qquad0\leq t_i\leq1.
\tag{7}
\]

The ratios $r/s$ and $\lambda/r$ are monomials or reciprocals in these charts, so the two explicit scale computations above and the previously proved tail flags apply on every chart. The finite real-axis anchor collisions of $a_0,b_0$ are retained with their existing normal flags; they cannot produce a negative normal coefficient in the tail model.

In the common logarithmic differential lattice, the double kernel has a positive monomial coefficient on every component lying over outer infinity, while $H$ and $dH$ have no negative normal powers. Pullback to a further common logarithmic refinement preserves those statements. Consequently both

\[
\Omega_a\wedge\Omega_b\,H
\quad\text{and}\quad
\Omega_a\wedge\Omega_b\wedge dH
\]

have zero framed restrictions on the added infinity components.

The full differential is essential here. Since $\Omega_a\wedge\Omega_b$ is top degree in the four outer algebraic variables,

\[
\boxed{
d(\Omega_a\wedge\Omega_b\,H)
=\Omega_a\wedge\Omega_b\wedge
d_{\beta,\lambda}H.}
\tag{8}
\]

Terms differentiating $H$ in the moving outer variables wedge to zero. The possible $z,\zeta$ derivatives of $\Omega_a$ also wedge to zero against $\Omega_b$. Thus (8) is an actual total cochain relation, not an insertion of an equality of fiber periods.

## Framed conclusion

The infinity boundary slots of the double-kernel total homotopy are zero. This includes the nonzero base-cylinder transition that appeared with a single full-plane logarithm: the retained second Dirichlet path supplies the common positive normal factor before any fiber evaluation.

The conclusion is about the specified total form and lifted real chain. It does not claim that the entire infinity correction complex is zero, or that unrelated complex exceptional components have no cohomology.

This closes the infinity component of the second-append boundary calculation. The parent construction must still combine it with its finite-anchor/real-axis slots and the moving central calculation. No all-loop graph-to-word formula is asserted from this component alone.

## Finite-chain valuation

The exact two-point calculation gives a uniform statement for an inherited base homotopy multiplied by any fixed finite chain of retained Dirichlet kernels. Write the integrated points as $w_1,\ldots,w_k$, let $w_{k+1}=Z$ be fixed, and put $r_i=|w_i|^{-1}$ on their positive algebraic radial covers.

For a divisorial infinity valuation, write

\[
r_i=\epsilon^{a_i}\times(\text{unit}),\qquad
a_i\geq0,\qquad a_{k+1}=0.
\]

Each adjacent kernel contributes normal order at least
$|a_i-a_{i+1}|$:

* If $a_i>a_{i+1}$, the exact small-ratio form (1) has the factor $r_i/r_{i+1}$.
* If $a_i<a_{i+1}$, use its inversion-symmetric counterpart.
* If the orders are equal, the retained Kummer ratio has order zero, with possible logarithms along its moving diagonal. It has no inverse monomial power.

Consequently the product has the explicit lower bound

\[
\boxed{
\nu_\epsilon\!\left(
\prod_{i=1}^k\kappa_D(w_i,w_{i+1})
\right)
\geq
\sum_{i=1}^k|a_i-a_{i+1}|.
}
\tag{9}
\]

Here normal order refers to the algebraic monomial coefficient in the finite logarithmic-path model. On the angular unit locus the displayed value is exact; vanishing angular factors can only increase it. At least one $a_i$ is positive for an infinity component, and the chain ends at valuation zero. Hence

\[
\sum_{i=1}^k|a_i-a_{i+1}|
\geq\max_i a_i>0.
\]

The rational area forms are logarithmic in these radial variables. At any fixed chain length, ordering the radii gives finitely many monomial flag charts. Simultaneous equal-scale diagonals are resolved as in the two-point calculation; their Kummer coefficients produce only finite logarithms, while the pulled-back ordinary diagonal volume has nonnegative order. Further joint flag resolution of the logarithm paths therefore retains the strict positive coefficient in (9).

If the incoming $H$ and its full differential have the inherited regular-logarithmic auxiliary model, neither introduces a negative coefficient order. Equation (9) thus proves zero framed restriction on every infinity component of the finite kernel-chain homotopy, including unequal nested infinity clusters and the cylinder transition. This is the uniform multirate version of the two explicit chart coefficients: for $k=2$ it gives $a_w$ when $a_w\geq a_z$, and $2a_z-a_w$ when $a_w\leq a_z$.

The scope is the transported, explicitly known base primitive. It does not provide a new primitive for an arbitrary later graph-to-word comparison. The complementary finite-cluster analysis is assembled in [zigzag-kernel-chain.md](zigzag-kernel-chain.md).

## Certificate

[zigzag-double-infinity.py](zigzag-double-infinity.py) checks the two scale-chart Jacobians, cross-ratio factors, inversion symmetry, and the explicit moving-diagonal polynomials. Its [output](zigzag-double-infinity.json) concerns these new rational identities. The relative-form restrictions and the use of the inherited tail model are the finite flag argument above.
