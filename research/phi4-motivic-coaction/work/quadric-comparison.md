# Quadric comparison

Date: 2026-11-15. Status: a complete algebraic comparison for the projective quadratic fiber, including its dependence on the base parameters. It supplies the quadratic integration step needed by the [position-space route](position-space-route.md). The extension of the total graph chains across collision and parameter-boundary strata belongs to that route. The new argument awaits review.

The entry and input scope were read before this calculation. The comparison uses finite algebraic maps and specified real chains, rather than assigning a motivic lift to a numerical Gaussian integral.

## Projective period

Let $d=4h$, $m=2h$, and

\[
q_0(y)=\sum_{j=1}^{d}y_j^2,
\qquad
\Omega_y=\sum_{j=1}^{d}(-1)^{j-1}y_j\,
dy_1\wedge\cdots\widehat{dy_j}\cdots\wedge dy_d.
\]

The homogeneous degree-zero form $\Omega_y/q_0(y)^m$ descends to $\mathbb P^{d-1}\setminus\{q_0=0\}$. Its real locus contains the compact, orientable cycle $\mathbb{RP}^{d-1}$, since $q_0$ is positive definite. Define its framed realization period by

\[
\Pi_h^{\mathfrak m}
=\left[H^{4h-1}(\mathbb P^{4h-1}\setminus\{q_0=0\}),
[\mathbb{RP}^{4h-1}],
\left[\frac{\Omega_y}{q_0(y)^{2h}}\right]\right]^{\mathfrak m}.
\]

Its normalization is

\[
\boxed{\Pi_h^{\mathfrak m}
=\frac{(-1)^h}{2^{2h}(2h-1)!}
(\mathbb L^{\mathfrak m})^{2h}.} \tag{1}
\]

Here $\mathbb L^{\mathfrak m}$ has numerical period $2\pi i$. The sphere cycle is a double cover of the projective cycle and has period $2\Pi_h^{\mathfrak m}$.

To justify (1) at the realization level, the Gysin sequence identifies the relevant complement cohomology with the kernel

\[
H^{4h-2}(\{q_0=0\})(-1)
\longrightarrow H^{4h}(\mathbb P^{4h-1}).
\]

The middle cohomology of this even-dimensional smooth quadric has two Tate summands, and the displayed Gysin map has rank one. The two middle ruling classes descend over $\mathbb Q$: over $\mathbb Q(i)$, the coordinates $z_j=y_{2j-1}+iy_{2j}$ and $w_j=y_{2j-1}-iy_{2j}$ make the quadric split; conjugation interchanges $z_j,w_j$ in all $2h$ pairs and preserves the two ruling families because $2h$ is even. Equivalently, its discriminant is $(-1)^{2h}\det(I)=1$. With rational coefficients the kernel is therefore the single Tate realization $\mathbb Q(-2h)$.

It follows already that $\Pi_h^{\mathfrak m}$ is a rational multiple of $(\mathbb L^{\mathfrak m})^{2h}$. The ordinary projective-sphere integral is $\pi^{2h}/(2h-1)!$, which fixes that rational multiple and gives (1). This calibration is legitimate inside a known one-dimensional Tate period line: its nonzero period map is injective on that line. No injectivity statement for arbitrary graph periods is used.

## Parameter-dependent form

Let $B$ be a smooth rational base with rational symmetric $h\times h$ matrix $M(b)$, and let $\Gamma$ be a real integration chain on which $M$ is positive definite. Initially work on the open where the leading principal minors of $M$ are invertible. This open contains the entire positive-definite interior of $\Gamma$.

Write each position variable as one of $h$ four-vectors. With the coordinates grouped by their four components, put

\[
q_M(x)=\sum_{\mu=1}^{4}(x^{(\mu)})^T M x^{(\mu)}.
\]

For a rational top form $\eta$ on $B$, the desired comparison is

\[
\boxed{
\left[\int_{\Gamma\times\mathbb{RP}^{4h-1}}
\eta\wedge\frac{\Omega_x}{q_M(x)^{2h}}\right]^{\mathfrak m}
=\Pi_h^{\mathfrak m}
\left[\int_\Gamma\frac{\eta}{(\det M)^2}\right]^{\mathfrak m}.
} \tag{2}
\]

The brackets in (2) denote the actual relative-cohomology symbols determined by the displayed forms and chains. For a chain meeting a boundary where the open coordinates degenerate, (2) is read on common resolved pairs carrying the closures of these chains. The following finite construction proves the comparison wherever those framed models are defined; it does not infer an identity of total periods from equality of generic fiber periods alone.

## Finite square-root cover

Rational elimination gives

\[
M=L D L^T,\qquad
D=\operatorname{diag}(d_1,\ldots,d_h),
\qquad\det L=1,
\]

where $L$ is lower unitriangular and $d_j=\Delta_j/\Delta_{j-1}$ for the principal minors $\Delta_j$, with $\Delta_0=1$. All $d_j$ are positive on the chain interior.

Form the finite algebraic cover

\[
\widetilde B\longrightarrow B,
\qquad r_j^2=d_j,
\]

and let $\widetilde\Gamma$ be the sheet with $r_j>0$. This is a specified semialgebraic chain. Its projection to $\Gamma$ is one-to-one on the interior and pushes forward its fundamental chain with multiplicity one. The cover and its positive chain are defined by algebraic equations and inequalities over $\mathbb Q$.

On each of the four component blocks apply the algebraic linear substitution

\[
x^{(\mu)}=A y^{(\mu)},\qquad
A=(L^T)^{-1}\operatorname{diag}(r_1^{-1},\ldots,r_h^{-1}).
\]

Then

\[
q_M(Ay)=q_0(y),\qquad
\det(A\otimes I_4)
=\prod_{j=1}^h r_j^{-4}
=\prod_{j=1}^h d_j^{-2}
=(\det M)^{-2}. \tag{3}
\]

The Jacobian belongs to the original rational function field of the base, even though the linear map uses the finite cover. It is positive on the chosen chain. The induced projective transformation sends the entire real projective fiber to itself with orientation degree one.

Modulo differentials from the base, the projective form transforms by the determinant in (3). More precisely, after wedging with the full top form $\eta$, every term containing a base differential from $dA$ vanishes, and

\[
\eta\wedge\frac{\Omega_x}{q_M(x)^{2h}}
\longmapsto
\frac{\eta}{(\det M)^2}\wedge
\frac{\Omega_y}{q_0(y)^{2h}}. \tag{4}
\]

On $\widetilde B$, this is an actual algebraic isomorphism of the quadratic-complement families. The transformed chain is the product $\widetilde\Gamma\times\mathbb{RP}^{4h-1}$, not a numerically selected substitute. The formal-period product relation therefore factors the right side of (4) into $\Pi_h^{\mathfrak m}$ and the lifted base period. Finally, functoriality for $\widetilde B\to B$ identifies the lifted base period with the original one, because the form is a pullback and the chain projects with multiplicity one. This proves (2).

There is no need to assume that pullback on a whole period algebra is injective, to divide by a conjectural period, or to assert that arbitrary algebraic square roots are invisible. The four identical coordinate blocks make the explicit determinant rational; the remaining comparison is given by the finite algebraic maps and their particular chains.

## Rational Gauss–Manin identity

There is also a direct rational verification of the normalization at the fiber-class level. For an infinitesimal change $\delta M$, take the linear vector field induced on each block by

\[
B=-\frac12 M^{-1}\delta M.
\]

Write $V$ for the resulting projective vector field and $\omega_M=\Omega_x/q_M^{2h}$. Then

\[
V(q_M)=-\delta q_M,
\qquad
\operatorname{tr}(B\otimes I_4)
=-2\operatorname{tr}(M^{-1}\delta M).
\]

The projective form is closed. Cartan's identity consequently yields

\[
\delta\omega_M
=-2\operatorname{tr}(M^{-1}\delta M)\,\omega_M
-d\iota_V\omega_M.
\]

Thus

\[
\nabla\big((\det M)^2[\omega_M]\big)=0. \tag{5}
\]

Equation (5) is an explicit exact-form relation. It explains the Tate normalization of the quadratic variation without using the numerical ellipsoid integral. The finite-cover argument above supplies the additional chain comparison needed when the base variables are themselves integrated.

## Boundary scope

No new difficulty occurs for a compact chain contained in the positive-definite open: all displayed maps extend to its relevant relative pair after ordinary resolution. In graph applications, the parameter chain can meet coordinate faces where $M$ degenerates and its principal minors vanish. Then the finite cover, the projective congruence, and the positive chain must be carried to common proper compactifications and resolved together with the original polar divisors.

The proof above identifies exactly what has to extend: the normalized total form in (4), the multiplicity-one lifted base chain, and its product with the real projective fiber. It does not justify discarding an arbitrary boundary class merely because its generic fiber restriction vanishes. The graph-specific construction in [position-space-route.md](position-space-route.md) must supply this boundary comparison before using (2) as an identity of Brown's canonical graph amplitudes.

The formal-period functoriality used throughout is recorded with its source in [canonical-lift-source.md](canonical-lift-source.md). The algebraic transformations, determinant cancellation, orientation and exact-form calculation are the derivation in this note. No novelty claim is made for the classical integral formula.
