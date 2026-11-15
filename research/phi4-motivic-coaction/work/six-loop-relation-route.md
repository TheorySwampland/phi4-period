# Six-loop signed relation

Date: 2026-11-15. Status: the desired signed relation remains unproved in this exploration. This batch gives exact canonical graph-to-moment reductions, positive rational kernels for both required ladder functions, and a framed Green/contact identity that turns the desired relation into an explicit remaining zero combination. No numerical period injectivity is assumed.

At the latest [pause checkpoint](pause-checkpoint.md), the [word-model signed relation and both moment values](six-loop-square-bulk.md) have finite exact certificates. The [moment comparison](six-loop-moment-comparison.md) and [contour realization record](six-loop-contour-realization.md) state the remaining geometric assembly separately. The canonical signed graph relation is not inferred from the completed word calculation alone.

The target is

\[
\boxed{I_{6,4}^{\mathfrak m}+16I_{6,3}^{\mathfrak m}
=12I_{K_4}^{\mathfrak m}I_{W_4}^{\mathfrak m}.}
\tag{1}
\]

Here the completed graphs are the exact version-locked edge lists in [marked-product-source.json](marked-product-source.json). The [canonical completion comparison](position-space-route.md) now permits convenient choices of deleted and fixed vertices. It does not permit assigning a motivic lift to an independently evaluated number.

## Ladder family

Use the four-dimensional quadratic norm $N(x)=x_0^2+x_1^2+x_2^2+x_3^2$ and the normalized measure

\[
d\mu(x)=\mathbb T^{-1}d^4x,
\qquad \mathbb T=-\frac{(\mathbb L^{\mathfrak m})^2}{4}.
\]

The numerical measure is $d^4x/\pi^2$. In the formulas below, a normalized integral denotes its actual framed rational integral multiplied by this Tate factor. Define

\[
F_0(z)=\frac1{N(z-1)},
\qquad
F_{k+1}(z)=\int_{\mathbb R^4}
\frac{F_k(w)}{N(w)N(z-w)}\,d\mu(w).
\tag{2}
\]

Expanding the recursion makes every displayed expression a finite-dimensional rational form and specified real configuration chain. No polylogarithm formula is used to define its lift.

The graph of $F_k(z)$ is a chain of $k$ internal vertices between the endpoints $1,z$, with every internal vertex also connected to $0$. In a completion each internal vertex has an additional edge to $\infty$. It has $2k+1$ finite propagators. Setting $z=1$ for $k\geq2$ closes the chain into a rim; the extra fixed edge $01$, whose propagator is one, gives the wheel with $k+1$ spokes. In particular,

\[
F_2(1)=I_{K_4}^{\mathfrak m},
\qquad F_3(1)=I_{W_4}^{\mathfrak m}
\tag{3}
\]

as canonical framed position integrals, hence as the specified canonical amplitudes by the position-space comparison.

## Exact graph identification

For four indices $k_1,k_2,k_3,k_4$ with sum four, glue the corresponding four ladder arms at their common ports $0,1,z,\infty$, and integrate $z$. Each internal vertex is four-valent after completion, and each port also has degree four.

The indices $(1,1,1,1)$ give the complete bipartite graph $K_{4,4}$. Its four one-vertex arms are independent once $z$ is fixed. Therefore

\[
\boxed{I_{6,4}^{\mathfrak m}
=\left[\int F_1(z)^4\,d\mu(z)\right]^{\mathfrak m}.}
\tag{4}
\]

For $C_{6,3}$, use the labels in the source edge list and choose $\infty=3$, $0=4$, $1=7$, with vertex $8$ carrying $z$. Vertices $5$ and $6$ each give one $F_1(z)$ arm. Vertices $1,2$ give the two-vertex ladder $F_2(z)$, and edge $78$ gives $F_0(z)$. Thus

\[
\boxed{I_{6,3}^{\mathfrak m}
=\left[\int F_0(z)F_1(z)^2F_2(z)\,d\mu(z)\right]^{\mathfrak m}.}
\tag{5}
\]

The multiplicities are one. The square in (5) is the product of two labeled independent integrations, not a symmetry-factor quotient. The script [six_loop_relation.py](six_loop_relation.py) checks the completed graph isomorphisms and the endpoint-wheel identifications against the source data.

Write $M$ for the moment in (4) and $L$ for that in (5). The remaining target is exactly

\[
M^{\mathfrak m}+16L^{\mathfrak m}
=12F_2(1)F_3(1).
\tag{6}
\]

## Positive triangle kernel

Put $A=N(z)$, $B=N(z-1)$, and $s=z_0$, so $B=A-2s+1$. Feynman parameterization of the one-loop triangle, followed by its finite quadratic integration, gives

\[
F_1(z)=\int_{a,b>0}
\frac{da\,db}{(1+a+b)((b+A)a+bB)}.
\tag{7}
\]

This is a canonical identity: the parameter map is the positive rational simplex map in [position-space-route.md](position-space-route.md), and the quadratic integral is a Tate factor that cancels the measure normalization.

The resultant of the two $a$-linear factors is

\[
D_1(b)=(1+b)(b+A)-bB
=b^2+2bs+A=N(z+b).
\]

An explicit positive Möbius substitution in $a$ gives the two equivalent forms

\[
\boxed{F_1(z)=
\int_0^\infty\frac{db}{D_1(b)}
\log\left(1+\frac{D_1(b)}{bB}\right)
=\int_{b>0}\int_0^1
\frac{db\,dv}{bB+vD_1(b)}.}
\tag{8}
\]

The logarithm is the particular positive Kummer path, not a value used to choose a lift. The fixed-interval expression is regular when $D_1=0$, so this form avoids a moving real-axis pole. The denominator is positive on the interior for $z\neq1$.

For clarity, the elementary four-dimensional integral underlying (7) is

\[
\int\frac{d^4w}{(N(w-m)+F)^3}=\frac{\mathbb T}{2F},\qquad F>0.
\]

Translate by the rational center $m$, use the positive algebraic radial cover, and factor out the sphere Tate period $2\mathbb T$. The remaining integral is $\int_0^\infty r^3(1+r^2)^{-3}dr=1/4$, after the rational map $t=r^2$ and the unit-interval map $t/(1+t)$. This is a finite framed comparison. The factor two from the Feynman simplex formula cancels the displayed $1/2$.

## A rational kernel for the two-loop ladder

Insert the final expression in (8) into the recursion for $F_2$. For the intermediate variable $w$, its denominator factors as a positive massive propagator:

\[
bN(w-1)+vN(w+b)
=(b+v)\bigl(N(w-\kappa)+\mu^2\bigr),
\tag{9}
\]

where

\[
\kappa=\frac{b(1-v)}{b+v},
\qquad
\mu^2=\frac{bv(1+b)^2}{(b+v)^2},
\qquad
d=\kappa^2+\mu^2=\frac{b(1+bv)}{b+v}.
\]

Here $\kappa$ is a real scalar quaternion. The remaining $w$ integral is the massive one-loop triangle with propagators $N(w)$, $N(w-z)$, and $N(w-\kappa)+\mu^2$.

Introduce its projective parameters $\alpha,\beta,\gamma$ and choose $\gamma=1$. Let

\[
E=N(z-\kappa)+\mu^2=A-2\kappa s+d.
\]

The same finite quadratic integration gives

\[
F_2(z)=\int_{b,\beta,\alpha>0}\int_0^1
\frac{db\,dv\,d\beta\,d\alpha}
{(b+v)(1+\alpha+\beta)
\bigl((A\beta+d)\alpha+E\beta+\mu^2\bigr)}.
\tag{10}
\]

The mass term $\mu^2$ in the second factor is essential. Omitting it would replace a massive triangle by a different integral.

The second exact resultant is another squared norm:

\[
D_2(\beta)=(1+\beta)(A\beta+d)-(E\beta+\mu^2)
=A\beta^2+2\kappa s\beta+\kappa^2=N(\beta z+\kappa).
\]

Thus the $\alpha$ integration is again a positive Möbius/Kummer substitution. With $K=E\beta+\mu^2$, one obtains

\[
\boxed{F_2(z)=
\int_{b,\beta>0}\int_0^1
\frac{db\,dv\,d\beta}{b+v}
\frac{\log(1+D_2/K)}{D_2}
=\int_{b,\beta>0}\int_{0<v,t<1}
\frac{db\,dv\,d\beta\,dt}{(b+v)(K+tD_2)}.}
\tag{11}
\]

Every denominator in the last expression is positive in the interior. The square-root or principal-value choices that can occur in a closed polylogarithmic formula have disappeared. The parameters $b,\beta$ can be compactified by $b=u/(1-u)$ and $\beta=r/(1-r)$; all maps remain rational.

Equations (8) and (11) provide a common finite rational framework for both moments (4)–(5). They reduce each one-loop arm from four position variables to two rational parameters and the two-loop arm from eight variables to four. The resulting whole moments have twelve integration variables instead of twenty in their expanded position representations. This is a reduction of that representation, not a claim that the result has smaller dimension than every parametric model.

Since the completed graphs are primitive, the original moments converge. The transformations are positive and contain no splitting of divergent terms. On common resolved pairs they give identities of their specified frames by the same finite-period relations used in the position-space bridge.

## Contact identity

There is a separate exact Stokes relation that supplies the right side of (6). Put $V(z)=1/N(z)$ and define

\[
\begin{aligned}
\mathcal A&=\int VF_0(F_1F_3+F_2^2)\,d\mu,\\
\mathcal B&=\int F_0\,\nabla F_2\cdot\nabla F_3\,d\mu.
\end{aligned}
\]

The calculation in [six-loop-triangle.md](six-loop-triangle.md) gives the framed identity

\[
\boxed{\mathcal A^{\mathfrak m}-\tfrac12\mathcal B^{\mathfrak m}
=F_2(1)F_3(1)
=I_{K_4}^{\mathfrak m}I_{W_4}^{\mathfrak m}.}
\tag{12}
\]

The contact coefficient is the linking-sphere period of the explicit form $*d(N(u)^{-1})=-2\Omega_4/N(u)^2$, namely $-4\mathbb T$. After the normalized measure it is $-4$. The other boundary fluxes have positive scaling orders. Both endpoint graph factors are identified before taking their numerical periods.

Consequently (1) has been reduced to the explicit remaining zero relation

\[
\boxed{M^{\mathfrak m}+16L^{\mathfrak m}
-12\mathcal A^{\mathfrak m}+6\mathcal B^{\mathfrak m}=0.}
\tag{13}
\]

Equation (13) is not proved here. Opening the gradients in $\mathcal B$ gives a rational numerator involving $(z-u)\cdot(z-v)$. The complete numerator is integrable. Its naive decomposition into three separate squared-distance terms produces divergent critical doubled-propagator integrals. The combined rational form must therefore be retained when seeking an IBP or relative-Stokes primitive.

## Contour boundary warning

The [finite-contour branch](six-loop-kernel.md) analyzes the familiar complex-plane ladder representation. A tempting direct application of the four-positive-index banana contour formula to $L=B(0,1,1,2)$ omits the pole associated with the zero index $F_0$. The resulting rectangle integral diverges at an endpoint. An endpoint contribution must cancel that divergence; discarding it would not give a valid analytic identity, much less a canonical one.

This issue is concrete rather than a generic warning about motivic lifts. The positive kernels (8) and (11) avoid that contour defect and provide one route to a finite Stokes construction. A corrected contour representation may provide another, but its boundary term and the canonical ladder identification must both be preserved.

## Reproduction and next step

Run

```sh
uv run --no-project --with networkx==3.7 --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_relation.py
```

The [output](six-loop-relation.json) records nine successful graph-isomorphism and rational-kernel checks. These establish the stated finite algebraic ingredients; they do not test or prove (13).

The useful next targets are explicit: find a relative-Stokes primitive for the combined form in (13), or use (8) and (11) to reduce the two moments to common convergent iterated-integral words. The subsequent [Stokes search](six-loop-stokes-route.md) evaluates a standalone endpoint object exactly and rules out specified small current ansätze, but does not prove the zero combination or its full contour transport. A complete canonical version of (1) would place the unmarked $K_{3,4}$ amplitude in the span of marked amplitudes and products already represented in $V$. It would not, on its own, prove the all-graph coaction conjecture.
