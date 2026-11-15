# Zigzag infinity corner

## Result

The first graphical-base comparison has a nonzero transition cochain over the infinity corner where the parameter-cylinder variable shrinks at the same rate as the outer radial variable. Thus fixed-cylinder-parameter decay alone does not remove that component.

This note identifies that cochain and proves a finite uniform vanishing statement for its upper radial endpoint. The resulting exceptional contribution has an explicit relative primitive: its sole remaining endpoint is exactly the word-side base value. It must be paired with that word face, rather than declared zero by itself.

The argument is a new recorded calculation awaiting review. It concerns the first append comparison. It does not prove a uniform all-loop graph/word induction.

## Cylinder coefficient

Use $h=1/2$ and write

\[
a=h+\lambda(w-h),\qquad
b=h+\lambda(q-h),\qquad q=\bar w.
\]

For the inner parameter $\beta>0$, put

\[
U=ab,\quad V=(1-a)(1-b),\quad
D=(\beta+a)(\beta+b),
\]

\[
R=\frac{(1+\beta)(\beta+U)}{\beta V}
=1+\frac{D}{\beta V}.
\]

The base one-form from [zigzag-base-route.md](zigzag-base-route.md) is

\[
\theta=f\,d\beta+P_\lambda\,d\lambda,
\qquad
f=\frac{a-b}{D}\log R,
\]

\[
P_\lambda=(w-h)P_a-(q-h)P_b,
\]

where $P_b$ means the displayed $P_a$ formula with $a,b$ exchanged. The sign incorporates antisymmetry of the base numerator.

Combining complete logarithm paths before simplifying gives the useful exact expression

\[
\boxed{
P_\lambda=\frac{w-q}{2}\,C(\beta,a,b),}
\]

\[
C=
\frac{\log((\beta+U)/\beta)}{U}
+\frac{\log((\beta+U)/(\beta+1))}{V}
-\frac{(2\beta+1)\log R}{D}.
\tag{1}
\]

This retains the cancellations at $U=0$ and $D=0$. For instance $\log R/D$ has the regular rational-path representation

\[
\frac{\log R}{D}
=\int_0^1\frac{d\eta}{\beta V+\eta D}.
\tag{2}
\]

Thus a vanishing $D$ alone is not a pole of the framed expression.

## Transition divisor

Use the algebraic radial cover

\[
w=\frac{u}{r},\qquad q=\frac1{ru},
\qquad r>0,\quad |u|=1.
\]

The outer measure has the exact pullback

\[
\frac{dw\wedge dq}{(w-c)(q-c)}
=
\frac{2\,dr\wedge du}
{ru\,[1-cr(u+u^{-1})+c^2r^2]}.
\tag{3}
\]

Its Green logarithm is $-2\log r$ plus a regular path expression. Consequently a nonzero coefficient on the exceptional divisor cannot be discarded merely because the original base numerator tends to zero at fixed $\lambda$.

Blow up the corner $r=\lambda=0$ and use the transition chart

\[
\lambda=r\ell.
\]

On $r=0$,

\[
a_0=h+\ell u,\qquad b_0=h+\ell/u.
\]

The tangential coefficient one-form is

\[
\boxed{\theta_E=f_E\,d\beta+P_E\,d\ell,}
\tag{4}
\]

\[
f_E=\frac{a_0-b_0}{(\beta+a_0)(\beta+b_0)}
\log\frac{(1+\beta)(\beta+a_0b_0)}
{\beta(1-a_0)(1-b_0)},
\]

\[
P_E=uP_{a_0}-u^{-1}P_{b_0}
=\frac{u-u^{-1}}2\,C(\beta,a_0,b_0).
\]

The factor $r^{-1}$ in $P_\lambda$ cancels the factor $r$ in the tangential part of $d\lambda$. Thus (4) is generally nonzero. It is the explicit transition datum missed by a claim of uniform positive order in $r$.

The finite radial family has two secondary anchor collisions:

\[
(u,\ell)=(-1,1/2)\quad\text{and}\quad(1,1/2),
\]

where $a_0=b_0=0$ or $1$. Those finite collision charts are separate from the $\ell=\infty$ proof below. Apparent loci $(\beta+a_0)(\beta+b_0)=0$ away from them are removable in (2).

## Relative primitive

Define the finite rational-path tail

\[
H_E(\beta,\ell,u)
=-\int_\beta^\infty f_E(B,\ell,u)\,dB.
\tag{5}
\]

The logarithm in $f_E$ is expanded as (2), so (5) is a two-dimensional rational auxiliary period. It is not a numerically chosen antiderivative.

The base Stokes identity gives

\[
\partial_\ell f_E=\partial_\beta P_E,
\qquad P_E(\infty,\ell,u)=0.
\]

Therefore differentiation of the finite relative integral, or the corresponding parameter-cylinder Stokes relation, gives

\[
d_{\beta,\ell}H_E=\theta_E.
\tag{6}
\]

Equivalently, $H_E=\int_0^\ell P_E(\beta,t,u)\,dt$, with the zero initial condition $a_0=b_0=h$.

For the normal coefficient two-form

\[
\omega_E=\frac{du}{u}\wedge\theta_E
\]

one consequently has the explicit primitive

\[
\boxed{\omega_E=d\!\left(-H_E\frac{du}{u}\right).}
\tag{7}
\]

The angular derivative of $H_E$ does not contribute because it wedges with $du/u$.

The four radial-rectangle endpoint slots are

| Endpoint | Primitive $-H_E\,du/u$ |
| --- | --- |
| $\ell=0$ | Zero, since $a_0=b_0$ and $f_E$ is the zero framed form. |
| $\beta=\infty$ | Zero by the rational tail endpoint. |
| $\beta=0$ | $G(a_0,b_0)\,du/u$, where $G$ is the canonical base numerator. |
| $\ell=\infty$ | Zero by the uniform finite flag calculation below. |

The $\beta=0$ slot is the word-side value transported by the existing base comparison. Hence (7) is a relative cancellation with that face. It is not a statement that the exceptional coefficient vanishes without its boundary data.

The $\ell=0$ statement is uniform in the compactified $\beta$-parameter. Indeed, $a_0-b_0=\ell(u-u^{-1})$, while $U,V$ tend to the positive unit $h^2$. In the divided-log tail, the only endpoint ideals are $(\beta,\eta)$ near $\beta=0$ and $(\beta^{-1},\eta)$ near $\beta=\infty$. Their two ordinary blowup charts remove the common linear denominator and retain the explicit factor $\ell$. This handles the region $\lambda\ll r$ as well as a fixed finite $\beta$.

## Uniform upper radial endpoint

Put

\[
\epsilon=\ell^{-1},\qquad
a_0=\ell(u+h\epsilon),\qquad
b_0=\ell(u^{-1}+h\epsilon),
\qquad B=\ell x.
\]

Set

\[
V_\epsilon=(u-h\epsilon)(u^{-1}-h\epsilon),
\]

\[
D_\epsilon(x)=(x+u+h\epsilon)(x+u^{-1}+h\epsilon).
\]

On the real angular circle, $V_\epsilon$ is a positive unit for sufficiently small $\epsilon$. Expanding the whole logarithm through (2) gives the exact tail formula

\[
\boxed{
H_E=
-(u-u^{-1})\,\epsilon
\int_{x\geq\beta\epsilon}
\int_0^1
\frac{dx\,d\eta}
{xV_\epsilon+\epsilon\eta D_\epsilon(x)}.}
\tag{8}
\]

This explicit rational form controls simultaneous limits of $\beta$, $\ell$ and the logarithm-path parameter. A bare estimate of an evaluated logarithm is unnecessary.

Split the positive $x$-axis at $1/2$ and $2$. In the middle region the denominator is a unit along $\epsilon=0$, since $xV_\epsilon$ is a positive unit. The form therefore has an explicit factor $\epsilon$.

In the small region $x\leq1/2$, both $V_\epsilon$ and $D_\epsilon(x)$ are units on a neighborhood of the real chain. For example, $|x+u+h\epsilon|$ is bounded away from zero when $\epsilon$ is sufficiently small. Subdivide once more:

### Inner flag

For $x\leq\epsilon$, set $x=\epsilon y$. Modulo a base differential $d\epsilon$, the auxiliary form in (8) becomes

\[
\frac{\epsilon\,dy\,d\eta}
{yV_\epsilon+\eta D_\epsilon(\epsilon y)}.
\tag{9}
\]

The only real corner in the denominator is $y=\eta=0$. Resolve it in the two charts $y=\eta a$ and $\eta=ya$. In each chart the Jacobian cancels the common linear factor in the denominator. The remaining denominator is a positive unit and the numerator retains $\epsilon$. Thus the restriction on the upper radial endpoint is zero as a relative form.

### Outer flag

For $\epsilon\leq x\leq1/2$, use the flag coordinate $\epsilon=xv$, with $0<v\leq1$. The same auxiliary form becomes

\[
\frac{v\,dx\,d\eta}
{V_{xv}+v\eta D_{xv}(x)}.
\tag{10}
\]

This is regular on the resolved real corner. The inverse image of $\epsilon=0$ is the union $v=0$ and $x=0$. On $v=0$ its coefficient vanishes. On $x=0$ its pullback contains $dx$ and restricts to zero. At their intersection the coefficient already vanishes. Thus both endpoint components have zero framed restriction.

### Large flag

For $x\geq2$, put $y=1/x$. Then

\[
\frac{\epsilon\,dx\,d\eta}
{xV_\epsilon+\epsilon\eta D_\epsilon(x)}
=-
\frac{\epsilon\,dy\,d\eta}
{yV_\epsilon+\epsilon\eta\widehat D_\epsilon(y)},
\]

\[
\widehat D_\epsilon(y)=
1+(u+u^{-1}+2h\epsilon)y
+(u+h\epsilon)(u^{-1}+h\epsilon)y^2.
\tag{11}
\]

Here $\widehat D_\epsilon$ is a unit near $y=0$. Equations (9)–(10) apply again, with $y$ replacing $x$. This includes the joint tail where the logarithm-path parameter tends to zero while $B$ tends to infinity.

Finally retain the moving lower boundary $x=\beta\epsilon$ of (8). Compactify $\beta$ and resolve that boundary with the preceding finite flags. Before this last refinement the form is regular and has zero restriction on every component above $\epsilon=0$. Pullback preserves that property. Hence no new endpoint contribution appears when $\beta$ simultaneously tends to zero or infinity, or scales as any intermediate power of $\ell$.

This proves

\[
\boxed{H_E|_{\ell=\infty}=0}
\]

as a framed auxiliary boundary, uniformly over the compactified $\beta$-parameter and the angular circle. The proof does not use numerical dominated convergence.

The same calculation covers the fixed-$\lambda>0$ infinity chart: there $\epsilon=r/\lambda\to0$. The normal Green logarithm adds only logarithmic factors in the radial scales. Their finite ordered-path flag resolution does not remove the positive monomial order established in (9)–(11). The sole nonvanishing transition in the $(r,\lambda)$ blowup is consequently the finite-$\ell$ cochain (4), whose relative primitive and word-side face were retained above.

## Scope of the cancellation

The calculation supplies the upper radial endpoint needed by the exceptional relative primitive (7), including the joint scales $\beta\sim\ell$ and $\beta\sim\ell^2$ and their tails. The normal form (8) covers those scales in one finite flag construction.

At finite $\ell$, the secondary anchor collisions occur at the two explicitly named points of the $(u,\ell)$-parameter cylinder. Their actual tail forms and chains are treated in [zigzag-finite-corner.md](zigzag-finite-corner.md), rather than discarded by set-theoretic disjointness.

The exceptional two-form has an actual coefficient primitive, and the remaining $\beta=0$ primitive is explicitly the base word frame. This is evidence toward a framed lift through the total-comparison cone, rather than a generic fiber identity. A nonzero exceptional object can remain in cohomology even when its displayed framed relative contribution cancels.

The completed [first-append diagram](zigzag-first-append.md) uses the original grouped Dirichlet logarithm. Its fixed-interval form has an extra radial factor and removes the normal pole that exposed the transition here. The present calculation remains useful: it shows precisely what would be lost by splitting that relative path before checking its boundary, and it supplies the uniform tail models used by the completed diagram.

## Certificate

[zigzag-infinity-certificate.py](zigzag-infinity-certificate.py) checks the exact combined cylinder coefficient, radial measure, rescaled divided-log kernel and three flag pullbacks. Its [output](zigzag-infinity-certificate.json) concerns those rational identities. The finite corner resolution and the relative-boundary interpretation are the argument above.
