# Canonical six-loop moment comparison

Date: 2026-11-15. This note transports the actual triangle comparison through a fourth moment and through the external triangle factors of the mixed moment. It keeps the parameter-cylinder homotopy and its boundary faces. The two-step ladder comparison inside the mixed moment is a separate moving Green calculation, identified below. New derivations await review.

## Angular framing

Use the canonical rational moment identities from [six-loop-relation-route.md](six-loop-relation-route.md). Write

\[
\mathbb L=\mathbb L^{\mathfrak m},\qquad
\mathbb T=-\mathbb L^2/4,
\qquad g_j(z,q)=(z-q)F_j(z),\qquad q=\bar z.
\]

For a rotationally invariant rational graph family, the angular pushforward is

\[
\left[\int_{\mathbb R^4} f(z)\,\frac{d^4z}{\mathbb T}\right]^{\mathfrak m}
=\frac1{\mathbb L}
\left[\int_{\mathfrak H}(z-q)^2 f(z,q)\,dz\wedge dq\right]^{\mathfrak m},
\tag{1}
\]

where $\mathfrak H$ is the upper anti-diagonal chain. Each inner graph factor remains its actual labeled rational integral.

For the normalization, write the four-vector as $(s,\eta)$, $r^2=N(\eta)$, and $z=s+ir$, $q=s-ir$. The algebraic latitude interval and circle give the sphere period $2\mathbb L/i$. Moreover

\[
(z-q)^2dz\wedge dq=8i r^2ds\wedge dr.
\]

Combining these identities with $\mathbb T=-\mathbb L^2/4$ gives exactly (1). There is no fitted normalization. The algebraic Householder rotation of every inner transverse variable, and its finite square-root charts, are the ones in [the canonical angular append construction](zigzag-canonical-route.md). Its determinant is one, and its parameter differentials wedge to zero against the full outer volume. The collapsed sphere faces are retained in the relative boundary of the common proper model. One can work over $\mathbb Q(i)$ for the displayed coordinates; conjugation and the finite-cover trace descend the comparison of the original rational frames.

Consequently, with $\delta=z-q$,

\[
M^{\mathfrak m}=\frac1{\mathbb L}
\left[\int_{\mathfrak H}\frac{g_1^4}{\delta^2}\,dz\wedge dq\right]^{\mathfrak m},
\qquad
L^{\mathfrak m}=\frac1{\mathbb L}
\left[\int_{\mathfrak H}
\frac{g_1^2g_2}{\delta(1-z)(1-q)}\,dz\wedge dq\right]^{\mathfrak m}.
\tag{2}
\]

The equalities define the actual total rational coefficient periods. They do not yet replace any $g_j$ by a polylogarithm.

## Weighted base homotopy

Let $g$ denote the actual triangle numerator, and let

\[
G=2(\operatorname{Li}_2(z)-\operatorname{Li}_2(q))
-\log(zq)(\operatorname{Li}_1(z)-\operatorname{Li}_1(q))
\]

carry its finite word frame. The [base comparison](zigzag-base-route.md) and [first-append construction](zigzag-first-append.md) retain the cylinder

\[
a=\tfrac12+\lambda(z-\tfrac12),\qquad
b=\tfrac12+\lambda(q-\tfrac12),
\]

and a closed relative one-form

\[
\theta=f_\beta\,d\beta+P_\lambda\,d\lambda
=d_{\beta,\lambda}H.
\tag{3}
\]

Here $H$ is the specified finite rational-path tail, not an antiderivative inferred from numerical values. Its primary endpoint slots are

\[
H|_{\lambda=0}=0,\qquad H|_{\beta=\infty}=0,
\qquad H|_{\beta=0}=-G(a,b).
\tag{4}
\]

The $\lambda=1$ face gives the original $g$ integral. The remaining $\beta=0$ face is the word cylinder, whose initial value is the algebraic diagonal zero.

Suppose $\Omega$ is a top outer two-form with other labeled graph or word coefficients, independent of $\beta,\lambda$. In their finite auxiliary complexes,

\[
d(\Omega H)=\Omega\wedge\theta.
\tag{5}
\]

All outer-coordinate terms in $dH$ wedge to zero. The differential of the other coefficient representatives is likewise zero in the total coefficient complex after wedging the top outer form. Thus (5) is a total cochain homotopy, including the auxiliary-path faces of those other factors.

The needed boundary criterion is concrete here. After a common normal-crossing resolution, require $\Omega$ to have strictly positive logarithmic normal order at each outer puncture and the real-axis boundary. The tail $H$ must be logarithmically regular, with its primary slots (4) retained, on the joint cylinder/outer compactification. Then $\Omega H$ and its logarithmic differential have zero restrictions on every extra outer boundary component. On further joint blowups, pullback preserves both regularity and the positive power of the outer boundary ideal. This criterion controls the homotopy slot as well as the compared cocycle.

The required regularity of this particular $H$ is supplied by the explicit [infinity flags](zigzag-infinity-corner.md) and [finite anchor flags](zigzag-finite-corner.md). At infinity the chart $\lambda=r\ell$ has an order-zero transition; $H$ does not vanish there by itself. Its finite-$\ell$ primitive retains the word-side slot, and its endpoints are controlled by the tail flags. At each internal anchor collision $a=b=0$ or $1$, those flags give positive internal order and no inverse normal power. At apparent divisors $(\beta+a)(\beta+b)=0$, the complete divided logarithm removes the apparent pole. These statements are actual rational auxiliary-form calculations, not estimates of evaluated periods.

## Factors carried by the other triangles

For both the actual numerator $g$ and the word numerator $G$, the following normal factors are available in their finite relative models:

\[
\begin{array}{c|c}
\text{Outer chart}&\text{Numerator factor}\ \hline
z=c+\rho u,\ q=c+\rho/u,\ c=0,1
&\rho(u-u^{-1})\ \text{times logarithmically regular coefficients},\\
z=u/r,\ q=1/(ur)
&r(u-u^{-1})\ \text{times logarithmically regular coefficients}.
\end{array}
\tag{6}
\]

These factors also hold at angular endpoints $u=\pm1$. Away from the two anchors, the real-axis factor is exactly $z-q$.

For the actual triangle at zero, put $\beta=\rho x$ in its divided-log model. The full numerator form becomes

\[
\rho(u-u^{-1})
\frac{dx\,ds}{x(1-\rho u)(1-\rho/u)
 +\rho s(x+u)(x+u^{-1})}.
\tag{7}
\]

The finite small, middle and inverted-large flags from the preceding notes make the coefficient logarithmically regular while retaining the displayed factor. This includes every simultaneous $\beta$ scale. At one, $\beta=t/(1-t)$ gives a unit denominator times

\[
\rho(u-u^{-1})\left[-2\log\rho-\log t-\log(1-t)
 +\log(\text{positive unit})\right]dt.
\]

Ordered rational logarithm paths give the corresponding finite normal form. These are statements about the unintegrated auxiliary forms used in the tensor product.

Infinity follows also from the exact rational substitution $\beta=(zq)t$. It gives

\[
g(z,q)=-g(1/z,1/q)
\tag{8}
\]

with the same positive logarithm path. The log argument and the rational density transform identically, including orientation. For the finite word model, the same identity follows from the finite polylogarithm inversion relations. At zero and one its standard word expansion, with the explicit antisymmetric factor, has precisely the forms in (6).

At a non-anchor point of the real axis, the divided-log expression for the actual graph is $(z-q)$ times a regular auxiliary form. On the word side, formal diagonal vanishing and the regular word connection give the same factor through a finite divided-difference path. Thus the apparent poles $1/(z-q)$ and $1/(z-q)^2$ in (2) are canceled before any relative boundary is discarded.

## Fourth moment

Use the finite tensor telescoping identity

\[
g^4-G^4=(g-G)\sum_{j=0}^3g^jG^{3-j}.
\tag{9}
\]

Each summand is represented by independent labeled auxiliary chains. There is no division by a symmetry factor. The comparison weight for that summand is

\[
\Omega_j=\frac{g^jG^{3-j}}{(z-q)^2}\,dz\wedge dq.
\tag{10}
\]

Writing $U=u-u^{-1}$ and stripping only the logarithmically regular coefficients from (6), its exact normal factors are

\[
\Omega_j=-\frac{2\rho^2U}{u}\,d\rho\wedge du
\quad(c=0,1),
\qquad
\Omega_j=\frac{2r^2U}{u}\,dr\wedge du
\quad(\infty).
\tag{11}
\]

They have logarithmic normal degree three. On a real-axis chart $z=x+iy$, $q=x-iy$, the remaining factor is $4y\,dx\wedge dy$ times regular coefficients. At intersections, the displayed radial and angular factors occur together; the common finite flag resolution keeps them. Tensoring the three auxiliary models introduces only logarithmic forms, so it cannot remove their positive outer orders.

The criterion following (5) therefore applies to every summand of (9), including the former $\lambda\sim r$ transition and its angular/parameter endpoints. Stokes on the actual total diagram identifies its graph and word slots. Hence

\[
\boxed{
I_{6,4}^{\mathfrak m}
=\frac1{\mathbb L}
\left[\int_{\mathfrak H}
\frac{G(z,q)^4}{(z-q)^2}\,dz\wedge dq\right]^{\mathfrak m}.}
\tag{12}
\]

This is the canonical fourth-triangle moment in the finite word model. It is not an inference from the equality of the corresponding numerical functions. A contour evaluation of the right side still has to preserve its own relative boundary.

## External factors in the mixed moment

Let $G_2=\Phi_2$ be the word numerator of the two-step ladder, with its canonical family comparison proved in the first-append note. Its explicit formula is

\[
\Phi_2=6(\operatorname{Li}_4(z)-\operatorname{Li}_4(q))
-3\log(zq)(\operatorname{Li}_3(z)-\operatorname{Li}_3(q))
+\tfrac12\log^2(zq)(\operatorname{Li}_2(z)-\operatorname{Li}_2(q)).
\]

Its finite word normal factors are again those in (6); at one its quotient by $z-q$ is even regular with value $6\zeta^{\mathfrak m}(3)$. At zero and infinity only the finite logarithm degree increases. The needed inversion identity is the finite ladder polylogarithm inversion identity, retaining the paired branches.

Once the actual ladder slot has been transported to this word slot inside the mixed moment, each of the two remaining triangle comparisons has outer weight

\[
\Omega_{\mathrm{ext}}=
\frac{g_{\mathrm{other}}\,\Phi_2}
{(z-q)(1-z)(1-q)}\,dz\wedge dq,
\]

where the other triangle can be actual or already a word. Its normal factors are

\[
\begin{array}{c|c|c}
\text{Point}&\text{Differential normal order}&\text{Logarithmic normal degree}\\ \hline
0&\rho^2d\rho&3\\
1&d\rho&1\\
\infty&r^2dr&3.
\end{array}
\tag{13}
\]

Each retains the angular zero $u-u^{-1}$. In particular, the explicit $F_0$ pole at one does not destroy positive logarithmic order. The same homotopy (5) consequently transports these two external triangle factors. This establishes their contribution to the total mixed-moment comparison, conditional only on the separately identified ladder slot below.

## Moving ladder slot

Replacing the actual $g_2$ in (2) requires carrying the first-append diagram through the outer weight

\[
\Omega_L(z,q)=
\frac{g_1(z,q)^2}{(z-q)(1-z)(1-q)}\,dz\wedge dq.
\tag{14}
\]

Its separate outer degrees are exactly (13). In the opened append, the inner source is multiplied by the retained Dirichlet logarithm and the anchor denominator $1/(w\bar w)$. A simultaneous cluster of $w,z$ at either real anchor has logarithmic degree

\[
2\cdot2-2+1=3>0:
\]

the two area forms contribute four, the one vanishing anchor denominator contributes minus two, and the two external triangle numerators divided by $z-q$ contribute one. The Dirichlet logarithm is scale invariant on this joint cluster and contributes only logarithmic diagonal terms. These counts use the actual unintegrated triangle flags, so the other auxiliary endpoints are included. Infinity is treated by the same rational inversion as in (8).

This identifies the precise weight required of the moving Green comparison. The new total primitive must retain its central $w=z$ circle, rather than declaring that face to vanish. The moving-point branch is supplying that primitive and its joint boundary map. Until that diagram is assembled with (14), this note claims (12) and the external-factor transport (13), not an unconditional canonical identity for $I_{6,3}$.

## Certificate and scope

[six_loop_moment_comparison.py](six_loop_moment_comparison.py) checks the exact angular normalization, triangle inversion density and log argument, tensor telescoping, and the normal prefactors (11)–(13). All ten checks pass; [the retained output](six-loop-moment-comparison.json) separates this algebra from the relative-cochain proof.

The preceding weighted homotopy resolves the fourth moment's actual graph-to-word boundary comparison. It does not prove a numerical-to-motivic principle for arbitrary integrands. The mixed ladder's moving contraction and the limiting contour diagram remain explicitly separate steps.
