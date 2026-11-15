# Parameter-kernel rigidity for completed periods

Research date: 2026-11-15. This proposed lemma identifies the kernel of a linear exponent-parameter map directly from its convergent position-space period. It excludes a Gamma-one pointwise identity from the signed eight-vertex anchor 14 to any of the stored \(G_{35}\) two-transition targets, including identities using arbitrary fresh insertion profiles. The argument uses ordinary positive integrals, strict Hölder inequality, and isolated collisions. It does not require the proposed Mellin-pole theorem, scalar Gamma rigidity, or an orbit-search bound. It remains pending independent review.

## Completed integral

Fix an integer Euclidean dimension \(D>0\), a finite labelled vertex set with at least three vertices, and three distinguished vertices \(0,1,\infty\). Fix their positions at \(0,e,\infty\), with \(|e|=1\). Aggregate all parallel propagators between the same pair of vertices into a single exponent \(\omega_{ij}\). Zero exponents are permitted, and residual exponents may be negative.

Assume completed regularity

\[
\sum_{j\ne i}\omega_{ij}=D
\qquad\text{at every vertex }i.
\tag{1}
\]

On the configuration space \(\Omega\) of distinct finite positions, avoiding the fixed positions, put \(q_{ij}=|x_i-x_j|^2\). The completed period is

\[
P(\omega)=\int_\Omega
\exp\left(-\sum_{\substack{i<j\\i,j\ne\infty}}
\omega_{ij}\log q_{ij}\right)d\mu,
\tag{2}
\]

where \(d\mu\) is the product of the normalized measures \(d^Dx/\pi^{D/2}\) at integrated vertices. The edge \(01\) contributes no factor because \(q_{01}=1\), and completion edges incident to infinity are omitted in this gauge. The measure and configuration space are independent of the exponents.

Whenever (2) converges, its value is finite and strictly positive. Signed exponents cause no sign cancellation: every distance power is positive on \(\Omega\). The strict completed-cut inequalities provide the open convergence chambers used in the application.

## Strict Hölder inequality

**Lemma.** If two different exponent vectors \(\omega^{(0)},\omega^{(1)}\) obey (1) and give finite periods, then

\[
P((1-t)\omega^{(0)}+t\omega^{(1)})
<P(\omega^{(0)})^{1-t}P(\omega^{(1)})^t
\qquad(0<t<1).
\tag{3}
\]

**Proof.** Hölder gives the weak inequality and finiteness of the intermediate integral. Equality could hold only if the two positive integrands were proportional almost everywhere. Writing \(\delta=\omega^{(1)}-\omega^{(0)}\), this would make

\[
S_\delta(x)=\sum_{\substack{i<j\\i,j\ne\infty}}
\delta_{ij}\log q_{ij}
\tag{4}
\]

constant almost everywhere. The function is continuous on \(\Omega\), and every nonempty open configuration box has positive measure, so it would be constant on all generic configurations.

For any finite edge involving an integrated vertex, collide exactly its two endpoints while keeping every other pair separated. This includes collision with either fixed finite vertex. Along such a path, only that distance tends to zero, so

\[
S_\delta(x)=2\delta_{ij}\log\epsilon+O(1).
\]

Constancy forces \(\delta_{ij}=0\). Thus every finite coefficient except possibly \(\delta_{01}\) vanishes.

The degree-zero balance \(\sum_{j\ne i}\delta_{ij}=0\) at each integrated vertex now gives \(\delta_{i\infty}=0\). At the three fixed vertices the remaining equations are

\[
\delta_{01}+\delta_{0\infty}=0,\qquad
\delta_{01}+\delta_{1\infty}=0,\qquad
\delta_{0\infty}+\delta_{1\infty}=0.
\]

They force all three coefficients to vanish. Hence \(\delta=0\), contrary to the assumed difference. ∎

This proof needs no polynomial divisor theorem. It also explains why aggregation of parallel propagators is essential: opposite variations in two copies of the same distance are invisible, whereas the aggregate exponent has not changed.

## Derivative and covariance

The stronger pointwise Hessian statement follows on an open convergence chamber. Fix a degree-preserving variation \(\delta\), and choose \(\epsilon>0\) such that \(P(\omega\pm\epsilon\delta)\) are finite. For every fixed integer \(k\geq0\),

\[
|S_\delta|^k e^{-\sum\omega_{ij}\log q_{ij}}
\leq C_{k,\epsilon}
\left(
e^{-\sum(\omega_{ij}+\epsilon\delta_{ij})\log q_{ij}}
+e^{-\sum(\omega_{ij}-\epsilon\delta_{ij})\log q_{ij}}
\right).
\]

Nearby convergent integrands therefore dominate all required logarithmic moments. Using a small parameter cube gives the analogous multivariate bound. Differentiation under the integral is justified, and the normalized positive density in (2) gives

\[
\frac{d^2}{dt^2}\log P(\omega+t\delta)\bigg|_{t=0}
=\operatorname{Var}_{\omega}(S_\delta).
\tag{5}
\]

The variance vanishes precisely when \(S_\delta\) is constant almost everywhere. The collision and degree-balance argument above shows that this happens precisely when the aggregated exponent variation \(\delta\) is zero. Thus the Hessian is positive definite on every nonzero degree-preserving edge variation allowed by the chamber.

This covariance argument is needed for the exact Hessian kernel; strict convexity alone would not imply a positive definite Hessian at every point.

## Kernel theorem

Let a completed weighted graph have affine exponent map

\[
\omega(\theta)=b+L\theta
\]

on a nonempty open real parameter chamber at fixed dimension, with regularity (1) throughout. Define \(\Phi(\theta)=\log P(\omega(\theta))\). Equation (5) gives, at every point of the chamber,

\[
\boxed{\ker\nabla^2\Phi=\ker L.}
\tag{6}
\]

In particular the Hessian rank is exactly the rank of the aggregated edge-exponent map. This statement is unchanged by fixed graph relabelings or by the choice of the three fixed position vertices.

Suppose two such period functions, with possibly different vertex counts, satisfy a pointwise identity

\[
P_1(b_1+L_1\theta)=P_2(b_2+L_2\theta)
\tag{7}
\]

on a nonempty open common convergence chamber. Their logarithmic Hessians agree, so

\[
\ker L_1=\ker L_2.
\tag{8}
\]

The same conclusion holds with a parameter-independent positive constant multiplying one side. For an invertible affine reparameterization \(T\), replace \(L_2\) by its composition with the linear part of \(T\). In particular the kernel dimensions still have to agree.

## Signed anchor 14

The [two-transition duality scan](double-transition-duality.md) constructs signed anchor 14 with Gamma counter zero relative to its source core. Use coordinates

\[
(r,a,b,d,e),\qquad c=r-a-b,\qquad f=r-d-e.
\]

Its edge exponents depend only on

\[
r,\qquad A=a+d,\qquad B=b+e,
\qquad C=c+f=2r-A-B.
\]

The [exact rank certificate](double-transition-rank-certificate.json) exhibits actual edges carrying \(r,A,B\), and every other edge form lies in their span. The full parameter rank is three. Fixing \(r\), hence fixing dimension \(D=4r\), leaves rank two on the four-dimensional parameter space \((a,b,d,e)\), with kernel

\[
\operatorname{span}\{(1,0,-1,0),\ (0,1,0,-1)\}.
\tag{9}
\]

The signed edge does not invalidate the argument. At the recorded point \((r,a,b,d,e)=(3,1,1,1,1)\), its exponent is \(-1\), but all completed cuts remain strict. The point has an open ordinary convergence neighborhood, and all position-space integrands remain positive there.

Every \(G_{35}\) independent-pair target template has full rank five in \((r,a,b,d,e)\). The same certificate supplies explicit nonzero five-by-five minors:

| Removed pair | Minor determinant | Rank at fixed \(r\) |
| --- | ---: | ---: |
| \((1,6)\) | 1 | 4 |
| \((1,10)\) | 2 | 4 |
| \((2,4)\) | 4 | 4 |
| \((2,7)\) | \(-1\) | 4 |

Thus each target has zero fixed-dimension parameter kernel. The 72 allowed within-triple permutations and block exchanges per template are invertible on the fixed-\(r\) parameter space and preserve this fact. The 288 labelled choices give 117 stored weighted-isomorphism target frames, all with the same full-rank property.

**Corollary.** On no nonempty open common ordinary-convergence chamber can anchor 14 have a Gamma-one pointwise period identity with any of these target frames. Its two-dimensional kernel in (9) cannot equal the target's zero kernel.

This excludes any such endpoint identity, regardless of the intermediate move sequence, its vertex bound, or whether insertions introduce fresh exponent profiles. It is therefore stronger than the inherited-edge-form-span obstruction recorded in [the extension summary](double-transition-duality-extension-summary.json). It does not merely extend the earlier bounded no-insertion search.

## Scope

A nonconstant prefactor is different. If \(P_1(\theta)=F(\theta)P_2(\theta)\), then

\[
\nabla^2\log P_1=\nabla^2\log F+\nabla^2\log P_2,
\]

and the extra curvature can change the kernel. Along a source-kernel direction with nonzero target exponent variation, this particular orientation of the identity requires the curvature of \(\log F\) to cancel a strictly positive target variance. The lemma therefore does not discard nonconstant Gamma multipliers without examining them.

The result also does not address equality at a single parameter point, a lower-dimensional parameter face, a noninvertible or nonlinear target parameter map, an additive relation, a regularized integral, or an equality obtained only after Barnes integration. In particular, it excludes this Gamma-one pointwise route from the collapsed source anchor; it does not exclude equality of the original \(31/35\) physical periods or a different two-transition source with no such kernel.
