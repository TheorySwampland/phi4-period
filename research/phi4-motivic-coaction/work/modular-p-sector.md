# Dilogarithm fibre in the modular p-sector

Status: an exact algebraic transformation of the p-sector fibre obtained after the first four edges. Its dilogarithmic expression and differential use the same affine edge-five alphabet as the q- and r-sectors. The grouped fibre and its relative paths must be retained when approaching the core boundary. This does not compute the modular amplitude or its full coaction. Prepared 2026-11-15; new derivation awaits review.

## Fibre identity

Use the notation of [modular-simplex-route.md](modular-simplex-route.md):

$$
m=q+r,\qquad D=ak_0=mp_0+qr,
$$

with $p_0,q,r>0$ on the positive core. The scalar notation for the actual p-sector relative fibre is

$$
F_p=\int_0^1\frac{dv}{D-qr v}
\log\frac{(D+q^2v)(D+r^2v)}{m^2Dv}.
\tag{1}
$$

The logarithm denotes its specified Kummer interval; it is not to be replaced by a bare coefficient. Set

$$
c=\frac{qr}{D},\qquad d=1-c=\frac{mp_0}{D},\qquad
\alpha=\frac qm,\qquad\beta=\frac rm.
$$

Then $0<c,d,\alpha,\beta<1$ and $\alpha+\beta=1$. Make the positive rational change $x=cv$, followed by the reversed coordinate $y=1-x$. Direct simplification gives

$$
\frac{dv}{D-qr v}=\frac{dx}{qr(1-x)},
$$

$$
\frac{(D+q^2v)(D+r^2v)}{m^2Dv}
=\frac{(1-\alpha y)(1-\beta y)}{1-y}.
$$

Consequently the complete fibre becomes

$$
F_p=\frac1{qr}\int_d^1
\frac{\log(1-\alpha y)+\log(1-\beta y)-\log(1-y)}{y}\,dy.
\tag{2}
$$

The logarithmic singularity at $y=1$ is integrable. No quadratic root has appeared.

Writing each term as its defining iterated integral gives the unreflected identity

$$
qrF_p=
\operatorname{Li}_2(1)-\operatorname{Li}_2(\alpha)
-\operatorname{Li}_2(\beta)-\operatorname{Li}_2(d)
+\operatorname{Li}_2(\alpha d)+\operatorname{Li}_2(\beta d).
\tag{3}
$$

The standard iterated-integral reflection relation

$$
\operatorname{Li}_2(\alpha)+\operatorname{Li}_2(1-\alpha)
=\operatorname{Li}_2(1)-\log\alpha\log(1-\alpha)
$$

then yields the compact expression

$$
\boxed{
F_p=\frac1{qr}\left[
\log\frac qm\log\frac rm
-\operatorname{Li}_2\!\left(\frac{mp_0}{D}\right)
+\operatorname{Li}_2\!\left(\frac{qp_0}{D}\right)
+\operatorname{Li}_2\!\left(\frac{rp_0}{D}\right)
\right].}
\tag{4}
$$

All three dilogarithm arguments in (4) lie strictly between zero and one on the positive core. Equation (3) remains an equivalent expression if reflection is not used in a chosen iterated-integral basis.

## Realization interpretation

The substitutions leading to (2) are rational over the remaining core and send the original chain interior bijectively to the stated interval. They may be transported by the common-resolution argument already used for the fixed-square model.

The logarithmic decomposition in (2) is a relation between oriented Kummer paths. It follows from path composition and multiplication on $\mathbb G_m$: the three factors in the argument of the original logarithm are retained, with their path orientations. Equation (3) integrates these same paths as length-two iterated integrals. Thus its use does not require a period-injectivity conjecture or a numerical identification of the original graph amplitude with a polylogarithmic constant.

Reflection is also an identity in the iterated-integral realization algebra. One can derive it by differentiating the defining two-letter integrals, using the shuffle identity for the product of two logarithms, and fixing the integration constant at an endpoint by the corresponding path relation. It holds for the specified real branches on $0<\alpha<1$.

These statements concern the relative fibre over the positive core. Splitting (3) or (4) into separate full core integrals is not justified by this calculation. Individual terms divided by $qr$ can have divergences at a core boundary that cancel in the grouped fibre. The sum in (2), equivalently its complete iterated-integral combination in (3), remains the transported object.

## Common affine alphabet for edge five

Let $s=\alpha_5$. In the twelve-edge core each forest polynomial $a,k_0,p_0,q,r$ is affine in $s$. Their sums $m,p_0+q,p_0+r$ are therefore affine as well. Put $B=qrF_p$. From (4),

$$
\begin{aligned}
dB={}&\log\frac rm\,d\log\frac qm
+\log\frac qm\,d\log\frac rm\\
&+\log\frac{qr}{D}\,d\log\frac{mp_0}{D}\\
&-\log\frac{r(p_0+q)}{D}\,d\log\frac{qp_0}{D}
-\log\frac{q(p_0+r)}{D}\,d\log\frac{rp_0}{D}.
\end{aligned}
\tag{5}
$$

Here $d$ may mean total differentiation on the core or just differentiation with respect to $s$. The factorization used is

$$
1-\frac{mp_0}{D}=\frac{qr}{D},\qquad
1-\frac{qp_0}{D}=\frac{r(p_0+q)}{D},\qquad
1-\frac{rp_0}{D}=\frac{q(p_0+r)}{D}.
\tag{6}
$$

The other two fibres already have the form

$$
F_q=-\frac{\operatorname{Li}_2(-q^2/D)}{qm},\qquad
F_r=-\frac{\operatorname{Li}_2(-r^2/D)}{rm}.
$$

Their differential alphabets factor through

$$
1+\frac{q^2}{D}=\frac{m(p_0+q)}{D},\qquad
1+\frac{r^2}{D}=\frac{m(p_0+r)}{D}.
\tag{7}
$$

Since $D=ak_0$, every logarithm and every logarithmic differential in (5)–(7) factors through

$$
\boxed{\{a,k_0,p_0,q,r,q+r,p_0+q,p_0+r\}.}
\tag{8}
$$

Thus all three weight-two fibres share an alphabet of affine polynomials in $s$. Treating $D$, $D-qp_0$ or $D+q^2$ as irreducible quadratics would introduce unnecessary roots. The forest identity removes them before integration.

For clarity, the rational prefactor also differentiates:

$$
dF_p=\frac{dB}{qr}-F_p\,d\log(qr).
$$

The same distinction applies to $F_q,F_r$. Formula (8) describes their logarithmic alphabet, not a claim that each complete derivative is a constant-coefficient sum of logarithmic differentials.

The next edge integration can therefore be organized in a length-at-most-three iterated-integral model over this affine alphabet, together with rational coefficients and endpoint data. Coincident affine roots and vanishing resultants require grouped formulas or local continuation; the identities above do not divide by any resultant and hold on the whole positive core. The construction of that next model belongs to the continuing edge-five calculation.

As a sign and endpoint check, 50-digit numerical integration of (1) agreed with (4) to within $2\times10^{-51}$ at $(p_0,q,r)=(1,1,1),(2,3,5),(7,2,1)$. The exact substitutions and iterated-integral relations above are the argument; this numerical check supplies no additional motivic assertion.
