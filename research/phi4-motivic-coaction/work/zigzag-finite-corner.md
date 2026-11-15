# Finite corner of the first append

## Result

This note computes the finite-anchor boundary behavior of the actual tail primitive used in the first graphical append. Together with the [infinity calculation](zigzag-infinity-corner.md), it supplies the boundary data for the explicit first-append cochain diagram. The argument concerns the specified forms and chains, not the entire boundary cohomology.

Let $a,b$ be conjugate position coordinates on the real chain and put

\[
U=ab,\qquad V=(1-a)(1-b),\qquad D(B)=(B+a)(B+b).
\]

Define the actual tail period

\[
H_\beta(a,b)=
-\int_\beta^\infty
\frac{a-b}{D(B)}
\log\left(1+\frac{D(B)}{BV}\right)dB.
\tag{1}
\]

Its canonical rational auxiliary model is

\[
\boxed{
H_\beta(a,b)=
-(a-b)\int_{\substack{B>\beta\\0<s<1}}
\frac{dB\,ds}{BV+sD(B)}.}
\tag{2}
\]

Equation (2) is the divided-log path; it remains valid when $D(B)=0$ because it has not divided the logarithm by a vanishing polynomial separately.

Near either $a=b=0$ or $a=b=1$, the quotient by the explicit numerator $a-b$ has only logarithmic normal singularities in a finite rational path model, uniformly in the moving lower bound $\beta\geq0$. The full tail therefore has positive normal order. Its endpoint restrictions on the resolved auxiliary chain are zero.

This is new local evidence, awaiting review. It does not assert a general clean-boundary theorem for later zigzag append steps.

## Anchor zero

Use the oriented radial cover

\[
a=\rho u,\qquad b=\rho/u,\qquad
\rho>0,\quad |u|=1,
\]

and set $B=\rho x$. Then (2) has the exact form

\[
H_\beta=
-(u-u^{-1})\rho
\int_{\substack{x>\beta/\rho\\0<s<1}}
\frac{dx\,ds}{xV_\rho+\rho sD_0(x)},
\tag{3}
\]

\[
V_\rho=(1-\rho u)(1-\rho/u),
\qquad D_0(x)=(x+u)(x+u^{-1}).
\]

For small $\rho$, $V_\rho$ is a unit along the real chain. Split the $x$-domain into small, intermediate, and large intervals, with fixed rational transition values. In the intermediate interval, the $xV_\rho$ term is a unit, and (3) has an explicit factor $\rho$. At the possible point $x=1,u=-1$, the zero of $D_0$ is harmless because $xV_\rho$ is still a unit.

In the small interval, $D_0$ is a unit at $x=0$. Split further along $x=\rho$.

* If $x\leq\rho$, set $x=\rho y$. The form in (3) becomes

    \[
    -(u-u^{-1})\rho
    \frac{dy\,ds}{yV_\rho+sD_0(\rho y)}.
    \]

    Resolve the $(y,s)=(0,0)$ corner by its two ordinary ratio charts. The rational form is integrable there and its remaining coefficient still contains $\rho$.
* If $\rho\leq x$, set $\rho=xr$. The form becomes

    \[
    -(u-u^{-1})\,r
    \frac{dx\,ds}{V_\rho+rsD_0(x)}.
    \]

    On the normal face $r=0$ the coefficient is zero. On the other face $x=0$ the form contains $dx$ and restricts to zero.

Large $x$ is reduced to the same small-variable calculation by $x=1/y$:

\[
\frac{\rho\,dx\,ds}
{xV_\rho+\rho sD_0(x)}
\longmapsto
\frac{\rho\,dy\,ds}
{yV_\rho+\rho s(1+(u+u^{-1})y+y^2)}.
\]

Thus all normal faces over $\rho=0$ have zero relative-form restriction after these finite coordinate charts. No numerical dominated-convergence argument is used.

Keeping the lower-bound inequality $x>\beta/\rho$ only cuts this resolved chain by one more algebraic boundary. Resolving its intersections introduces pullbacks of the same zero restrictions, not a renormalized form. In particular, the calculation is uniform in all scales of $\beta$, including a collapsing or infinite tail.

Factoring out $a-b=\rho(u-u^{-1})$ leaves logarithmic normal forms: in the second small chart the quotient contains $dx/x$, rather than a negative power of the normal scale. This is the precise sense in which the quotient in (1) has no power pole at the anchor.

## Anchor one

Put

\[
a=1+\rho u,\qquad b=1+\rho/u,\qquad
B=\frac{t}{1-t}.
\]

Define

\[
D_\rho(t)=
(1+\rho u(1-t))(1+\rho u^{-1}(1-t)).
\]

Then $V=\rho^2$ and (1) becomes

\[
H_\beta=
-\rho(u-u^{-1})
\int_{\beta/(1+\beta)}^1
\frac{dt}{D_\rho(t)}
\log\left(1+
\frac{D_\rho(t)}{\rho^2t(1-t)}\right).
\tag{4}
\]

For small $\rho$, $D_\rho(t)$ is a unit on the closed unit interval. Keep the logarithm as the finite path identity

\[
\log\left(1+
\frac{D_\rho(t)}{\rho^2t(1-t)}\right)
=-2\log\rho-\log t-\log(1-t)
+\log\big(D_\rho(t)+\rho^2t(1-t)\big).
\tag{5}
\]

All arguments on the real chain are positive, so (5) is a path-composition identity without a branch correction. Its last argument is

\[
1+\rho(u+u^{-1})(1-t)+\rho^2(1-t),
\]

whose logarithm has an explicit positive-order fixed-interval representation.

Each of the remaining three terms in (5), multiplied by the coefficient $\rho\,dt/D_\rho(t)$, has zero normal endpoint restriction after finite flags. The $\rho\log\rho$ term uses the ordered logarithm corner already treated in the coefficient Green theorem. For $\rho\log t\,dt$, write $-\log t=\int_t^1dv/v$ and use $t=vh$; the form $dt\wedge dv/v$ becomes $dh\wedge dv$, retaining the factor $\rho$. The $t=1$ endpoint is the reflected version. All terms are individually integrable in $t$.

The moving lower bound in (4) adds a relative face but no power pole. Therefore the complete tail has zero restriction on every normal face above the collision at $1$, uniformly in $\beta$.

## First-append cylinder

In the actual base comparison,

\[
a_\lambda=\tfrac12+\lambda(w-\tfrac12),\qquad
b_\lambda=\tfrac12+\lambda(q-\tfrac12),
\qquad0\leq\lambda\leq1.
\]

The tail contains the exact antisymmetric factor

\[
a_\lambda-b_\lambda=\lambda(w-q).
\tag{6}
\]

Away from $a_\lambda,b_\lambda=0,1$, the remaining coefficient has no finite-anchor singularity. At those inner collisions the preceding two calculations show that it has only finite logarithmic paths, not an inverse power of their radial scale.

Near an outer collision $w=q=0$ or $1$, the numerator in (6) belongs to the outer collision ideal. Near an inner anchor collision with $\lambda\ne0$, it also belongs to the inner collision ideal because

\[
w-q=\lambda^{-1}(a_\lambda-b_\lambda).
\]

Resolving the finite arrangement of these outer and inner centers therefore gives positive valuation of the numerator on every relevant collision component. Logarithmic auxiliary paths are handled by the finite flags above. This includes a joint scale in which $1-\lambda$ is comparable to $|w|$ or $|w-1|$; it does not assume that $\lambda$ stays away from its endpoint.

The outer Green density at an actual anchor has only logarithmic normal order:

\[
\frac{dw\wedge dq}{(w-c)(q-c)}
\sim \frac{d\rho}{\rho}\wedge\frac{du}{u},
\qquad c=0\text{ or }1.
\]

Multiplication by the positive-order full tail removes its normal residue. Hence the tail counterterm has no additional finite-anchor boundary period.

There are also artificial crossings of an inner anchor on the real-axis boundary of the straight cylinder. The same argument applies: the numerator $w-q$ vanishes there and equals the inner imaginary displacement divided by the nonzero parameter $\lambda$. The corner calculations at $0,1$ retain the collapsed paths; no value is assigned by a pointwise numerical limit.

The external Green point $w=Z$ is different. Its logarithm is locally $\log|w-Z|^2$, while the area form has positive normal order. The tail is regular there unless it meets one of the already resolved inner anchor centers. The resulting logarithmic corner has zero normal restriction by the same finite flag rule.

## Infinity transition side face

The infinity analysis has a genuine transition component

\[
w=u/r,\qquad q=u^{-1}/r,\qquad
\lambda=r\ell,
\]

with

\[
a=\tfrac12+\ell u,\qquad
b=\tfrac12+\ell/u.
\]

Its two secondary finite anchor points are

\[
(u,\ell)=(-1,\tfrac12)\quad\text{and}\quad
(u,\ell)=(1,\tfrac12).
\]

The first is $a=b=0$ and the second is $a=b=1$. The local maps from $(\ell-\tfrac12,\arg u)$ to the real and imaginary parts of $a$ have nonzero linear determinant at these points. Thus they are exactly the two radial collision models above. The tail primitive has zero boundary restriction at both after the indicated finite blowups.

This closes the finite secondary slots of the infinity counterterm. The transition component itself is not asserted to vanish: its $\beta=0$ relative face must match the word-cylinder face, as explained in [zigzag-first-append.md](zigzag-first-append.md).

## Proof scope

The argument proves zero for the specified boundary matrix coefficients. Components not met by the actual real chain can remain in the full complex, and a minimal Betti-visible quotient can be used when literal vanishing of a whole de Rham vector is unnecessary.

The first append uses this tail and this explicit parameter cylinder. A later append has different cochain homotopies and cannot be certified merely by citing the scalar asymptotics of its final polylogarithmic function.

The six rational local identities are checked in [zigzag-finite-corner.py](zigzag-finite-corner.py), with [retained output](zigzag-finite-corner.json). The script does not check the cohomological boundary interpretation.
