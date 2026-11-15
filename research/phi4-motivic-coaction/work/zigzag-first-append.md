# First append comparison

## Result and scope

The canonical base comparison can be carried through its first outer graphical append by retaining the original upper-half-plane Dirichlet logarithm. This kernel cancels the order-zero normal logarithm at outer infinity before integration. It also vanishes to first order at the two fixed real anchors.

The construction below is a specific finite relative-cochain homotopy for the base triangle and its word expression. It retains the moving parameter cylinder and its joint corner data. It is not an assertion that arbitrary equal fiber periods can be integrated interchangeably, and it does not by itself provide an induction for every zigzag word.

This is a new recorded derivation awaiting review. The fixed word Green theorem then identifies the resulting first-appended word expression, but no new all-loop evaluation is claimed here.

## Coupled base cylinder

Write the outer conjugate variables as $w,q$, with $q=\bar w$, and put $h=1/2$. Keep the simultaneous cylinder

\[
a=h+\lambda(w-h),\qquad
b=h+\lambda(q-h),\qquad0\leq\lambda\leq1.
\]

Set

\[
U=ab,\quad V=(1-a)(1-b),\quad
D=(\beta+a)(\beta+b),
\]

\[
R=\frac{(1+\beta)(\beta+U)}{\beta V}
=1+\frac D{\beta V},
\qquad
f_\beta=\frac{a-b}{D}\log R.
\]

The base calculation gives

\[
\partial_a f_\beta=\partial_\beta P_a,\qquad
\partial_b f_\beta=\partial_\beta P_b,
\quad P_b=-P_a(b,a),
\]

with the explicit logarithmic primitive in [zigzag-base-route.md](zigzag-base-route.md). Put

\[
P_\lambda=(w-h)P_a+(q-h)P_b.
\]

Then

\[
\boxed{\theta=f_\beta\,d\beta+P_\lambda\,d\lambda,
\qquad d_{\beta,\lambda}\theta=0.}
\tag{1}
\]

The parameter legs must remain coupled. In particular, if $\delta=w-q$, direct algebra gives

\[
\boxed{
P_\lambda=\delta\left[
\frac{h}{V}\log\frac{\beta+U}{\beta+1}
+\frac{h}{U}\log\left(1+\frac U\beta\right)
-\frac{\beta+h}{D}\log R
\right].}
\tag{2}
\]

This form exhibits the antisymmetric factor and preserves the cancellations at $U=0$ and $D=0$.

For example,

\[
\frac{\log R}{D}
=\int_0^1\frac{dt}{\beta V+tD}.
\tag{3}
\]

Thus the apparent divisors $\beta+a=0$ and $\beta+b=0$ do not require deleting a point of the real chain when the complete logarithm is retained. Similarly,
$\log(1+U/\beta)/U=\int_0^1dt/(\beta+tU)$.
The corresponding terms in (2) are treated together at joint endpoint corners, rather than as divergent separate logarithm values.

At $\lambda=0$, $a=b=h$ and the $\lambda$-face has the identically zero framing $f_\beta\,d\beta=0$. The known $\beta$-endpoint slots are

\[
P_\lambda(\infty)=0,\qquad
P_\lambda(0)=-\partial_\lambda G(a,b),
\tag{4}
\]

where $G$ is the explicit base word numerator from the base note. These are relative-cochain endpoint identities.

## Finite primitive

Define

\[
H(\beta,\lambda,w,q)
=\int_0^\lambda P_t(\beta,w,q)\,dt.
\]

Since $f_\beta(\beta,0)=0$, the exact relation in (1) gives

\[
\partial_\beta H=f_\beta,\qquad
\partial_\lambda H=P_\lambda.
\tag{5}
\]

The endpoint slots of this chosen primitive are

\[
H|_{\lambda=0}=0,\qquad
H|_{\beta=\infty}=0,\qquad
H|_{\beta=0}=-G(a,b).
\tag{6}
\]

The last equality follows by integrating the actual word differential in (4) from the algebraic diagonal zero $G(h,h)=0$. It is not obtained by substituting a numerical evaluation of the $\beta$ integral.

A useful rational representative of the same primitive is its tail:

\[
H(\beta,a,b)
=-\int_\beta^\infty
\frac{a-b}{(B+a)(B+b)}
\log\left(1+\frac{(B+a)(B+b)}{B(1-a)(1-b)}\right)dB.
\tag{7}
\]

The comparison of the parameter-path and tail representatives is the finite $\beta$–$\lambda$ Stokes rectangle for (1), with its endpoint slots retained. Formula (7) is used to compute corner restrictions of that same relative primitive.

It also has a fixed-square rational model:

\[
\boxed{
H=-(a-b)\beta
\int_0^1\!\!\int_0^1
\frac{dt\,ds}
{\beta Vt+s(\beta+at)(\beta+bt)}.}
\tag{8}
\]

This follows from $B=\beta/t$ and the divided-log path (3). It keeps the endpoint geometry explicit and supplies a finite model when a moving logarithm endpoint approaches a corner.

## Retain the Dirichlet kernel

Let $z,\zeta$ be the new free point, with $\zeta=\bar z$ and $\operatorname{Im}z>0$. The canonical angular append formula naturally uses

\[
\kappa_D(w,q;z,\zeta)
=\log\frac{(w-\zeta)(q-z)}{(w-z)(q-\zeta)}
\]

on the upper half-plane $q=\bar w$, $\operatorname{Im}w>0$.
Its argument is positive and at least one. More precisely,

\[
\boxed{
\kappa_D=(z-\zeta)(q-w)
\int_0^1
\frac{dt}
{(w-z)(q-\zeta)+t(z-\zeta)(q-w)}.}
\tag{9}
\]

This is the specified Kummer path, not a formal subtraction of two unrelated logarithmic lifts.

For an anchor $c=0$ or $1$, put

\[
\Omega_D=
\frac{\kappa_D}{(w-c)(q-c)}\,dw\wedge dq.
\tag{10}
\]

The overall canonical Tate normalization is the one in the angular append formula. It is common to both sides of the comparison.

The full-plane Green formula gives the same kernel by a finite reflection of the lower half-plane. The map $(w,q)\mapsto(q,w)$ reverses the real orientation, while the old numerator is antisymmetric. The two Kummer paths combine into (9) by multiplicativity and path composition. Therefore using (9) does not alter the canonical append framing.

## Normal order of the kernel

At infinity use

\[
w=\frac ur,\qquad q=\frac1{ur},\qquad |u|=1,\quad r>0.
\]

Then

\[
\frac{dw\wedge dq}{(w-c)(q-c)}
=
\frac{2\,dr\wedge du/u}
{r(1-cr/u)(1-cru)}.
\]

The exact expression (9) becomes

\[
\kappa_D=
r(z-\zeta)(u^{-1}-u)
\int_0^1
\frac{dt}
{(1-rz/u)(1-r\zeta u)
+tr(z-\zeta)(u^{-1}-u)}.
\tag{11}
\]

The denominator is a unit at $r=0$. Thus $\kappa_D$ has an explicit factor $r$, and $\Omega_D$ has a regular $dr$ factor rather than $dr/r$.

Near a real anchor, write $w=c+\rho u$, $q=c+\rho/u$. Formula (9) again has an explicit factor $\rho$, since the new external point is distinct from that anchor. It cancels the normal logarithmic factor in the rational area form in (10). At the other real puncture the denominator in (10) is already a unit.

On the real-axis boundary, $q=w$ and the entire Kummer path (9) collapses. At the new point $w=z$, the kernel has only a logarithm; the area form supplies a positive radial power. Its finite flag resolution therefore has zero circle-boundary restriction, rather than a new residue.

These assertions concern the complete divided-log form in (9). They are not numerical decay estimates applied after the period map.

## Total cochain homotopy

The form $\Omega_D$ is top degree in the outer base variables $w,q$. Consequently its coefficient differential is zero, and all $dw,dq$ terms in $dH$ wedge to zero. Equations (1) and (5) give

\[
\boxed{
d(\Omega_D H)
=\Omega_D\wedge\theta,
\qquad
d(\Omega_D\wedge\theta)=0.}
\tag{12}
\]

Here logarithms and $H$ are expanded as their finite rational path objects, or equivalently retained in the corresponding finite coefficient complex. Equation (12) is an actual relative-cochain homotopy.

Take the product of the upper-half-plane outer chain with the $\beta$ and $\lambda$ intervals and resolve the rational maps, path endpoints and polar divisors jointly. The primary boundary slots are:

| Face | Relative slot |
| --- | --- |
| $\lambda=1$ | The original appended base integral, with form $\Omega_D f_\beta\,d\beta$. |
| $\lambda=0$ | Zero, since $f_\beta(\beta,0)=0$. |
| $\beta=\infty$ | Zero from (4). |
| $\beta=0$ | The word parameter cylinder $-\Omega_D\,d_\lambda G(a,b)$. |

The latter is the actual word-side homotopy to $G(w,q)$, since its initial diagonal slot is zero. It is retained in the relative complex instead of being discarded as a boundary term.

The remaining boundary question is whether joint corner components of this explicit homotopy contribute. The next sections provide their normal models. No replacement of a generic fiber equality by an unproved total Fubini statement is used.

## Infinity transition

The potentially troublesome joint chart has

\[
w=u/r,\quad q=1/(ur),\quad \lambda=r\ell.
\]

Then the internal point tends to

\[
a=\tfrac12+\ell u,\qquad b=\tfrac12+\ell/u,
\]

and the cylinder one-form has a generally nonzero limit

\[
\theta_E=f_E\,d\beta+
\big(uP_a+u^{-1}P_b\big)d\ell.
\]

With a single full-plane Green logarithm, the outer form has a $dr/r$ term, so $\theta_E$ cannot be discarded. This is the explicit correction previously detected at infinity.

For the Dirichlet kernel, (11) changes the outer factor to a regular form containing $dr$. Thus the pullback of $\Omega_D\wedge\theta_E$ has zero restriction on this normal face. The cancellation occurs before integrating any fiber period.

The ends of this transition chart require the uniform tail model. The calculation in [zigzag-infinity-corner.md](zigzag-infinity-corner.md) proves that the primitive (7) has zero restriction at $\ell=\infty$, uniformly in the moving lower bound $\beta$ and in the angular parameter. It uses finite small, middle and large tail-coordinate sectors and ordered logarithm flags. Its conclusion concerns the actual auxiliary form, not a bound on the numerical integral.

At $\ell=0$, the primitive has the algebraic diagonal zero from (6). Therefore neither end restores the removed normal contribution.

For comparison, even with the single logarithm the leading exceptional class has a specified relative cancellation. On the transition,

\[
d_{\beta,\ell}H_E=\theta_E,\qquad
\frac{du}{u}\wedge\theta_E
=d\left(-H_E\frac{du}{u}\right).
\]

The primitive's $\beta=0$ slot is $G(a,b)\,du/u$, precisely the word-face slot. The exceptional class is a relative coboundary only when this slot is retained. It is not an assertion that the full exceptional cohomology is zero. The Dirichlet form realizes the same cancellation directly at the kernel level.

## Finite joint collision

The remaining internal collisions occur when $a,b$ approach $0$ or $1$, including their intersections with the outer real axis and with endpoint faces.

Near $a,b=0$, write $a=\rho u$, $b=\rho/u$. In the tail representative, $B=\rho x$ gives the divided-log form

\[
H=-(u-u^{-1})\rho
\int_{x\geq\beta/\rho}\int_0^1
\frac{dx\,ds}
{xV_\rho+\rho s(x+u)(x+u^{-1})},
\]

where $V_\rho=(1-\rho u)(1-\rho/u)$ is a unit. This is the same uniform flag kernel as the infinity calculation, with $\epsilon$ replaced by $\rho$. Its small, middle and inverted large sectors show that $H$ has positive normal order, up to finite logarithms, across every lower-endpoint scale.

Near $a,b=1$, put $a=1+\rho u$, $b=1+\rho/u$ and $B=t/(1-t)$. Then

\[
H=-\rho(u-u^{-1})
\int_{\beta/(1+\beta)}^1
\frac{dt}{D_\rho(t)}
\log\left(1+
\frac{D_\rho(t)}{\rho^2t(1-t)}\right),
\]

\[
D_\rho(t)=
(1+\rho u(1-t))(1+\rho/u(1-t)).
\]

Here $D_\rho$ is a unit on the compact interval. Retain the complete logarithm, or rewrite it as

\[
-2\log\rho-\log t-\log(1-t)
+\log\big(D_\rho+\rho^2t(1-t)\big).
\]

The last logarithm has an algebraic zero endpoint at $\rho=0$. Finite ordered flags resolve the first three logarithms together with the explicit factor $\rho$. Every resulting normal face has zero restriction, including the two interval endpoints.

Thus $H$ has no inverse normal power at either internal collision. The same holds for the full coefficient one-form $dH$ in the relevant relative complex: differentiation can consume one normal power, but the induced normal differential either vanishes on the face or is retained in its zero boundary slot.

At an outer anchor the Dirichlet kernel has already removed the possible $d\rho/\rho$ factor. At a purely internal collision the outer form is regular. At an intersection, both estimates are applied on the common flag resolution. These are the corner data needed for (12); an estimate of the scalar primitive alone would not have sufficed.

More invariantly, the finite anchor and infinity flags give $H$ a regular-logarithmic auxiliary model with no negative normal powers in a neighborhood of the lifted real chain. In the logarithmic differential lattice, $\Omega_D$ has a positive coefficient along each outer boundary: order at least one at the anchors and infinity, positive order along the real axis, and order two times a finite logarithm at $w=z$. Pullback to a further joint logarithmic resolution preserves those positive outer-ideal valuations. Since $dH$ is logarithmic in the same model and

\[
\Omega_D\wedge d_{\beta,\lambda}H
=\Omega_D\wedge dH,
\]

both $\Omega_D H$ and $\Omega_D\wedge dH$ have zero framed boundary restrictions on every added component lying over an outer boundary. This is the reason the listed corner calculations suffice after further joint blowups; one is not assuming that arbitrary new exceptional cohomology vanishes.

## Framed first-append conclusion

The explicit homotopy (12), its four primary slots, the kernel cancellation (11), and the finite joint-collision models above give the first appended graph-to-word comparison on a common relative diagram. The $\beta=0$ slot is the specified word cylinder; every other added outer boundary slot is zero in the pairing.

This proves the framed lift of the base comparison through its first append, within the recorded canonical position-space construction. The statement is about the particular amplitude and its actual chain. Extra complex exceptional components may have nonzero cohomology and are not being declared absent.

The result removes the first explicit instance of the total-comparison obstruction. A general induction still requires a corresponding finite homotopy for each later word/graph pair and compatible control of its new joint faces. The regularity of the Dirichlet kernel is a reusable mechanism for that induction, but the first-append calculation alone is not such an induction.

## Identified graphical function

In the sequential-word notation, the base triangle is $f_2$. Appending at $c=0$ produces $f_{20}$, while $c=1$ produces $f_{21}$. In the ladder notation of [six-loop-relation-route.md](six-loop-relation-route.md),

\[
f_2=F_1,\qquad f_{20}=F_2.
\]

Set $L=\log(zq)$ and use the canonical iterated-integral functions $\operatorname{Li}_k^{\mathfrak m}$, with $\operatorname{Li}_1=-\log(1-z)$. Their two numerators are

\[
\begin{aligned}
\Phi_1={}&2(\operatorname{Li}_2(z)-\operatorname{Li}_2(q))
-L(\operatorname{Li}_1(z)-\operatorname{Li}_1(q)),\\
\Phi_2={}&6(\operatorname{Li}_4(z)-\operatorname{Li}_4(q))
-3L(\operatorname{Li}_3(z)-\operatorname{Li}_3(q))\\
&+\tfrac12L^2(\operatorname{Li}_2(z)-\operatorname{Li}_2(q)).
\end{aligned}
\]

The motivic superscript is suppressed in the displayed polynomials only to shorten the notation. Direct path differentiation gives

\[
-\partial_z\partial_q\Phi_2=\frac{\Phi_1}{zq}.
\tag{13}
\]

The finite expression $\Phi_2$ is antisymmetric. Its formal monodromy at $0$ is trivial because $\log z+\log q$ has no jump on the anti-diagonal. At $1$, the jump of $\operatorname{Li}_k(z)-\operatorname{Li}_k(q)$ is

\[
-\frac{\mathbb L^{\mathfrak m}}{(k-1)!}
\big((\log z)^{k-1}+(\log q)^{k-1}\big).
\]

Substitution into $\Phi_2$ gives zero by the elementary cubic identity

\[
x^3+y^3-\tfrac32(x+y)(x^2+y^2)+\tfrac12(x+y)^3=0.
\]

Thus $\Phi_2$ satisfies the formal Green theorem's normalization; no numerical ladder formula is being used. Equation (13), that theorem, and the actual first-append comparison above prove the family identity

\[
\boxed{F_2^{\mathrm{can},\mathfrak m}(z,q)
=\frac{\Phi_2^{\mathfrak m}(z,q)}{z-q}.}
\tag{14}
\]

This is exactly the two-step ladder family appearing in the six-loop moment. Rational anchor reflection gives

\[
\boxed{f_{21}^{\mathrm{can},\mathfrak m}(z,q)
=F_2^{\mathrm{can},\mathfrak m}(1-z,1-q).}
\]

The reflected numerator is $-\Phi_2(1-z,1-q)$ when the denominator is written $z-q$. The graph substitution is the translation/reflection $x\mapsto1-x$ on every internal position; it preserves the four-dimensional oriented measure and interchanges the anchors.

The family comparison (14) does not yet justify inserting all its factors into the further moment $\int F_0F_1^2F_2\,d\mu$. That integration adds new joint boundary strata involving several copies of these comparisons. Nor does it identify the next alternating graphical function $f_{201}$. Those are later append/outer-integration problems, not consequences of a fiber formula alone.

## Evidence

The base identities and endpoint maps are those explicitly retained in [zigzag-base-route.md](zigzag-base-route.md). The infinity tail flags are proved in [zigzag-infinity-corner.md](zigzag-infinity-corner.md). The formal-period and coefficient interpretation is recorded in [green-coefficient-theorem.md](green-coefficient-theorem.md).

[zigzag-first-append.py](zigzag-first-append.py) checks the new coupled primitive coefficients, divided-log identity and radial Dirichlet factors. These exact checks support the algebra; the total relative homotopy and its boundary slots are the argument in this note.

The finite-anchor flag models are detailed in [zigzag-finite-corner.md](zigzag-finite-corner.md), with six separate rational checks. [zigzag-first-word.py](zigzag-first-word.py) checks the new mixed differential and monodromy polynomial in the identified ladder numerator.
