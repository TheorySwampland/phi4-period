# Angular endpoint word certificate

Date: 2026-11-15. The entry was reread in full. This is a finite exact certificate for two one-dimensional endpoint periods arising in the [angular current calculation](six-loop-angular-current.md). It does not prove the complete six-loop signed graph identity. The explicit $\pi^2$ sector is a choice of presentation, not a Galois-invariant projection.

## Period and result

Put $L=\log q$ and use the same endpoint function as in [six-loop-contour-stokes.md](six-loop-contour-stokes.md):

\[
\begin{aligned}
C(q)={}&6\operatorname{Li}_4(q)-3L\operatorname{Li}_3(q)
+\frac{L^2}{2}\operatorname{Li}_2(q)
+3L\zeta(3)-\frac12\zeta(2)L^2-6\zeta(4).
\end{aligned}
\]

Define the standard framed iterated-integral periods by

\[
J=\int_0^1
\frac{-4L^4(\operatorname{Li}_2(q)-\zeta(2))-L^6}{(1-q)^2}\,dq,
\qquad
E_\pi=-\frac13\int_0^1\frac{C(q)L^2}{(1-q)^2}\,dq.
\tag{1}
\]

All logarithms, polylogarithms, and zeta constants in their motivic versions use their standard path frames. The exact reductions are

\[
\boxed{J^{\mathfrak m}
=-352\zeta^{\mathfrak m}(6)
-144\bigl(\zeta^{\mathfrak m}(3)\bigr)^2,}
\]

\[
\boxed{E_\pi^{\mathfrak m}
=7\zeta^{\mathfrak m}(6)
+9\bigl(\zeta^{\mathfrak m}(3)\bigr)^2.}
\tag{2}
\]

Consequently

\[
J^{\mathfrak m}+16E_\pi^{\mathfrak m}
=-240\zeta^{\mathfrak m}(6),
\]

and multiplying by the specified outer Tate factor $\mathbb T=6\zeta^{\mathfrak m}(2)$ gives

\[
\boxed{\mathbb T\bigl(J^{\mathfrak m}+16E_\pi^{\mathfrak m}\bigr)
=-2400\zeta^{\mathfrak m}(8).}
\tag{3}
\]

These are identities of the separately defined path periods. Transport from the original graph periods to this angular sector belongs to the parent route and is not supplied by a numerical comparison here.

## Rational integration by parts

For $D=q\partial_q$ and any of the two numerators $F$ in (1), use $d(q/(1-q))=dq/(1-q)^2$:

\[
\int_0^1\frac{F(q)}{(1-q)^2}\,dq
=-\int_0^1\frac{DF(q)}{1-q}\,dq.
\tag{4}
\]

The boundary term is $qF/(1-q)$. At $q=0$ it is a positive power of $q$ times a finite polynomial in $\log q$. At $q=1$, the numerator for $J$ has order at least five, up to logarithms, while $C(q)L^2$ has order at least three. Thus the boundary terms have zero constant term in the canonical regular-singular endpoint expansions. This is the same finite relative Stokes convention used for the previous endpoint calculation.

The derivatives used by the script are

\[
D[-4L^4(\operatorname{Li}_2-\zeta(2))-L^6]
=-16L^3(\operatorname{Li}_2-\zeta(2))
-4L^4\operatorname{Li}_1-6L^5,
\]

\[
D[-C L^2/3]=-\frac13[(DC)L^2+2CL],
\]

with

\[
DC=3\operatorname{Li}_3-2L\operatorname{Li}_2
+\frac{L^2}{2}\operatorname{Li}_1+3\zeta(3)-\zeta(2)L.
\]

Their finite shuffle expansions give, before the final depth-two reduction,

\[
J=96[\zeta(2,4)+\zeta(5,1)]-624\zeta(6),
\tag{5}
\]

\[
\begin{aligned}
E_\pi={}&-4\zeta(2,4)-2\zeta(3,3)
+2\zeta(4,2)+4\zeta(5,1)\\
&+6\zeta(3)^2+8\zeta(2)\zeta(4).
\end{aligned}
\tag{6}
\]

Equations (5)–(6) hold with motivic superscripts as well. The convention is descending summation indices, for example $\zeta(2,4)=\sum_{n>m>0}n^{-2}m^{-4}$.

## Allowed relation

The program uses the finite word conventions already implemented in [six_loop_stokes.py](six_loop_stokes.py): $\omega_0=dq/q$, $\omega_1=dq/(1-q)$, $\operatorname{Li}_n(q)=H_{0^{n-1}1}(q)$, and shuffle regularization at the endpoints. It imports those algebra helpers without rerunning their earlier weight-eight calculation.

The weight-six relation matrix initially consists of convergent shuffle-minus-stuffle rows and duality rows. These have rank 13 on the 16 admissible words. One additional explicit regularized double-shuffle cancellation is used:

\[
\zeta(2,4)+\zeta(3,3)+\zeta(4,2)+\zeta(5,1)-\zeta(6)=0.
\tag{7}
\]

For precision, (7) is obtained by comparing the shuffle and stuffle products of $\zeta(1)$ and $\zeta(5)$:

\[
\begin{aligned}
\text{shuffle}:&\quad
\zeta(1,5)+\zeta(2,4)+\zeta(3,3)+\zeta(4,2)+2\zeta(5,1),\\
\text{stuffle}:&\quad
\zeta(1,5)+\zeta(5,1)+\zeta(6).
\end{aligned}
\]

The identical nonconvergent $\zeta(1,5)$ term cancels before the relation is admitted to the matrix. Only one leading $1$ occurs, so no higher-degree regularization correction is being suppressed. This is the standard single-letter regularized motivic double-shuffle relation, not an assignment of a numerical value to $\zeta(1)$.

Motivic double-shuffle relations are discussed in Brown, [*Depth-graded motivic multiple zeta values*, §§1.4.2 and 5](https://arxiv.org/html/1301.3053), and the geometric convergent relation in Soudères, [*Motivic double shuffle*](https://arxiv.org/html/0808.0248). The present calculation uses only the specified finite rows; it makes no completeness claim for double-shuffle relations in arbitrary weight.

With (7), the weight-six matrix has rank 14. Exact rational elimination proves (2). The final product relation

\[
\zeta^{\mathfrak m}(2)\zeta^{\mathfrak m}(6)
=\frac53\zeta^{\mathfrak m}(8)
\]

is given a separate witness using only convergent shuffle-minus-stuffle and duality rows at weight eight. This proves (3) without fitting any numerical period.

## Reproduction

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_angular_mzv.py
```

The [JSON certificate](six-loop-angular-mzv.json) retains the two directly expanded convergent word vectors and explicit rational relation multipliers for six identities: each integral's intermediate and reduced expression, their combination, and the final weight-eight product relation. Every full-vector witness residual is zero. The rank information is evidence about these finite matrices, not a test of the global graph coaction conjecture.
