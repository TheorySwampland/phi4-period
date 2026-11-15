# One-moving-letter fibration

Date: 2026-11-15. The entry and current status were reread in full. This note gives a finite endpoint recursion for the one-moving-letter class created by the first integration of the six-loop square kernel. It retains ordinary binary $x$-HPL words and motivic MZV coefficients. No expected value of the square bulk enters the construction.

## Convention

For the binary letters use

\[
\omega_0(q)=\frac{dq}{q},\qquad
\omega_1(q)=\frac{dq}{1-q},
\qquad
H_{a v}(q)=\int_0^q\omega_a(t)H_v(t).
\]

The basepoint at zero has its standard tangential convention, so $H_0(q)=\log q$. The moving first letter uses the opposite-sign kernel

\[
\omega_a(q)=\frac{dq}{q-1/x}
=-\frac{x\,dq}{1-xq},\qquad 0<x<1.
\]

For any binary suffix $w$, define

\[
F_w(x)=\int_0^1\omega_a(q)H_w(q).
\tag{1}
\]

This outer $q$ integral is convergent for every binary suffix: the binary HPLs have only logarithmic growth at zero and one, while the moving kernel has no pole on the interval. Put $Z(w)=H_w(1)$ whenever $w$ begins in zero, using shuffle regularization at the inner tangential basepoint when necessary. This endpoint is finite; for a word consisting only of zeros, it is zero.

## Exact recursion

Let $P_i$ denote prefixing the letter $i$ to every $x$-HPL word, leaving constant MZV factors unchanged. Then

\[
\boxed{F_\emptyset=-H_1(x),}
\]

\[
\boxed{F_{0v}=-Z(0v)H_1(x)-P_0F_v,}
\qquad
\boxed{F_{1v}=(P_0+P_1)F_v.}
\tag{2}
\]

The initial value is

\[
F_w(0)=0
\tag{3}
\]

for every suffix. Equations (2)–(3) determine a finite expression in binary HPLs and MZVs at every weight. Repeated binary letters require no separate treatment. Each output term has total weight $|w|+1$, counting the HPL word and all MZV factors.

Examples are

\[
\begin{aligned}
F_0&=H_{01},\\
F_1&=-H_{01}-H_{11},\\
F_{00}&=-H_{001},\\
F_{01}&=H_{001}+H_{011}-\zeta(2)H_1.
\end{aligned}
\tag{4}
\]

## Rational Stokes derivation

Differentiate the rational moving kernel:

\[
\partial_x\left(-\frac{x}{1-xq}\right)
=-\partial_q\left(\frac{q}{1-xq}\right).
\]

For a cutoff $0<\rho<1$, integration by parts gives

\[
F_{w,\rho}'(x)
=-\frac{\rho H_w(\rho)}{1-x\rho}
+\int_0^\rho\frac{qH_w'(q)}{1-xq}\,dq.
\tag{5}
\]

The zero-endpoint term vanishes because $qH_w(q)$ has positive order, up to logarithms. If $w=0v$, the second integrand is $H_v(q)/(1-xq)$, giving

\[
F_{0v}'(x)=-\frac{Z(0v)}{1-x}-\frac{F_v(x)}{x}.
\tag{6}
\]

If $w=1v$, use the exact partial fraction

\[
\frac{q}{(1-xq)(1-q)}
=\frac{1}{1-x}
\left(\frac{1}{1-q}-\frac{1}{1-xq}\right).
\]

The coefficient of the potentially divergent $H_{1v}(\rho)$ in (5) becomes

\[
\frac{1}{1-x}-\frac{\rho}{1-x\rho}
=\frac{1-\rho}{(1-x)(1-x\rho)}.
\]

For $x$ in any compact subinterval of $(0,1)$ this has positive order in $1-\rho$, so its product with the logarithmic endpoint expansion has zero boundary class. The remaining identity is

\[
F_{1v}'(x)=\frac{F_v(x)}{x(1-x)}
=\left(\frac1x+\frac1{1-x}\right)F_v(x).
\tag{7}
\]

The cancellations in (5)–(7) are made before taking the endpoint. No divergent $H_{1v}(1)$ is assigned a value by itself.

Finally, the moving form in (1) has a factor $x$ at $x=0$, with no pole entering the $q$ interval there. Its framed boundary value is zero. Integrating (6)–(7) along the algebraic path from $0$ to $x$ gives (2). This can be read as rational Stokes on the $(x,q)$ cylinder followed by the iterated-integral product/concatenation relations. It does not infer motivic equality from a numerically solved differential equation and an unproved period-map injectivity statement.

## Interface

The reusable module [six_loop_fibration.py](six_loop_fibration.py) exposes

```python
fibrate_moving_first(suffix, convention="H")
```

The result is a dictionary

```python
{(x_word, constant_factors): Fraction(...)}
```

where `x_word` is a tuple of zero/one letters and `constant_factors` is a tuple of admissible binary MZV words. A factor `(0, 1)` denotes $\zeta(2)$; the empty tuple of factors denotes the unit. Output words and MZV factors are retained, rather than reduced to an assumed basis or numerical values.

The default `"H"` convention is the mixed convention stated above. For standard $G$-words whose binary $1$ form is $dq/(q-1)$, use `convention="G"`; the module multiplies by $(-1)^{\#1(w)}$. The moving form is $dq/(q-1/x)$ in either convention. In particular,

\[
\int_0^1\frac{H_w(q)}{1-xq}\,dq=-\frac1xF_w(x).
\]

The input suffix must be binary. Multiple moving letters or an embedded moving letter are not silently approximated; unsupported input is rejected. Higher rational poles must first be reduced by the caller's rational integration-by-parts procedure.

The companion helper `regularized_at_one(poly)` takes the tangential $x=1$ endpoint *after* this fibration and retains products of constant MZV words. It deliberately does not replace the moving letter by $1$ before the $q$ integration.

## Collision constant

The order of those endpoint operations matters. From (4),

\[
\operatorname{Reg}_{x\to1}F_1(x)=-\zeta(2),
\]

whereas replacing $a=1/x$ by $1$ before taking the regularized $q$ endpoint would give $-\operatorname{Reg}H_{11}(1)=0$. The fibration retains the nonzero collision constant automatically.

Thus (2) is the appropriate functional reduction on $0<x<1$. Any subsequent outer integration must preserve its full word expression and the caller's combined boundary cancellation. This module does not prove a graph-to-word comparison or identify the limiting relative diagram at the simultaneous corner $x=q=1$.

## Reproduction

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_fibration.py
```

The new [certificate output](six-loop-fibration.json) records three exact rational Stokes identities, the explicit examples (4), and derivative/weight bookkeeping for all 511 binary suffixes through length eight. It also checks the displayed collision constant. The proof is the finite rational derivation above; these checks substantiate the reusable implementation and do not certify the unresolved outer graph-period identity.
