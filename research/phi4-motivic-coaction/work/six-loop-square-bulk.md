# Finite square integration

Date: 2026-11-15. The entry was reread in full. This note completes the direct finite word integration proposed in [the angular-current note](six-loop-angular-current.md). It does not identify the original graph period with the word model or replace the global contour realization comparison.

The calculation gives

\[
\boxed{M_{\mathrm{word}}+16L_{\mathrm{word}}
=1440\zeta(3)\zeta(5).}
\tag{1}
\]

It also gives, independently of the desired signed relation,

\[
\boxed{M_{\mathrm{word}}=
-\frac{6912}{5}\zeta(5,3)+\frac{16704}{5}\zeta(8)
-2592\zeta(3)\zeta(5).}
\tag{2}
\]

Here the words, constants, shuffle operations and tangential endpoints are finite iterated-integral objects. Their reduction identities hold as formal or motivic iterated-integral identities. The passage from the canonical graph frame to this word-contour frame is a separate task. In particular, (1)–(2) are not justified by injectivity of numerical periods.

## Input

Use exactly the symmetric square input from equation (17) of [the angular-current note](six-loop-angular-current.md):

\[
I_{\square}=\int_{(0,1)^2}
\bigl[f(x,q)-16(S_x(x,q)+S_y(x,q))\bigr]\,dx\,dq.
\tag{3}
\]

Write $u=\log x$, $t=\log q$, $b=u+t$, $l=u-t$, $K=1-xq$, $W=\log(1-x)-\log(1-q)$ and

\[
A=2(\operatorname{Li}_2(x)+\operatorname{Li}_2(q)-2\zeta(2))+ut+lW,
\]

\[
\begin{aligned}
C={}&6(\operatorname{Li}_4(x)+\operatorname{Li}_4(q))
-3l(\operatorname{Li}_3(x)-\operatorname{Li}_3(q))\\
&+\tfrac12l^2(\operatorname{Li}_2(x)+\operatorname{Li}_2(q))
+\tfrac14u^2t^2-\zeta(2)(u^2+4ut+t^2)-12\zeta(4).
\end{aligned}
\]

Then

\[
f=-\frac{4bA^3}{K^2}
-\frac{8butA^2+32bAC}{K(1-x)(1-q)},
\]

\[
S_x=-\frac{2C_0(q)t[2\Delta(q)-tW]}{(1-q)^2(1-x)},
\qquad S_y(x,q)=S_x(q,x),
\]

with $\Delta(q)=\operatorname{Li}_2(q)-\zeta(2)$ and the already fixed $C_0$ from the angular-current note. Both subtractions are expanded with the raw density. No expected coefficients of $I_{\square}$ are passed to the calculation.

The tensor shuffle expansion has 416 terms multiplying $K^{-2}$, 224 multiplying $[K(1-x)(1-q)]^{-1}$, and 36 terms in each subtraction. After exact $q$ integration and collection, only 335 ordinary $x$-word terms remain. The rational coefficients have poles only at $x=0,1$, with order at most two.

## Word convention

Let $H_w(q)$ denote a binary word with kernels

\[
\omega_0=\frac{dq}{q},\qquad
\omega_1=\frac{dq}{1-q}.
\]

Thus $H_0=\log q$, $H_1=-\log(1-q)$ and $\operatorname{Li}_n=H_{0^{n-1}1}$. Write $Z(w)$ for its shuffle-regularized endpoint at $1$. Admissible words start with $0$ and end with $1$; $Z(\emptyset)=1$. Products of constant words remain separate factors until they are shuffled at the final endpoint.

Regularization here means the constant coefficient of the exact finite logarithmic endpoint expansion. It is applied linearly to the full density. It is not a prescription for discarding finite pole-times-vanishing terms.

## Moving-letter elimination

For $0<x<1$, define

\[
F_w(x)=\int_0^1\frac{H_w(q)}{q-1/x}\,dq.
\]

This integral is ordinary and finite: the moving letter stays outside the integration path, and binary endpoint logarithms are integrable against the smooth kernel. If $P_i$ prefixes the letter $i$, the exact recursion is

\[
F_\emptyset=-H_1(x),\qquad
F_{0v}=-Z(0v)H_1(x)-P_0F_v,
\qquad
F_{1v}=(P_0+P_1)F_v.
\tag{4}
\]

The derivation, including the cancellation of the separate divergent cutoff terms in the last recursion, is in [the fibration note](six-loop-fibration.md). No moving-letter endpoint is set equal to $1$ before fibration. For example,

\[
F_1=-H_{01}-H_{11},\qquad
\operatorname{Reg}_{x=1}F_1=-\zeta(2).
\]

Setting the moving letter to $1$ first would incorrectly lose this constant.

## Rational pole reduction

For a word $w$, let $K_2(w)$ denote the regularized integral of $H_w(q)/K^2$. Rational integration by parts gives

\[
\begin{aligned}
K_2(\emptyset)&=\frac1{1-x},\\
K_2(0v)&=\frac{Z(0v)}{1-x}+\frac{F_v(x)}x,\\
K_2(1v)&=-\frac{F_v(x)}{x(1-x)}.
\end{aligned}
\tag{5}
\]

For example, the rational primitive is $1/(xK)$, and

\[
\frac1{qK}=\frac1q+\frac xK,
\qquad
\frac1{(1-q)K}=\frac1{1-x}
\left(\frac1{1-q}-\frac xK\right).
\]

The mixed kernel therefore has the endpoint formula

\[
\operatorname{Reg}\int_0^1
\frac{H_w(q)}{K(1-x)(1-q)}\,dq
=\frac{Z(1w)+F_w(x)}{(1-x)^2}.
\tag{6}
\]

The subtraction requires the double pole at $q=1$. Let $E_1(w)$ be the coefficient of $\epsilon^1\log^0\epsilon$ in $H_w(1-\epsilon)$, and put

\[
J_2(w)=\operatorname{Reg}\int_0^1\frac{H_w(q)}{(1-q)^2}\,dq.
\]

Keeping the complete endpoint of the primitive $H_w/(1-q)$ gives

\[
\begin{aligned}
J_2(\emptyset)&=-1,\\
J_2(0v)&=E_1(0v)-Z(0v)-Z(1v),\\
J_2(1v)&=E_1(1v)-J_2(v).
\end{aligned}
\tag{7}
\]

In particular, $E_1(0)=-1$. Replacing this endpoint by $Z(0)=0$ would already give the wrong finite answer for $\int\log q\,dq/(1-q)^2$.

The finite path-composition formula determines $E_1$ without an infinite expansion:

\[
H_w(1-\epsilon)
=\sum_{k=0}^{|w|}(-1)^k
H_{\overline{w[:k]}}(\epsilon)\,Z(w[k:]),
\tag{8}
\]

where the bar exchanges $0$ and $1$. Only prefixes of the form $1^a01^b$ contribute to $E_1$, and their contribution is

\[
(-1)^{a+1}\binom{a+b}{b}\,Z(w[a+b+1:]).
\tag{9}
\]

Thus (4)–(9), followed by finite shuffles, eliminate $q$ completely. There is no remaining moving-letter or two-variable integral.

## Outer endpoint

Every rational outer coefficient is of the form

\[
R(x)=\frac a{x}+\frac b{x-1}+\frac c{(x-1)^2}.
\]

The same endpoint operation then gives

\[
\operatorname{Reg}\int_0^1R(x)H_w(x)\,dx
=aZ(0w)-bZ(1w)+cJ_2(w).
\tag{10}
\]

All existing constant factors are shuffled with these endpoint words. The result contains 58 nonzero admissible MZV words: four of weight six, fourteen of weight seven, and forty of weight eight. No component of any other weight remains; this is an output of the calculation, not an imposed truncation.

The [binary endpoint module](six_loop_binary_integral.py) separately computes the finite Taylor-log jets needed for rational pole products. For the actual 335-term outer integrand, every coefficient of $\epsilon^n\log^k\epsilon$ with $n<0$ cancels literally in the admissible-word vector at both endpoints. Its [certificate](six-loop-binary-integral.json) needs no extra double-shuffle relations for those cancellations. At $x=0$, each of 64 potential pole terms is killed by its HPL jet individually. At $x=1$, 274 terms produce 2,156 scalar word contributions which cancel exactly. Remaining nonnegative powers times finite logarithms are integrable.

For the ordinary integral, the already established absolute convergence of the combined square density permits sequential integration. At every fixed $x$, the constant-term operation equals the combined ordinary $q$ integral. Equation (10) then equals its ordinary outer integral because the nonintegrable endpoint coefficients vanish. For the framed word statement, (4)–(10) are finite Stokes, path-composition and shuffle identities with tangential endpoints. The global contour-to-graph identification is not inferred from this analytic observation.

## MZV reduction

The exact reduction uses convergent shuffle–stuffle differences and word duality. At weights six and seven it also uses explicitly canceled single-$\zeta(1)$ shuffle–stuffle differences: their identical divergent word cancels before the finite relation is admitted. The calculation solves for the coordinates in stated bases and retains rational combinations of relation rows whose residuals are exactly zero. There is no numerical fit and no assumption that a proposed relation set is complete.

The three computed pieces are

\[
\begin{aligned}
I_{\square,6}&=1344\zeta(6)+1728\zeta(3)^2,\\
I_{\square,7}&=-2520\zeta(7)+1536\zeta(2)\zeta(5),\\
I_{\square,8}&=-\frac{1728}{5}\zeta(5,3)
+\frac{34456}{5}\zeta(8)-1344\zeta(3)\zeta(5)
+768\zeta(2)\zeta(3)^2.
\end{aligned}
\tag{11}
\]

Their witnesses have respectively 8, 28 and 58 nonzero relation rows. The weight-seven coefficient of $\zeta(3)\zeta(4)$ is zero.

Combining (11) with the already certified endpoint, without rerunning its evaluation,

\[
\mathcal N=\tfrac12 I_{\square}+16E_{\mathrm{sym}}
=1440\zeta(3)\zeta(5)+2400\zeta(8).
\]

The weight-six and weight-seven pieces cancel exactly. Adding the separately certified explicit $\pi^2$ monodromy sector $-2400\zeta(8)$ gives (1).

## Fourth moment

The fourth-triangle moment has the simpler symmetric input

\[
M_{\mathrm{word}}=
\frac12\int_{(0,1)^2}
\frac{-4bA^3+4\pi^2b^3A}{K^2}\,dx\,dq.
\tag{12}
\]

There is no mixed $F_0$ pole and no endpoint subtraction in (12). Substituting $\pi^2=6\zeta(2)$ and including the factor $1/2$ before tensor expansion gives 430 input terms. The same engine gives 133 ordinary $x$-word terms and then 38 MZV words, all of weight eight. The reduction witness has 58 nonzero relation rows and yields (2), with zero coefficient of $\zeta(2)\zeta(3)^2$. The [separate moment endpoint certificate](six-loop-fourth-moment-endpoint.json) also has literal cancellation: all 62 potential simple-pole terms at $x=0$ vanish individually, and 239 scalar contributions from 71 potential pole terms at $x=1$ cancel exactly.

Consequently the word-model ladder moment is

\[
L_{\mathrm{word}}=
\frac{432}{5}\zeta(5,3)-\frac{1044}{5}\zeta(8)
+252\zeta(3)\zeta(5).
\tag{13}
\]

Equation (13) uses (1) and the independently integrated (2). It is not a separate integration of the ladder density.

## Reproduction

* [six_loop_square_bulk.py](six_loop_square_bulk.py) implements the tensor input and equations (4)–(10); [its output](six-loop-square-bulk.json) retains all 335 outer terms and the complete 58-word vector.
* [six_loop_square_bulk_reduce.py](six_loop_square_bulk_reduce.py) computes the MZV basis coordinates and exact relation witnesses; [its output](six-loop-square-bulk-reduce.json) gives all three grades.
* [six_loop_fibration.py](six_loop_fibration.py), [its proof](six-loop-fibration.md), and [its output](six-loop-fibration.json) give the moving-letter recursion.
* [six_loop_binary_integral.py](six_loop_binary_integral.py), [its proof](six-loop-binary-integral.md), and [its output](six-loop-binary-integral.json) retain rational endpoint jets and the actual outer endpoint cancellations.
* [six_loop_word_relation.py](six_loop_word_relation.py) reads the existing certificates and assembles the final signed relation and both moment values in [six-loop-word-relation.json](six-loop-word-relation.json).
* [six_loop_fourth_moment.py](six_loop_fourth_moment.py) independently inputs (12); [its word vector](six-loop-fourth-moment.json) and [its reduction witness](six-loop-fourth-moment-reduce.json) give (2).

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_square_bulk.py
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_square_bulk_reduce.py
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_fourth_moment.py
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_square_bulk_reduce.py research/phi4-motivic-coaction/work/six-loop-fourth-moment.json
```

This is a new finite derivation and awaits independent review. It closes the explicit word-model integration gap. The total graph-to-word comparison and the global limiting contour diagram remain separate requirements for promoting it to the canonical graph relation.
