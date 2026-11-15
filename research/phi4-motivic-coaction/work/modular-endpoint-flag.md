# Exact normal factor at the modular endpoint

Status: an exact finite local flag calculation for the joint fifth/sixth endpoint and the auxiliary-square corners. On the coefficient-unit locus it gives an explicit factor of $\epsilon=1/\alpha_6$ in relative logarithmic top forms. This is stronger than numerical decay, but the comparison and incidence map to the normalized word endpoint, including degeneration of the remaining core coefficients, has not been assembled. The stronger endpoint status remains withheld.

Prepared 2026-11-15. This develops the mechanism proposed by the root agent, using only the retained sparse coefficients. No graph forest enumeration is repeated.

## Exact leading cancellation

Write $p=p_0$, $k=k_0$ for the four-edge core polynomials, and let

$$
D=ak=mp+qr,\qquad m=q+r,\qquad
\alpha=q/m,\quad\beta=r/m,\quad\delta=qr/D.
$$

Then $\alpha+\beta=1$ and the exact motivic Euler relation gives

$$
\log\alpha\log\beta-\zeta^{\mathfrak m}(2)
+\operatorname{Li}_2^{\mathfrak m}(\alpha)
+\operatorname{Li}_2^{\mathfrak m}(\beta)=0.
\tag{1}
$$

Here the dilogarithms and logarithms carry the same real iterated-integral paths as [modular-p-sector.md](modular-p-sector.md). Thus the apparent constant term of $B_p$ as $\delta\to0$ cancels in the realization algebra, not merely after taking periods.

More usefully, the whole grouped expression has the positive rational model

$$
\begin{aligned}
B_p
&=\int_0^\delta
\frac{\log(1+\alpha\beta(1-v)^2/v)}{1-v}\,dv\\
&=\delta\alpha\beta\int_{[0,1]^2}
\frac{1-\delta y}{\delta y+u\alpha\beta(1-\delta y)^2}\,dy\,du.
\end{aligned}
\tag{2}
$$

It follows either from the p-sector path substitution or from (1) followed by a divided logarithm. The elementary numerator identity is

$$
(\beta+\alpha v)(\alpha+\beta v)
=v+\alpha\beta(1-v)^2.
$$

Similarly,

$$
B_q=x_q\int_{[0,1]^2}\frac{du\,dv}{1+x_quv},
\qquad x_q=\frac{q^2}{D},
\tag{3}
$$

and likewise for $r$. These are finite rational representations of the original relative fibres, retaining the collapsing paths.

## Uniform compact chart

Set

$$
\epsilon=1/\alpha_6,\qquad \xi=1/(1+\alpha_5).
$$

For $\ell\in\{a,q,r,m\}$ the absence of a mixed $\alpha_5\alpha_6$ term gives

$$
\ell=\ell_{00}+\alpha_5\ell_{01}+\alpha_6\ell_{10},
$$

and hence

$$
L=\epsilon\xi\ell
=\xi\ell_{10}+\epsilon(1-\xi)\ell_{01}
+\epsilon\xi\ell_{00}.
\tag{4}
$$

For $k$, including its mixed term,

$$
K=\epsilon\xi k
=(1-\xi)k_{11}+\xi k_{10}
+\epsilon(1-\xi)k_{01}+\epsilon\xi k_{00}.
\tag{5}
$$

Use $A,Q,R,M$ for the rescalings of $a,q,r,m$. All the coefficient blocks in (4)–(5) are nonzero positive polynomials in the remaining core variables. Their exact monomial counts, extracted from the retained data, include

| Polynomial | $(00)$ | $(01)$ | $(10)$ | $(11)$ |
| --- | --- | --- | --- | --- |
| $a$ | 83 | 101 | 101 | 0 |
| $q$ | 48 | 48 | 84 | 0 |
| $r$ | 46 | 82 | 46 | 0 |
| $m$ | 94 | 130 | 130 | 0 |
| $k$ | 30 | 66 | 64 | 130 |

Here $(01)$ means the coefficient of $\alpha_5$ and $(10)$ that of $\alpha_6$. No all-one specialization is used to infer positivity: each block's sparse coefficients are nonnegative and its support is nonempty.

Thus $K$ is a positive unit near $(\epsilon,\xi)=(0,0)$, whereas $A,Q,R,M$ have the common monomial order $\epsilon+\xi$. Blow up that corner using the two real sectors

$$
\epsilon=\xi v\quad\text{or}\quad\xi=\epsilon v,
\qquad0\leq v\leq1.
\tag{6}
$$

In the first sector $A/\xi,Q/\xi,R/\xi,M/\xi$ are positive units; in the second their quotients by $\epsilon$ are positive units. Consequently $\delta=QR/(AK)$ and $x_q=Q^2/(AK)$ have order $\xi$ or $\epsilon$ respectively. The factors $\alpha,\beta,1-\delta y$ remain positive units on these compact local charts. For the last factor, use $1-\delta=mp/D$ and the positive leading coefficient of the rescaled $p$.

## Normalized density

Let $\rho=F_{07}(c_1\alpha_6+c_0)$ as in [modular-sixth-transport.md](modular-sixth-transport.md), and put $H=F_{07}(c_1+\epsilon c_0)$. The factor $H$ has no normal pole; no sign or nonvanishing assumption on $F_{07}$ is needed for the order calculation.

Since $d\alpha_5=-d\xi/\xi^2$, the normalized density $N=\rho\mathcal F_5$ is, up to the orientation reversal, given by

$$
\epsilon H\frac{\delta}{M^2}\,d\xi
\int_{[0,1]^2}
\frac{1-\delta y}{\delta y+u\alpha\beta(1-\delta y)^2}\,dy\,du
\tag{7}
$$

for the p-sector. The q-sector is

$$
\epsilon H\frac{Q}{MAK}\,d\xi
\int_{[0,1]^2}\frac{du\,dv}{1+x_quv},
\tag{8}
$$

and the r-sector is analogous. These are exact rational identities with inherited relative paths.

In the chart $\epsilon=\xi v$, the normal prefactor in (7) or (8) is $v\,d\xi$ times a positive unit, namely $\epsilon\,d\log\xi$ times that unit. In the other chart it is $\epsilon\,dv$ times a positive unit. Thus q and r already have an explicit positive normal factor in the relative logarithmic complex.

## Finite p-corner flag

After (6), the remaining p-sector denominator has one of the monomial types

$$
u+\xi y\quad\text{or}\quad u+\epsilon y,
$$

with positive-unit coefficients. Such coefficients remain units under the following flag maps and do not change their normal orders.

In the first chart, the relevant form has type

$$
\epsilon\,\frac{d\xi}{\xi}\wedge
\frac{dy\wedge du}{u+\xi y}.
$$

Resolve $(u,\xi)$:

| Sector | Substitution | Resulting form type |
| --- | --- | --- |
| $u\geq\xi$ | $\xi=uz$ | $\epsilon\,d\log z\wedge d\log u\wedge dy$ times a unit |
| $u\leq\xi$ | $u=\xi z$ | $\epsilon\,d\log\xi\wedge dy\wedge dz/(z+y)$ times a unit |

In the second row, blow up $(z,y)$ using $y=zw$ or $z=yw$. The two-dimensional Jacobian cancels the common factor in $z+y$, leaving $\epsilon$ times a form with only the displayed vertical logarithmic pole. The base equations are monomial, such as $\epsilon=uzv$ or $\epsilon=\xi v$.

In the second chart of (6), the form has type

$$
\epsilon\,dv\wedge\frac{dy\wedge du}{u+\epsilon y}.
$$

Resolve $(u,\epsilon)$:

| Sector | Substitution | Resulting form type |
| --- | --- | --- |
| $u\geq\epsilon$ | $\epsilon=uz$ | $\epsilon\,dv\wedge dy\wedge d\log u$ times a unit |
| $u\leq\epsilon$ | $u=\epsilon z$ | $\epsilon\,dv\wedge dy\wedge dz/(z+y)$ times a unit |

Again the small-$u$ row becomes regular in $(z,y)$ after their two ordinary corner charts. No inverse power of $\epsilon$ remains. These finite flags include $\xi=0,1$, the transition $\alpha_5\asymp\alpha_6$, and both auxiliary-square endpoints; none is handled by a pointwise estimate alone.

## What the calculation proves and what remains

On these resolved coefficient-unit charts, the physical rational top-form representative is explicitly

$$
\epsilon\,\omega_{\log},
\tag{9}
$$

with only relative logarithmic poles along the vertical normal crossing divisor. Its restriction at $\epsilon=0$ is zero as a differential representative. This exact normal factor is the candidate cochain mechanism for vanishing of the nondecaying motivic endpoint coefficient. It does not use injectivity of the numerical period map or infer a motivic zero from analytic convergence.

The tables establish local monomial order and pullback identities. They do not by themselves supply the full comparison map from the physical relative complex, with all horizontal boundary components and flag incidences, to the normalized 27-state word nearby-cycle complex. That map must preserve the framed cocycle represented locally by (9). In addition, leading coefficient blocks can degenerate at the remaining core boundary; the current unit-locus calculation does not rule out boundary contributions concentrated there. Such contributions cannot be excluded by a generic normal factor or by numerical convergence.

Accordingly, the status in [modular-sixth-transport.md](modular-sixth-transport.md) is unchanged: the generic closed connection and finite-path framing are established, and the graph endpoint is retained, while the independent canonical tangential endpoint identification remains open. The present flags give a concrete finite input for that comparison instead of the previous analytic-decay shortcut.

## Computation

[modular_endpoint_flag.py](modular_endpoint_flag.py) reads the retained sparse affine coefficients, records the block supports, and verifies the Bernstein rescaling, positive p-log identity, and monomial Jacobians in the flag table. It does not repeat forest enumeration or assert cohomological descent. The result is [modular-endpoint-flag.json](modular-endpoint-flag.json).

Run `uv run research/phi4-motivic-coaction/work/modular_endpoint_flag.py`.
