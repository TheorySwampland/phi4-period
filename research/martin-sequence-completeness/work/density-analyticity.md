# Analyticity of the logarithmic level density

Research date: 2026-11-15. This note supplies a full argument for a necessary lemma in the period-recovery route. It proves the density and continuation statements below. It does **not** prove that a Martin sequence determines the density germ; that is a separate step handled in [recovery.md](recovery.md).

## Statement

Let $d\geq1$ and let

$$
F(x)=\sum_{a\in A}c_a x^a,
\qquad A\subset\mathbb Z^d\text{ finite},\qquad c_a>0.
$$

Assume $0$ lies in the ordinary interior of the full-dimensional convex polytope $\operatorname{conv}(A)$. Set

$$
f(y)=F(e^{y_1},\ldots,e^{y_d}),\qquad
L(y)=\log f(y).
$$

Then $L$ has a unique minimum at a point $y_*$, its Hessian there is positive definite, and with

$$
\lambda=f(y_*),\qquad \phi(y)=L(y)-\log\lambda,
$$

the pushforward of Lebesgue measure under $\phi$ has on $(0,\infty)$ a density $\rho$ satisfying:

1. $\rho(E)>0$ and is real analytic at every $E>0$.
2. For sufficiently small positive $E$,

    $$
    \rho(E)=E^{d/2-1}h(E),
    $$

    where $h$ extends real analytically to a neighborhood of $0$ and

    $$
    h(0)=\frac{(2\pi)^{d/2}}{\Gamma(d/2)\sqrt{\det H}},
    \qquad H=\nabla^2L(y_*).
    $$

3. The germ of $h$ at zero, together with $d$, uniquely determines $\rho$ on the entire positive real axis.
4. For every real $s>0$,

    $$
    \int_{\mathbb R^d}f(y)^{-s}\,dy
    =\lambda^{-s}\int_0^\infty e^{-sE}\rho(E)\,dE<\infty.
    $$

Consequently $\lambda$, $d$, and the complete germ of $h$ determine these integrals. This is a uniqueness statement; it does not assert a numerically stable continuation algorithm.

No saturation or index-one condition on the exponent-difference lattice is required for this lemma. Such a condition may be relevant to uniqueness of a torus saddle in the separate coefficient-asymptotics step. Positivity of the coefficients and the stated Newton-polytope interior condition are sufficient here.

## Convexity and properness

Define probabilities

$$
p_a(y)=\frac{c_ae^{a\cdot y}}{f(y)}.
$$

Direct differentiation gives

$$
\nabla L(y)=\sum_a p_a(y)a,
\qquad
u^T\nabla^2L(y)u
=\sum_a p_a(y)(u\cdot a)^2-
\left(\sum_a p_a(y)u\cdot a\right)^2.
$$

The last expression is a variance. It vanishes only when $u\cdot a$ is constant on $A$, because every $p_a$ is strictly positive. Full affine span of $A$ forces $u=0$. Thus $\nabla^2L(y)$ is positive definite for every $y$, not merely at a critical point.

Choose $\varepsilon>0$ such that the closed ball of radius $\varepsilon$ centered at $0$ is contained in $\operatorname{conv}(A)$. Writing $c_{\min}=\min_a c_a$ gives

$$
f(y)\geq c_{\min}\exp\left(\max_{a\in A}a\cdot y\right)
\geq c_{\min}e^{\varepsilon\lVert y\rVert}.
$$

Hence $L$ is coercive and attains a minimum. Strict convexity makes the minimum unique. At this minimum its Hessian is positive definite. Therefore $\phi$ is a proper real analytic function, is nonnegative, and has $y_*$ as its only critical point. For every $E>0$, the level set

$$
\Sigma_E=\{y:\phi(y)=E\}
$$

is a compact real analytic hypersurface without boundary. It is nonempty because restriction of $\phi$ to any ray from $y_*$ increases continuously from $0$ to infinity. The coarea formula gives

$$
\rho(E)=\int_{\Sigma_E}\frac{dS(y)}{\lVert\nabla\phi(y)\rVert}.
$$

The unique critical level $E=0$ has zero Lebesgue mass: its preimage is the single point $y_*$. Thus it contributes no atom to the pushforward measure.

## Analyticity at a positive level

Fix $E_0>0$ and choose $0<\eta<E_0$. On the open band $|\phi-E_0|<\eta$, the vector field

$$
X(y)=\frac{\nabla\phi(y)}{\lVert\nabla\phi(y)\rVert^2}
$$

is real analytic and satisfies $d\phi(X)=1$. Let $\Psi_t$ be its flow. Its trajectories obey

$$
\phi(\Psi_t(y))=\phi(y)+t.
$$

The closed smaller band $|\phi-E_0|\leq\eta/2$ is compact and contains no zero of $\nabla\phi$. Standard local existence for the analytic ordinary differential equation therefore gives a common $\delta>0$ on which $\Psi_t$ is defined for all $y\in\Sigma_{E_0}$, with joint real analytic dependence on $(t,y)$. One can see uniform existence directly: on a compact band the field and its first derivative are bounded, and the identity for $\phi$ prevents trajectories with small $|t|$ from leaving the band. The inverse flow is $\Psi_{-t}$, so

$$
(t,y)\longmapsto\Psi_t(y)
$$

is an analytic product parametrization of a smaller full band by $(-\delta,\delta)\times\Sigma_{E_0}$.

Let $\Omega=dy_1\wedge\cdots\wedge dy_d$ and $\alpha=\iota_X\Omega$. Orient each level using the outward normal $\nabla\phi$. The identity

$$
d\phi\wedge\alpha=\Omega
$$

shows both that $\alpha|_{\Sigma_E}=dS/\lVert\nabla\phi\rVert$ and that

$$
\rho(E_0+t)=\int_{\Sigma_{E_0}}\Psi_t^*\alpha.
$$

This fiber integral is real analytic in $t$. Here is the needed compactness argument, which avoids assuming that an arbitrary parameter integral of analytic functions is analytic. Cover the compact level by finitely many analytic coordinate charts, and choose a smooth partition of unity subordinate to relatively compact portions of those charts. In each chart the coefficient of the pulled-back form is jointly real analytic in $t$ and the chart coordinates. On the compact support of its partition function it has a holomorphic extension in $t$ to a common disk $|t|<r_j$ and is uniformly bounded there, after shrinking the disk if necessary. Compactness supplies these disks and bounds using finitely many local analytic extensions. Cauchy estimates then bound its Taylor coefficients by $C_jr_j^{-n}$ uniformly on that support. Multiplication by the fixed smooth partition function does not affect the analyticity in $t$. Thus each coefficient series can be integrated term by term and converges for $|t|<r_j$. The finite sum converges on the minimum of these radii.

This proves analyticity near arbitrary $E_0>0$. It also identifies the exact hypotheses behind the general principle: the level must be compact, the map a real analytic submersion near the level, and the integrated density real analytic. In the present application all three hold.

## Radial alternative

The same positive-level claim has an elementary polar-coordinate proof that does not use a flow. For $\omega\in S^{d-1}$ and $r>0$, put

$$
q(r,\omega)=\phi(y_*+r\omega).
$$

Then $\partial_rq(0,\omega)=0$ and

$$
\partial_rq(r,\omega)
=\int_0^r\omega^T\nabla^2\phi(y_*+t\omega)\omega\,dt>0.
$$

Coercivity gives $q(r,\omega)\to\infty$ as $r\to\infty$. Consequently, for every $(E,\omega)$ with $E>0$, there is a unique positive solution $r=R(E,\omega)$ of $q(r,\omega)=E$. The analytic implicit-function theorem makes $R$ jointly analytic locally in $E$ and in analytic sphere coordinates. Uniqueness makes these local functions agree. Polar integration and the change of variable $r\mapsto E$ give

$$
\rho(E)=\int_{S^{d-1}}
\frac{R(E,\omega)^{d-1}}{\partial_rq(R(E,\omega),\omega)}\,d\omega.
$$

The integrand is positive and analytic. The sphere is compact, so the same uniform-radius argument as above proves analyticity of its integral. For $d=1$, the sphere is the two-point set $S^0$, and the formula is simply a sum of two analytic terms.

## Germ at the minimum

Translate $y_*$ to zero temporarily. Taylor's formula gives the analytic symmetric matrix

$$
B(z)=\int_0^1(1-t)\nabla^2\phi(y_*+tz)\,dt,
\qquad \phi(y_*+z)=z^TB(z)z,
\qquad B(0)=H/2.
$$

Near zero, $B(z)$ is positive definite and its positive definite square root is analytic. For completeness, analyticity follows from the analytic implicit-function theorem applied to $S^2=B$: at the positive square root $S_0$, the derivative in $S$ is $T\mapsto S_0T+TS_0$, which is invertible on symmetric matrices because all sums of pairs of eigenvalues of $S_0$ are positive.

Define $x=B(z)^{1/2}z$. Its derivative at zero is the invertible matrix $(H/2)^{1/2}$, so it has an analytic local inverse $z=z(x)$ and

$$
\phi(y_*+z(x))=\lVert x\rVert^2.
$$

Let $J(x)=|\det Dz(x)|$. It is positive and analytic on a small connected neighborhood of zero because the determinant has a constant nonzero sign there. In particular,

$$
J(0)=\frac{2^{d/2}}{\sqrt{\det H}}.
$$

For all sufficiently small $E$, the entire sublevel $\{\phi\leq E\}$ lies in this coordinate neighborhood. To justify this global assertion, otherwise there would be points outside a fixed neighborhood with $\phi\to0$; properness would produce a convergent subsequence to a second zero or to $y_*$ outside that neighborhood, both impossible. Shrink $E$ further so that the ball $\lVert x\rVert^2\leq E$ lies in the coordinate image. Then

$$
\operatorname{vol}\{\phi\leq E\}
=\int_{\lVert x\rVert\leq\sqrt E}J(x)\,dx,
$$

and differentiation in polar coordinates gives

$$
\rho(E)=\frac12 E^{d/2-1}
\int_{S^{d-1}}J(\sqrt E\,\omega)\,d\omega.
$$

Expand $J(x)=\sum_{n\geq0}J_n(x)$ into homogeneous polynomials. The series converges absolutely and uniformly on a sufficiently small closed ball. The sphere integral of every odd-degree $J_n$ vanishes under $\omega\mapsto-\omega$. Therefore

$$
h(E)=\frac12\sum_{k\geq0}E^k
\int_{S^{d-1}}J_{2k}(\omega)\,d\omega
$$

is a convergent power series at zero. Since $|S^{d-1}|=2\pi^{d/2}/\Gamma(d/2)$, its constant coefficient is exactly the value stated in the proposition. This is a convergent analytic germ, not merely an asymptotic expansion.

## Continuation and integral recovery

Suppose two functions satisfying the hypotheses have the same dimension and the same full germ $h$. Their densities coincide on some interval $(0,\epsilon)$, and both densities are real analytic on the connected interval $(0,\infty)$. The real analytic identity theorem makes them identical everywhere on that interval. This theorem is applicable despite the possible fractional power or singularity at $0$: continuation is performed entirely inside $(0,\infty)$, where $E^{d/2-1}$ is real analytic.

The coarea formula or the radial change of variables now gives the stated Laplace representation for each $s>0$. Finiteness follows directly from

$$
f(y)^{-s}\leq c_{\min}^{-s}e^{-s\varepsilon\lVert y\rVert},
$$

whose right-hand side is integrable on $\mathbb R^d$. Thus equality of $\lambda$, $d$, and the density germ implies equality of the whole positive-real Mellin family, including the value at $s=1$ required in the recovery application.

## Remaining boundary

This lemma removes a possible global obstruction: under these hypotheses the density cannot change beyond a finite energy while retaining the same complete germ at the minimum. The remaining tasks are to establish the Newton-interior and lattice properties for the graph Laurent polynomial, to recover $\lambda$ and $d$ from the prescribed raw sequence, and to prove that its full saddle expansion recovers every coefficient of $h$ with the correct normalization. None of those tasks is silently included in the density proof.
