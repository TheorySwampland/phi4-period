# Angular logarithm current

Date: 2026-11-15. The entry and current status were reread in full. This is a finite current and endpoint evaluation for one explicitly specified sector of the six-loop word contour. The full signed graph relation remains unproved.

The subsequent [finite square integration](six-loop-square-bulk.md) completes the residual word evaluation and proves the word-model signed relation. The open status here now concerns the canonical graph and global contour realization assembly, not an unevaluated square bulk.

The new coefficient is the angular Kummer logarithm

\[
W=\log(1-x)-\log(1-q).
\]

It was absent from the previously ruled-out radial coefficient algebra. Adding it gives an actual pole-free current for the explicit $\pi^2$ contribution from the monodromy polynomials. Combining its boundary with the corresponding endpoint arc gives

\[
\boxed{\text{explicit }\pi^2\text{ monodromy sector}
=-2400\zeta^{\mathfrak m}(8).}
\tag{1}
\]

This is a presentation-dependent decomposition of the displayed word formula, not a Galois-invariant Tate component. The functions $A,C$ used below already contain even-zeta constants. Equation (1) does not remove their other Tate dependence and does not identify the word model with the canonical graph amplitudes.

## Rational base and coefficients

In the half-rectangle of [the global word contour](six-loop-global-contour.md), replace $y$ by $1/q$. The domain is the rational triangle

\[
0<q<x<1.
\]

Write

\[
u=\log x,\quad t=\log q,\quad
b=u+t,\quad l=u-t,\quad
K=1-xq,
\]

\[
r=\frac{xq}{K^2},\qquad
R=-\frac{K}{(1-x)(1-q)}.
\]

The real triangle numerator becomes the symmetric word function

\[
A=2\bigl(\operatorname{Li}_2(x)+\operatorname{Li}_2(q)-2\zeta(2)\bigr)
+ut+lW.
\tag{2}
\]

For comparison, the ladder numerator is

\[
\begin{aligned}
C={}&6(\operatorname{Li}_4(x)+\operatorname{Li}_4(q))
-3l(\operatorname{Li}_3(x)-\operatorname{Li}_3(q))\\
&+\frac{l^2}{2}(\operatorname{Li}_2(x)+\operatorname{Li}_2(q))
+\frac{u^2t^2}{4}
-\zeta(2)(u^2+4ut+t^2)-12\zeta(4).
\end{aligned}
\tag{3}
\]

These formulas follow from the finite inversion identities for the original cut coefficients. Each displayed polylogarithm is its standard iterated-integral coefficient. No exponential coordinate change is used to define a period.

For calculation, the rational derivation

\[
\partial_l=\tfrac12(x\partial_x-q\partial_q)
\]

keeps $b$ fixed. It satisfies

\[
\partial_l A=\frac{lR}{2},\qquad
\partial_l W=\frac{R+1}{2},\qquad
\partial_l r=0.
\tag{4}
\]

The oriented measure relation is

\[
dl\wedge db=\frac{2\,dx\wedge dq}{xq}.
\tag{5}
\]

The notation $b,l$ therefore abbreviates logarithmic coefficient functions and rational one-forms $db,d l$. They are not asserted to be algebraic coordinates.

## Sector and current

Keep $A,C$ as the functions in (2)–(3), and separate only the explicit $\pi^2$ terms in the discontinuity polynomials. The raw half-triangle density for $M+16L$ in the $dl\wedge db$ convention is

\[
T_0+\pi^2 T_\pi,
\]

\[
T_0=rb\bigl[-2A^3+16RAC-(l^2-b^2)RA^2\bigr],
\qquad
T_\pi=r\bigl[2b^3A+b^3(l^2-b^2)R\bigr].
\tag{6}
\]

The divergent endpoint subtraction belongs to the $T_0$ part in this particular presentation. The $T_\pi$ integral is separately convergent.

Define

\[
\boxed{J_\pi=r\bigl[2b^3lA-b^5(2W-l)\bigr].}
\tag{7}
\]

Equations (4) imply the exact identity

\[
\partial_l J_\pi=T_\pi,
\qquad
d(J_\pi\,db)=T_\pi\,dl\wedge db.
\tag{8}
\]

Thus (7) is an actual one-form current on the rational base with finite word coefficients. Unlike the rejected $A,C$-only currents, it has no artificial $1/l$ pole on the diagonal. The additional logarithm $W$ is the mechanism that makes the integration possible.

## Endpoint transport

At the diagonal $x=q$, one has $l=W=0$, so the current is zero.

At the upper face $x=1$, the separate terms involving $W$ diverge, but the full current has a finite boundary value. Put

\[
B=A-lW=2(\operatorname{Li}_2(x)+\operatorname{Li}_2(q)-2\zeta(2))+ut.
\]

Then

\[
J_\pi=r\bigl[2b^3lB+2b^3(l^2-b^2)W+b^5l\bigr],
\qquad l^2-b^2=-4ut.
\tag{9}
\]

The only singular logarithm now has a coefficient divisible by $u=\log x$, which vanishes at $x=1$ with positive normal order. Its tangential boundary class is zero. Substituting $l=-b$ into the regular part gives

\[
J_\pi\big|_{x=1}
=r\bigl[-4b^4(\operatorname{Li}_2(q)-\zeta(2))-b^6\bigr],
\qquad q=e^b.
\tag{10}
\]

The latter expression uses $q=e^b$ only to describe the face value; the boundary form is obtained algebraically with $db=dq/q$.

On the $q=0$ boundary the factor $r$ contributes a positive power of $q$, against polynomial logarithmic growth. At the joint corner $x=q=1$, writing $a=1-x$ and $c=1-q$ gives $b=O(a+c)$, $l=O(a+c)$ and $r=O((a+c)^{-2})$. In the blowup chart $a=c\rho$, $0<\rho<1$, formula (9) is bounded by $Cc^3(1+|\log c|+\rho|\log\rho|)$, plus a term of order $c^4$. This is uniform as $a/c\to0$ because the singular angular logarithm is retained with its vanishing coefficient. The corresponding normal powers are positive on both endpoint strata. No additional corner period is introduced by this current.

Consequently the separately framed bulk coefficient is

\[
J^{\mathfrak m}
=\left[\int_0^1
\frac{-4\log^4q(\operatorname{Li}_2(q)-\zeta(2))-\log^6q}
{(1-q)^2}\,dq\right]^{\mathfrak m}.
\tag{11}
\]

All identities above can be read in the finite iterated-integral coefficient system: the primitive is $J_\pi db$, the domain boundaries are algebraic, and the zero restrictions are positive-order logarithmic terms after resolving the stated faces. This evaluates the word-model sector; it does not supply the missing original graph-to-word map.

## Finite weight-six reduction

Use the rational primitive $q/(1-q)$ in (11). Its endpoint products vanish. One obtains

\[
J^{\mathfrak m}
=\left[\int_0^1\frac{
16\log^3q(\operatorname{Li}_2(q)-\zeta(2))
+4\log^4q\operatorname{Li}_1(q)+6\log^5q}{1-q}\,dq\right]^{\mathfrak m}.
\]

Finite shuffle and path-reversal identities give

\[
J^{\mathfrak m}
=96\zeta^{\mathfrak m}(5,1)-96\zeta^{\mathfrak m}(4,2)
+96\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(4)
-720\zeta^{\mathfrak m}(6).
\]

Equivalently, by a convergent stuffle relation,

\[
J^{\mathfrak m}
=96\bigl(\zeta^{\mathfrak m}(2,4)+\zeta^{\mathfrak m}(5,1)\bigr)
-624\zeta^{\mathfrak m}(6).
\]

The exact word certificate reduces this to

\[
\boxed{J^{\mathfrak m}
=-352\zeta^{\mathfrak m}(6)-144(\zeta^{\mathfrak m}(3))^2.}
\tag{12}
\]

## Matching the endpoint arc

The previously evaluated endpoint object has the presentation

\[
E=E_0+\pi^2E_\pi,
\qquad
E_\pi=-\frac13\int_0^1
\frac{C_0(q)\log^2q}{(1-q)^2}\,dq,
\tag{13}
\]

where

\[
C_0(q)=6\operatorname{Li}_4(q)-3\log q\operatorname{Li}_3(q)
+\frac{\log^2q}{2}\operatorname{Li}_2(q)
+3\log q\zeta(3)-\frac{\zeta(2)\log^2q}{2}-6\zeta(4).
\]

The complete endpoint still contains additional even-zeta constants inside $C_0$. Equation (13) separates only the explicit circle-monodromy factor.

The same rational IBP, with $D=q\partial_q$, gives

\[
E_\pi^{\mathfrak m}
=\frac13\left[\int_0^1
\frac{(DC_0)\log^2q+2C_0\log q}{1-q}\,dq\right]^{\mathfrak m}.
\]

Its finite word expansion is

\[
\begin{aligned}
E_\pi^{\mathfrak m}={}&-4\zeta^{\mathfrak m}(2,4)
-2\zeta^{\mathfrak m}(3,3)
+2\zeta^{\mathfrak m}(4,2)+4\zeta^{\mathfrak m}(5,1)\\
&+6(\zeta^{\mathfrak m}(3))^2
+8\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(4)\\
={}&7\zeta^{\mathfrak m}(6)+9(\zeta^{\mathfrak m}(3))^2.
\end{aligned}
\tag{14}
\]

The coefficient sixteen in the graph combination is retained. Equations (12)–(14) give

\[
J^{\mathfrak m}+16E_\pi^{\mathfrak m}
=-240\zeta^{\mathfrak m}(6).
\]

Finally $\pi^{2,\mathfrak m}=6\zeta^{\mathfrak m}(2)$ and the finite even-zeta product relation give

\[
\pi^{2,\mathfrak m}\bigl(J^{\mathfrak m}+16E_\pi^{\mathfrak m}\bigr)
=-2400\zeta^{\mathfrak m}(8),
\]

which is (1). In particular, the $\zeta^{\mathfrak m}(2)(\zeta^{\mathfrak m}(3))^2$ terms from these two specified pieces cancel exactly.

## Remaining integral

For a completely explicit residual ordinary word-model target, set $\Delta(q)=\operatorname{Li}_2(q)-\zeta(2)$ and

\[
S_q(x,q)=-\frac{2C_0(q)t\,[2\Delta(q)-tW]}
{(1-q)^2(1-x)}.
\]

This is the transformed endpoint subtraction from the global contour formula. Define

\[
\begin{aligned}
\mathcal N={}&\int_{0<q<x<1}\left[
-\frac{4bA^3}{K^2}
-\frac{8butA^2+32bAC}{K(1-x)(1-q)}
-16S_q(x,q)\right]dx\,dq\\
&+64\int_0^1\frac{C_0(q)\Delta(q)^2}{(1-q)^2}\,dq.
\end{aligned}
\tag{15}
\]

The combined bulk subtraction is essential. Its convergence follows from the global word-contour result and the separate convergence of the sector evaluated here. The ordinary word-model combination is now

\[
M_{\mathrm{word}}+16L_{\mathrm{word}}
=\mathcal N-2400\zeta(8).
\]

Thus a proof of the remaining word identity would require

\[
\boxed{\mathcal N=1440\zeta(3)\zeta(5)+2400\zeta(8).}
\tag{16}
\]

Equation (16) is not established here. Its canonical use for graph amplitudes would also need the total graph-to-word comparison and the limiting tangential diagram retained in [six-loop-global-contour.md](six-loop-global-contour.md). The present calculation removes one whole explicit monodromy sector with its endpoint pairing, rather than declaring those remaining requirements solved.

## Symmetric square form

There is a further exact simplification of the residual integration domain. Denote the raw, non-explicit-$\pi^2$ part of the density in (15) by

\[
f(x,q)=-\frac{4bA^3}{K^2}
-\frac{8butA^2+32bAC}{K(1-x)(1-q)}.
\]

It is symmetric under $x\leftrightarrow q$, as are $A,C,b,ut,K$. Set $S_x(x,q)=S_q(x,q)$ from (15), and $S_y(x,q)=S_x(q,x)$. The latter subtraction is integrable on the original triangle: its potentially singular edge $q=1$ meets that triangle only at the already controlled joint corner.

Integrating this additional subtraction explicitly gives

\[
\int_{0<q<x<1}S_y(x,q)\,dx\,dq
=\int_0^1\frac{C_0(x)}{(1-x)^2}
\left[4\log x\,\Delta(x)\log(1-x)
+\log^2x\log^2(1-x)\right]dx.
\]

Indeed, after fixing $x$, only $dq/(1-q)$ and $\log(1-q)dq/(1-q)$ occur. Their finite primitives on $0<q<x$ give the displayed expression. Adding the endpoint term already present in (15) completes a square.

Put

\[
B_0(q)=2\Delta(q)+\log q\log(1-q),
\qquad
E_{\mathrm{sym}}=
\int_0^1\frac{C_0(q)B_0(q)^2}{(1-q)^2}\,dq.
\]

Then the residual has the exact ordinary word-model form

\[
\boxed{
\mathcal N=
\frac12\int_{(0,1)^2}
\bigl[f(x,q)-16(S_x(x,q)+S_y(x,q))\bigr]\,dx\,dq
+16E_{\mathrm{sym}}.
}
\tag{17}
\]

The full-square subtraction is integrable by symmetry and the global corner estimate; the separately added overlap is integrable as just explained. Thus (17) does not introduce a regularized difference of divergent integrals.

For fixed $x\in(0,1)$, its $q$ integration has the rational hyperlogarithm alphabet

\[
\{0,1,1/x\}
\]

with endpoint $1$. The moving letter $1/x$ stays outside the open integration interval. Collision divisors of this alphabet and its endpoints give only $x=0,1$ for the outer integration. This avoids the diagonal endpoint $q=x$ and the unnecessary $1-x^2$ letters that can arise from integrating the original triangle directly.

Equation (17), with the subtraction retained before partial-fraction expansion, is therefore a concrete finite word-integration target. Its complete bulk evaluation has not yet been performed.

The separate endpoint has a direct finite word certificate in [six-loop-square-endpoint.md](six-loop-square-endpoint.md). It genuinely mixes weights six, seven and eight:

\[
\begin{aligned}
E_{\mathrm{sym},6}^{\mathfrak m}
&=-42\zeta^{\mathfrak m}(6)-54(\zeta^{\mathfrak m}(3))^2,\\
E_{\mathrm{sym},7}^{\mathfrak m}
&=\frac{315}{4}\zeta^{\mathfrak m}(7)
-48\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(5),\\
E_{\mathrm{sym},8}^{\mathfrak m}
&=\frac{54}{5}\zeta^{\mathfrak m}(5,3)
-\frac{1307}{20}\zeta^{\mathfrak m}(8)
+132\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5)
-24\zeta^{\mathfrak m}(2)(\zeta^{\mathfrak m}(3))^2.
\end{aligned}
\tag{18}
\]

The lower weights arise because differentiating $B_0$ produces a rational factor $q/(1-q)$ and further pole reduction is necessary. The exact finite Stokes primitive is

\[
\frac{qC_0(q)}{1-q}
\bigl(B_0(q)^2+2B_0(q)\log q+2\log^2q\bigr),
\]

whose two endpoint restrictions vanish. The companion script retains exact word-relation witnesses for all three graded pieces. Those lower weights must cancel with the square bulk if (16) holds. They are features of this auxiliary decomposition, not new graph-period evaluations.

For precision, if $I_{\square}$ denotes the full double integral in (17), the still-unproved word identity (16) is equivalent to the following comparison target:

\[
\begin{aligned}
I_{\square,6}&=1344\zeta(6)+1728\zeta(3)^2,\\
I_{\square,7}&=-2520\zeta(7)+1536\zeta(2)\zeta(5),\\
I_{\square,8}&=-\frac{1728}{5}\zeta(5,3)
+\frac{34456}{5}\zeta(8)-1344\zeta(3)\zeta(5)
+768\zeta(2)\zeta(3)^2.
\end{aligned}
\]

All other graded components would also have to vanish. A direct integration must retain every weight it produces until that cancellation is proved, rather than impose the expected weight range in advance. This target is obtained from the desired relation and the proved endpoint value; it is not evidence for the unknown bulk value and must not be used to select its coefficients. The endpoint evaluation does not replace the missing bulk calculation or graph framing transport.

## A transverse partial current

The enlarged coefficient system also has a genuinely two-direction calculation in [six-loop-transverse-search.md](six-loop-transverse-search.md). It introduces the antisymmetric dilogarithm $D_2=\operatorname{Li}_2(x)-\operatorname{Li}_2(q)$ and displays currents $P,Q$ whose divergence extracts $16rbRAC$, with all occurrences of $H=C_b$ canceling. The exact remaining density is retained.

This current has no diagonal pole, but its $x=1$ flux has a new explicit pole. The finite-cutoff identity is useful; dropping that flux would not give a global Stokes proof. The square integration in (17) and the transverse current therefore remain distinct possible continuations, with their boundary requirements visible.

## Certificate

[six_loop_angular.py](six_loop_angular.py) checks ten exact differential, Jacobian, endpoint and IBP identities, with [output](six-loop-angular.json). [The finite MZV certificate](six_loop_angular_mzv.py) supplies six exact relation witnesses for (12), (14), and the final weight-eight even-zeta product; its [output](six-loop-angular-mzv.json) is independent of numerical fits. The [companion note](six-loop-angular-mzv.md) records the one additional weight-six relation obtained by canceling the identical divergent term in the $\zeta(1)\zeta(5)$ shuffle–stuffle formulas. It does not assume completeness of a guessed relation set.

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_angular.py
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_angular_mzv.py
```

The finite word and current arguments are new exploratory derivations and await independent review. The full six-loop signed relation and the general coaction conjecture remain unresolved.
