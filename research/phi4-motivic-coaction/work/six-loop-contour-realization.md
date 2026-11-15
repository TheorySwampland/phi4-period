# Relative contour counterterm

Date: 2026-11-15. The entry was read in full. This continuation records an exact local relative counterterm, its canonical Tate-circle coefficient, and new finite joint-corner data for the word contour. The global comparison from the original word moment to the limiting subtracted rectangle is **not completed**. Work stopped at the end of the authorized compute batch; the remaining cut-transition slot is specified below. No numerical period-map injectivity is used.

The ordinary contour identity and its analytic boundary estimates are in [six-loop-global-contour.md](six-loop-global-contour.md). The canonical graph-to-word comparison is a separate task. This note concerns only the explicitly defined finite word model.

## Finite coefficient diagram

Use independent algebraic coordinates $R,z$, with $R>1$ on the real radial chain, and put $w=R/z$. Write $\Lambda=\mathbb L^{\mathfrak m}$ and retain the finite word realizations of the two numerators $\Phi_1,\Phi_2$. The coefficient two-form of the mixed moment is

\[
\omega=-\frac1\Lambda
\frac{\Phi_1(z,R/z)^2\Phi_2(z,R/z)}
{z(z-R/z)(1-z)(1-R/z)}\,dR\wedge dz.
\tag{1}
\]

The angular Betti circle is $|z|=\sqrt R$, with the coherent continuation used in the word moment. For a compact radial interval $1+\delta\le R\le M$ and a positive angular cutoff $e$, the deformation to the two banks of $0<z<1$ and the endpoint circles is a finite twisted-chain homotopy. It is performed in the original word system, whose relevant matrix coefficient has the proved formal monodromy cancellation. The finite word/auxiliary-path interpretation is that of [green-coefficient-theorem.md](green-coefficient-theorem.md).

Choose an endpoint collar whose radius is at most

\[
c(R)=\frac{R-1}{4(R+1)}.
\]

This stays away from $z=0$ and from the other branch point $z=R$. Its positive radius and all contour pieces are semialgebraic; adjoining the usual circle variables and the positive square-root sheet supplies their algebraic realization models. The cutoff parameter is retained, rather than identified with a numerical limit.

## Exact local gauge

Put $h=z-1$, $v=\log R$, and use the endpoint coefficients $B(v)$ and $F_0(R)=C_0(v)/(R-1)^2$ of the global contour note. The local leading forms are

\[
\Phi_1=v\log h+B(v)+h\,A_1,
\qquad
\Phi_2=C_0(v)+h\,C_1,
\]

where $A_1,C_1$ are finite regular-singular word coefficients on the collar. The rational factor in (1) has residue $-(R-1)^{-2}$, so the singular two-form is

\[
\omega_{\mathrm{sing}}
=\frac{F_0(R)}\Lambda[v\log h+B(v)]^2
\,dR\wedge\frac{dh}{h}.
\tag{2}
\]

Define the cubic word polynomial

\[
Q(R,L)=F_0(R)
\left[\frac{v^2}{3}L^3+vB(v)L^2+B(v)^2L\right]
\]

and the one-form

\[
\boxed{\eta=-\frac1\Lambda Q(R,\log h)\,dR.}
\tag{3}
\]

Then, as an identity in the finite coefficient complex,

\[
\boxed{\nabla\eta=\omega_{\mathrm{sing}}.}
\tag{4}
\]

The derivatives in $R$ wedge to zero against $dR$. Formula (3) has no division by $v=\log R$. This matters at the joint radial endpoint $R=1$.

On a cut collar, subtraction of (4) is an explicit relative-cochain change. With the convention $D(\alpha,\beta)=(\nabla\alpha,\alpha|_D-\nabla\beta)$, replacing $(\omega,0)$ by $(\omega-\nabla\eta,-\eta|_D)$ preserves its relative class. The boundary slot is part of the change. The counterterm is not discarded after making the interior form regular.

## Canonical circle polynomial

The two lateral values at $h=-a$, $a>0$, are

\[
L_\pm=\log a\pm\frac\Lambda2.
\]

The half-circle Kummer increment is $\Lambda/2$: the algebraic square map sends the corresponding half-circle to the full Tate circle, with the specified orientation. Thus the following is a finite path-composition and polynomial Stokes identity, rather than a numerical angular average:

\[
\boxed{
\frac{Q(R,L_+)-Q(R,L_-)}\Lambda
=F_0(R)\left[(v\log a+B(v))^2+\frac{v^2\Lambda^2}{12}\right].}
\tag{5}
\]

Since $\pi^{2,\mathfrak m}=-\Lambda^2/4$, the last summand is exactly the previously found $-\pi^{2,\mathfrak m}v^2/3$. The local endpoint-circle coefficient therefore has a specified realization-period interpretation.

On the real cut, differentiating the polynomial in (5) in $a$ gives the singular subtraction. In the $y$-coordinate used after $R=xy$, its coefficient is

\[
\mathcal S(x,y)=
\frac{2F_0(y)\log y\,[\log y\log(1-x)+B(\log y)]}{1-x}.
\]

The lower cut face $x=1/y$ substitutes

\[
\log y\log(1-1/y)+B(\log y)
=2(\operatorname{Li}_2(1/y)-\zeta^{\mathfrak m}(2))
\]

into (5). It gives exactly the separately framed endpoint expression $\mathcal E(y)$, including its Tate term. This calculation identifies the local counterterm and the candidate lower-face slot; it does not alone identify the full global contour complex.

## Nonzero cut transition

The primitive (3) is not single valued around $h=0$. Its monodromy is the exact polynomial

\[
\begin{aligned}
Q(R,L+\Lambda)-Q(R,L)
=\Lambda F_0(R)\bigl[&(vL+B)^2
+v\Lambda(vL+B)\\
&+v^2\Lambda^2/3\bigr].
\end{aligned}
\tag{6}
\]

This gives a nonzero one-form transition for $\eta$ on the overlap of its two cut charts. A global use of $\omega-\nabla\eta$ must retain this Čech/de Rham slot. In particular, one cannot extend the counterterm around the original angular circle, call it an exact global form in the constant coefficient system, and erase its boundary contribution.

The original moment's formal single-valuedness does not make the newly adjoined cubic Kummer primitive single valued. Enlarging the coefficient system can also make a previously closed lifted Betti circle acquire an endpoint difference in that larger system. The cut-face data in (6) is precisely what has to compensate that difference. No claim that the relevant correction object vanishes follows from the regularity of the interior form.

There is a second useful warning for a global $R$-counterterm: at $x=0$ with $R$ finite, its lateral trace (5) approaches

\[
F_0(R)\left[B(\log R)^2+\frac{\Lambda^2\log^2R}{12}\right]dR,
\tag{7}
\]

which is generally nonzero. The original angular integrand has a vanishing origin circle, but the globally extended counterterm has introduced this extra relative slot. A transition to a counterterm expressed in $y=R/z$ can cancel it; that transition and its angular cut faces must be included in the same relative diagram. Treating (7) as zero would be another unjustified shortcut.

## Exact joint-corner input

The new [joint-corner calculation](six-loop-contour-corner.md) strengthens the earlier analytic bounds. Write

\[
a=1-x=b\tau,\qquad b=y-1,
\qquad0<\tau<1/(1+b).
\]

Finite rational divided differences give exact decompositions $A=b\alpha_0+a\alpha_1$ and $C=b\gamma_0+a\gamma_1$, with logarithmically regular word coefficients and no inverse powers of $a,b,\tau$. They also give the exact identity $k-V=aT$ for $k=(\log y-\log x)/(a+b)$ and explicit unit-denominator path functions $V,T$.

After the entire subtraction is combined, the resulting two-form is

\[
(\mathcal D-\mathcal S)\,da\wedge db
=b^2\tau\,\omega_{\log},
\]

and the endpoint form is $\mathcal E(1+b)db=b^2\eta_{\log}$. Ordered rational-path flags turn the logarithms into a finite relative model. These are exact positive normal factors, not implications drawn from a numerical big-O estimate.

The same note retains the cutoff-coordinate cylinder. On the angular conversion chart, put

\[
b_R=R-1=bc,\qquad c=1-\tau(1+b),\qquad c\ge3/4.
\]

Its two counterterm values differ by an explicit finite divided difference, and the one-form boundary difference is $b^2\tau$ times a logarithmic form. Thus the local conversion from fixed $R$ to fixed $y$ has zero restriction above the angular cutoff, including the joint face $b=0$. The face $c=0$ is a separate radial boundary and is not silently included in this unit chart.

The child certificate [six_loop_contour_corner.py](six_loop_contour_corner.py) records nine passed exact checks, with [JSON output](six-loop-contour-corner.json). It supplies the local cutoff and endpoint data needed for the assembly; it does not perform that assembly.

## Further exact local formula

For future transport of the angular homotopy itself through $R=1$, the following finite word germs avoid an invalid divided-difference path across a branch point. Let $L_h=\log(1+h)$ and define

\[
J_n(h)=\operatorname{Li}_n(1+h)
+\frac{L_h^{n-1}}{(n-1)!}\log(-h),\qquad n=2,3,4.
\]

They are holomorphic word germs at $h=0$, specified by

\[
J_2(h)=\zeta^{\mathfrak m}(2)-\operatorname{Li}_2(-h),
\qquad J_n(0)=\zeta^{\mathfrak m}(n),
\]

\[
J_n'(h)=\frac{J_{n-1}(h)}{1+h}
+\frac{L_h^{n-1}}{(n-1)!h}.
\]

Each right side has a finite rational-path realization regular at the origin. For $z=1+h$, $w=1+k$, the exact triangle numerator is

\[
\Phi_1=(L_k-L_h)(\log(-h)+\log(-k))
-2(\operatorname{Li}_2(-h)-\operatorname{Li}_2(-k)).
\]

The coefficient of $\log(-h)+\log(-k)$ in $\Phi_2$ is

\[
\tfrac12 L_hL_k(L_h-L_k),
\]

and its remaining $J_n$ expression is holomorphic and antisymmetric. Both complete numerators therefore have an explicit factor $h-k$ times a logarithmically regular finite word coefficient. This factorization respects the coherent branches and avoids dividing separate polylogarithm jumps by $h-k$.

These local formulas and the new corner data have been persisted. A complete global relative word-contour theorem must still assemble (3), (6), the radial face, and the coordinate transition, including all lifted Betti coefficients. The present batch stops before that step. In particular, neither the full canonical six-loop relation nor an all-loop consequence is claimed.
