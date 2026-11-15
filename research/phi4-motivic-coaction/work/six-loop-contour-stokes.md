# Six-loop contour Stokes calculation

Date: 2026-11-15. The entry and current status were reread. This batch gives two concrete results: an exact motivic MZV evaluation of the separately defined endpoint period, and an obstruction to a rational radial current using only the existing triangle and ladder functions. The signed graph relation remains unresolved. The new derivations await review.

## Endpoint period

The local arc analysis in [six-loop-kernel.md](six-loop-kernel.md) produces a one-dimensional endpoint expression. Set $q=1/y$, $L=\log q$, and define

\[
\begin{aligned}
C_0(q)={}&6\operatorname{Li}_4(q)-3L\operatorname{Li}_3(q)
+\frac{L^2}{2}\operatorname{Li}_2(q)
+3L\zeta(3)-\frac12\zeta(2)L^2-6\zeta(4),\\
H(q)={}&4\bigl(\operatorname{Li}_2(q)-\zeta(2)\bigr)^2
-2\zeta(2)L^2.
\end{aligned}
\]

Define $E^{\mathfrak m}$ directly by expanding these functions and constants into their standard motivic iterated-integral frames and integrating

\[
E=\int_0^1\frac{C_0(q)H(q)}{(1-q)^2}\,dq.
\tag{1}
\]

This is an independently specified framed path period. Its identification with the complete boundary contribution of the graph contour still requires the global contour transport left open in the previous note. The calculation here establishes

\[
\boxed{
\begin{aligned}
E^{\mathfrak m}={}&\frac{108}{5}\zeta^{\mathfrak m}(5,3)
-\frac{1041}{5}\zeta^{\mathfrak m}(8)
-72\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5)\\
&+162\zeta^{\mathfrak m}(2)\bigl(\zeta^{\mathfrak m}(3)\bigr)^2.
\end{aligned}}
\tag{2}
\]

The convention is $\zeta(5,3)=\sum_{n>m>0}n^{-5}m^{-3}$. Neither (2) nor the presence of its Tate terms asserts that $E^{\mathfrak m}$ is a primitive φ⁴ amplitude.

## Finite integration by parts

Use $D=q\partial_q$. Direct differentiation gives

\[
\begin{aligned}
DC_0={}&3\operatorname{Li}_3(q)-2L\operatorname{Li}_2(q)
+\frac{L^2}{2}\operatorname{Li}_1(q)
+3\zeta(3)-\zeta(2)L,\\
DH={}&8\bigl(\operatorname{Li}_2(q)-\zeta(2)\bigr)
\operatorname{Li}_1(q)-4\zeta(2)L.
\end{aligned}
\tag{3}
\]

Since $d(q/(1-q))=dq/(1-q)^2$, relative Stokes gives

\[
\boxed{E=-\int_0^1
\frac{(DC_0)H+C_0(DH)}{1-q}\,dq.}
\tag{4}
\]

The boundary term is $qC_0H/(1-q)$. At $q=0$ it has a positive factor $q$ multiplying a finite polynomial in $\log q$ and analytic power series, so its regularized boundary class is zero. At $q=1$, with $\epsilon=1-q$,

\[
C_0(q)=-6\zeta(3)\epsilon+O(\epsilon^2\log^k\epsilon),
\qquad
H(q)=O(\epsilon^2\log^2\epsilon).
\]

Thus the boundary term has positive order at least two in $\epsilon$ and again has zero regularized boundary class. These are identities of the canonical regular-singular iterated-integral expansions: the constant term vanishes because of the displayed positive power, rather than by an assumed injectivity of numerical periods. Expanding the logarithms and polylogarithms into their rational path integrals realizes this operation as the connecting-map/Stokes relation of the formal-period framework in [canonical-lift-source.md](canonical-lift-source.md).

The integrand in (4) is a finite polynomial in polylogarithms, $\log q$, and motivic zeta constants. It is integrable at both ends. At $q=1$, its apparent $1/(1-q)$ residue cancels in the complete expression. No divergent summand is assigned a numerical value independently.

## Exact word reduction

Use the alphabet $\omega_0=dq/q$, $\omega_1=dq/(1-q)$ and write

\[
\operatorname{Li}_n(q)=H_{0^{n-1}1}(q),\qquad
\log q=H_0(q).
\]

Products are expanded by finite shuffle. Integration in (4) prefixes a letter $1$. At the endpoint, eliminate trailing $0$ and leading $1$ letters using the shuffle regularizations $H_0(1)=H_1(1)=0$. For example, the shuffle of a word with a single zero expresses its trailing-zero occurrence in terms of words with fewer trailing zeros; the analogous leading-one recursion terminates. This applies to the complete convergent combination in (4).

The script [six_loop_stokes.py](six_loop_stokes.py) implements these recursions over $\mathbb Q$ and produces 30 nonzero convergent words of total weight eight. Zeta constants multiplying a path word are then combined at the endpoint using another finite shuffle. The full 30-term coefficient vector is retained in [six-loop-contour-stokes.json](six-loop-contour-stokes.json).

For the reduction to (2), the script generates only:

* Convergent shuffle-minus-stuffle relations for two admissible indices whose weights add to eight.
* Duality relations obtained by reversing a word and exchanging $0$ with $1$.

No stuffle relation involving $\zeta(1)$ is used. These are motivic relations; a geometric proof of the convergent double-shuffle identities is given by Soudères, [*Motivic double shuffle*](https://arxiv.org/html/0808.0248). The endpoint regularization above uses the shuffle/iterated-integral structure, separately from the convergent stuffle relations.

There are 64 admissible weight-eight indices. The generated relation matrix has rank 60. Reducing the endpoint vector and the four displayed expressions in (2) gives the rational coefficients

\[
(108/5,\ -1041/5,\ -72,\ 162).
\]

The JSON also retains explicit rational multipliers of the generated shuffle-minus-stuffle and duality rows whose sum equals the endpoint vector minus the right side of (2). The script checks that full vector equality exactly, with zero residual. This is a finite identity derived from known relations. It uses neither numerical fitting nor a claim that these relations generate every possible motivic MZV relation.

## Radial-current obstruction

For the uncorrected cut bulk, use

\[
l=u+v,\qquad b=u-v,\qquad
r(b)=\frac{xy}{(x-y)^2},\qquad
R=A_{uv},
\]

where $A,C$ are the cut triangle and ladder numerators from the previous note. The already established differential identities give

\[
\partial_lA=\frac l2R,
\qquad
\partial_lC=-\frac l4A.
\tag{5}
\]

The factor $r(b)b$ is independent of $l$. After removing that factor, the bulk density for $m+16\ell$ is

\[
T=-2A^3+2\pi^2b^2A+16RAC
-(l^2-b^2)R(A^2-\pi^2b^2).
\tag{6}
\]

Consider a current $J$ rational in $A,C$ with coefficients rational in $l,b,\pi^2$, and require its derivative identity to follow by coefficient matching in the free differential algebra defined by (5). This precisely specifies the ansatz: it does not assume that the actual polylogarithmic functions have no further functional relations, and it does not allow a transverse current or additional primitives.

Matching the coefficient of the formal symbol $R$ forces

\[
\begin{aligned}
J={}&\frac{16A^2C}{l}
-\frac{2(l^2-b^2)A^3}{3l}
+\frac{2\pi^2b^2(l^2-b^2)A}{l}
+K(l,b,C).
\end{aligned}
\tag{7}
\]

Here $K$ is independent of $A$. The derivative of the first three terms minus $T$ is exactly

\[
\frac{2A}{3l^2}
\left[-A^2b^2-4A^2l^2-24AC+3\pi^2b^4\right].
\tag{8}
\]

In particular, the coefficient of $A^2C$ is $-16/l^2$. But the derivative of $K$ is $K_l-(lA/4)K_C$, which has degree at most one in $A$ and cannot cancel that coefficient. Therefore no current in the stated rational radial ansatz can produce (6) using only (5).

This is a proof of an ansatz obstruction, not a proof that no Stokes identity exists for the actual functions. It already holds on the patch $l\neq0$; allowing a spurious pole at $l=0$ does not fix it. A two-direction current, additional functional identities, or new iterated integrals can evade the obstruction.

Adjoining a primitive with derivative $A$ still cannot supply the missing quadratic coefficient. A natural next enlargement contains a function with derivative $A^2$, which has iterated-integral weight five. In radial coordinates it can be written explicitly as a path integral of the squared triangle numerator, with the parameter-dependent alphabet $\{0,q,q^{-1}\}$. Computing its boundary and its transverse derivatives is a concrete alternative to repeating the failed $A,C$-only radial ansatz.

## Remaining zero

The endpoint expression is not a pure multiple of $\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5)$. Its depth-two and Tate terms must be retained in any comparison with the graph bulk.

If the endpoint-corrected contour transport is completed, and $B_{\mathrm{reg}}$ denotes the bulk part of $m+16\ell$ after the explicit subtraction in the previous note, the desired signed identity would require

\[
\begin{aligned}
B_{\mathrm{reg}}^{\mathfrak m}={}&
-\frac{1728}{5}\zeta^{\mathfrak m}(5,3)
+\frac{16656}{5}\zeta^{\mathfrak m}(8)
+2592\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5)\\
&-2592\zeta^{\mathfrak m}(2)
\bigl(\zeta^{\mathfrak m}(3)\bigr)^2.
\end{aligned}
\]

This is a target obtained by subtracting $16E^{\mathfrak m}$ from the already fixed right side $12P_3P_4=1440\zeta^{\mathfrak m}(3)\zeta^{\mathfrak m}(5)$. It is not an evaluation of that bulk. The needed zero combination, global contour comparison, and transport of the cut ladder expressions to the original graph frames remain open in this branch.

## Reproduction

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_stokes.py
```

The command verifies (8), the forced $A^2C$ coefficient, and the complete rational relation witness for (2). It writes [six-loop-contour-stokes.json](six-loop-contour-stokes.json). Its successful run is evidence for the stated finite algebra, not for the unresolved signed graph identity.
