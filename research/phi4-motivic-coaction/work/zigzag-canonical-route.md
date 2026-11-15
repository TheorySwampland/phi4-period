# Canonical zigzag route

## Status

This batch establishes a canonical loop-insertion formula valid for every zigzag graph. It expresses the next graph amplitude as a specified rational rectangle period over the preceding graph's parameter cell. The formula generalizes the explicit $Z_5$ calculation and retains both frames.

A subsequent [Green–Stokes batch](zigzag-green-route.md) supplies the finite coefficient identity, a canonical graphical base, and the framed collision specialization. It also identifies a remaining total-diagram boundary cone; those components are not combined into an all-loop evaluation without that further comparison.

The next [first-append calculation](zigzag-first-append.md) closes that comparison for $f_{20}=F_2$ and $f_{21}$ by a specific retained-kernel homotopy. It does not yet give the uniform induction required for all zigzag words.

It does not yet prove

\[
I_{Z_n}^{\mathfrak m}
=4\frac{(2n-2)!}{n!(n-1)!}
\left(1-\frac{1-(-1)^n}{2^{2n-3}}\right)
\zeta^{\mathfrak m}(2n-3)
\tag{1}
\]

for all $n$, or its first additional case
$I_{Z_5}^{\mathfrak m}=441\zeta^{\mathfrak m}(7)/8$.
Those are explicit remaining evaluations, not conclusions inferred from their known numerical versions. The new correspondence and the proposed graphical-function bridge below await the later review specified by the entry.

## Eligible-edge insertion

Let $H$ be a nonexceptional target graph with a trivalent vertex $o$. Its neighbors are $a,b,c$, and its incident parameters are

\[
ao=\alpha,\qquad bo=\beta,\qquad co=\gamma.
\]

Assume $b$ is also trivalent. Construct $G$ by replacing $o$ with vertices $e,d$ and the five edges

\[
ae=v,\qquad cd=t,\qquad
ed=\ell,\qquad eb=k,\qquad db=s.
\]

All other edges are unchanged. The operation adds one vertex and two edges, so $h_G=h_H+1$ and $N_G=2h_G$. After identifying $e$ with the old $o$, it is a Henneberg II move: delete $oc$, add $d$, and join $d$ to $o,c,b$. Thus it preserves the Laman-circuit inequalities proved equivalent to primitivity in [graph-route.md](graph-route.md). The degree of $b$ rises from three to four; the new vertices $e,d$ are trivalent, and the other degrees are unchanged. Consequently $G$ remains in the target class.

Here is the canonical period formula:

\[
\boxed{
I_G^{\mathfrak m}
=\left[
\int_{\sigma_H}\frac{\Omega_H}{\Psi_H^2}
F\!\left(\frac{\alpha}{\beta},\frac{\gamma}{\beta}\right)
\right]^{\mathfrak m},}
\qquad
F(X,Y)=\int_0^X\int_0^Y\frac{dx\,dy}{x+y+xy}.
\tag{2}
\]

The brackets mean the framed realization of the complete rational integral, with the rectangle variables included. This is not multiplication of $I_H^{\mathfrak m}$ by a constant period.

### Rational correspondence

Put $L=k+\ell+s$ and perform the positive triangle-to-star transformation

\[
A=\frac{k\ell}{L},\qquad
B=\frac{ks}{L},\qquad
C=\frac{\ell s}{L}.
\]

Writing $D=AB+AC+BC$, its inverse and measure are

\[
\ell=\frac DB,\qquad k=\frac DC,\qquad s=\frac DA,
\qquad
L=\frac{D^2}{ABC},
\]

\[
\frac{d\ell\,dk\,ds}{L^2}
=\frac{dA\,dB\,dC}{D}.
\tag{3}
\]

The graph-polynomial identity and the subsequent series merges give

\[
\Psi_G=L\,\Psi_H(\alpha,\beta,\gamma,\ldots),
\qquad
\alpha=v+A,\quad\beta=B,\quad\gamma=t+C.
\tag{4}
\]

These identities are local: the unchanged graph can be arbitrary. They follow by the same spanning-forest classification as the general star-triangle formula; the series identity is substitution by the sum of the two series parameters.

Fix a projective gauge on an unchanged edge. The complete physical form then becomes

\[
\frac{\Omega_G}{\Psi_G^2}
=
\frac{\Omega_H}{\Psi_H^2}
\wedge
\frac{dA\,dC}{A\beta+AC+\beta C}.
\]

The original positive chain maps bijectively in its interior to

\[
\sigma_H,\qquad 0<A<\alpha,\quad0<C<\gamma.
\]

Finally $A=\beta x$, $C=\beta y$ gives (2). The finite faces $A=\alpha$, $C=\gamma$ are the old faces $v=0$, $t=0$. All zero, infinite and collapsed faces are retained on a common proper resolution of the rational correspondence. The top forms agree there, and the positive chain has multiplicity-one pushforward to both sides. This is the canonical relative-period argument used for the earlier star-triangle and Henneberg identities.

The transformed integrand is positive and convergent because the original target graph is primitive. In particular, the corner at $A=C=0$ is an integrable two-dimensional corner, not a discarded polar contribution.

## All-loop zigzag recurrence

Use the standard completed zigzag

\[
\widehat Z_n=C_{n+2}(1,2),
\qquad Z_n=\widehat Z_n\setminus\{0\}.
\]

The cyclic labels are $0,1,\ldots,m-1$, where $m=n+2$. In $Z_n$, vertex $1$ is trivalent with neighbors $m-1,2,3$, and vertex $2$ is trivalent. Apply the preceding insertion with

\[
o=1,\qquad a=m-1,\qquad b=2,\qquad c=3.
\]

The resulting completion is the next circulant. An explicit cyclic order is

\[
0,e,d,2,3,\ldots,m-1.
\]

In that order, every vertex has exactly its two nearest and two next-nearest cyclic neighbors. For example, $e$ has neighbors $0,d,2,m-1$; $d$ has neighbors $0,e,2,3$; vertex $2$ has neighbors $e,d,3,4$. All other adjacencies are inherited. Thus the resulting graph is $Z_{n+1}$.

This proves a canonical insertion recurrence for every $n\geq3$:

\[
\boxed{
I_{Z_{n+1}}^{\mathfrak m}
=\left[
\int_{\sigma_{Z_n}}\frac{\Omega_{Z_n}}{\Psi_{Z_n}^2}
F\!\left(
\frac{\alpha_{1,m-1}}{\alpha_{1,2}},
\frac{\alpha_{1,3}}{\alpha_{1,2}}
\right)
\right]^{\mathfrak m}.}
\tag{5}
\]

At the next step the eligible edge is $ed$, corresponding to the new labels $1,2$. Its parameter is $\ell=D/B$ on the current correspondence. Thus repeated application of (5) is a completely specified nested rational integral, with the marked parameters carried by (3)–(4).

Equation (5) is an actual all-loop relation of the canonical amplitudes to explicit decorated integrals. It is not a scalar recurrence in the numbers $I_{Z_n}$: the inserted rectangle depends on the preceding graph's marked parameters. Determining how that moving rectangle acts on the relevant relative classes is precisely the remaining evaluation problem.

The first new instance, including the explicit graph identification, polynomial and Jacobian checks, is recorded in [zigzag-five-integral.md](zigzag-five-integral.md). Its certificate contains the $130$ spanning-tree monomials of $Z_5$ and the $45$ of $W_4$. These computational checks are evidence for the displayed local calculation; the all-$n$ conclusion uses the local identity and the cyclic adjacency argument above.

## First unevaluated kernel

The $Z_5$ note combines (2) with the successful $W_4$ Henneberg integration. The wheel rectangle $F$ is replaced by

\[
\mathcal F(X,Y)=
\int_0^X\int_0^Y
\frac{d\alpha\,d\beta}{\alpha+\beta+\alpha\beta}
F\!\left(\frac{\alpha}{\beta},\frac1\beta\right).
\]

With $T=XY+X+Y$, the remaining integral is

\[
\left[
\int_{X,Y>0}\frac{dX\,dY}{T}\,
\mathcal F(X,Y)
\left\{
\frac1X\log\left(1+\frac{X^2}{T}\right)
+\frac1Y\log\left(1+\frac{Y^2}{T}\right)
+\log\left(1+\frac1T\right)
\right\}
\right]^{\mathfrak m}.
\tag{6}
\]

All logarithms have their positive rational paths. The nested rectangle is not visibly symmetric in $X,Y$, so the wheel's equality of its two rim-sector evaluations cannot simply be reused. The problem left by the finite calculation is the reduction of (6) to convergent weight-seven words, followed by motivic word identities.

This exact integrand is reusable. It avoids leaving the next step as an unspecified “motivic lift” of a numerical five-loop evaluation.

## Position-space append kernel

There is also a concrete step toward the Brown–Schnetz graphical-function proof. Assume the canonical position-space comparison already recorded in [position-space-route.md](position-space-route.md). Write a four-vector in coordinates

\[
x=(\xi,\eta),\qquad \eta\in\mathbb R^3,
\qquad r=\|\eta\|,\qquad w=\xi+ir.
\]

After an algebraic orthogonal change on a finite square-root cover, an external point is $z=a+ib$ with $b>0$. Let $c\in\{0,1\}$ be the extra fixed anchor. For a rotationally invariant preceding integrand $f(w)$, the normalized append convolution is

\[
\mathcal A_cf(z)=
\frac1{\pi^2}
\int_{\mathbb R^4}
\frac{f(x)\,d^4x}{|x-c|^2|x-z|^2}.
\tag{7}
\]

The normalization in its canonical interpretation is the Tate factor $\mathbb T^{-1}$ from the position-space comparison, not the numerical insertion of $\pi^{-2}$ into a motivic expression.

For an actual preceding graph integral, its rotational invariance can be implemented on the combined rational period. On the chart $\eta\ne r e_1$, the Householder matrix with vector $\eta-r e_1$, followed by a fixed reflection preserving $e_1$, is an algebraic orientation-preserving rotation sending $\eta$ to $r e_1$. Apply it to every internal transverse coordinate of the preceding graph. It fixes the anchors $0,1$, preserves all internal norms and has determinant one. Differential terms from its dependence on the outer coordinates vanish when wedged with the full outer volume form. Thus the use of $f(w)$ retains the inner graph's framed integral, rather than appealing only to equality of rotationally invariant numerical functions. The excluded axis charts are included in the common relative resolution.

Let $\tau$ be the cosine of the angle between $\eta$ and the transverse component of $z$. The remaining circle angle has period $2\pi$, and the nonconstant angular factor is the rational interval integral

\[
2\pi\int_{-1}^1
\frac{d\tau}{A-B\tau},
\quad
A=(\xi-a)^2+r^2+b^2,\quad B=2rb.
\]

It equals

\[
\frac{\pi}{rb}
\log\frac{(\xi-a)^2+(r+b)^2}
{(\xi-a)^2+(r-b)^2}
\]

by a rational logarithm-path substitution. Therefore, setting
$g(w)=(w-\bar w)f(w)$ and
$g_{\mathrm{new}}(z)=(z-\bar z)\mathcal A_cf(z)$ gives

\[
g_{\mathrm{new}}(z)=
\frac1\pi
\int_{\operatorname{Im}w>0}
\frac{g(w)\,d^2w}{(w-c)(\bar w-c)}
\log\frac{|w-\bar z|^2}{|w-z|^2}.
\tag{8}
\]

The whole logarithm ratio is retained. On the upper half-plane it is positive, and (8) is exactly the angular pushforward of the original convergent positive convolution.

The angular substitution is algebraic after adjoining $r$ and $h$ with

\[
r^2=\eta_1^2+\eta_2^2+\eta_3^2,\qquad
h^2=1-\tau^2
\]

and choosing their positive real sheets. A unit-circle coordinate gives
$\eta_1=r\tau$, $\eta_2=rhC$, $\eta_3=rhS$ with $C^2+S^2=1$. Its volume form is the product of $r^2dr\,d\tau$ and the algebraic circle form $C\,dS-S\,dC$, up to the consistent orientation. The circle framing is a known one-dimensional Tate/Artin-Tate period; over $\mathbb Q(i)$ its value is $\mathbb L^{\mathfrak m}/i$. Thus the factor written $1/\pi$ in (8) is canonically $2i/\mathbb L^{\mathfrak m}$. It is not calibrated inside an unknown graph-period space.

The collapsed angular faces and the positive square-root sheets are handled in the same way as the finite-cover quadric comparison: retain the closure of the real chain in a proper model, with all collapsed faces in the relative boundary. This supplies a rational-period kernel for the append operation, rather than just its differential equation.

When the separate plane integrals converge, reflection across the real axis rewrites (8) as the familiar Green-kernel expression

\[
g_{\mathrm{new}}(z)=
-\frac1\pi\int_{\mathbb C}
\frac{g(w)}{(w-c)(\bar w-c)}
\log|w-z|^2\,d^2w.
\tag{9}
\]

The upper-half-plane form (8) is preferable for the canonical comparison because it retains the original positive angular logarithm.

## Precise single-valued gap

[zigzag-source.md](zigzag-source.md) records the version-locked source formulas. Brown–Schnetz constructs a finite polylogarithmic numerator at every fixed loop order and proves the graph evaluation by analytic uniqueness. The MZV coefficient identities used in that construction already have motivic versions, notably Brown's Theorem 4.3 for Hoffman words. Coefficient arithmetic is therefore not the principal remaining obstruction.

The finite word-side comparison is now constructed in [green-coefficient-theorem.md](green-coefficient-theorem.md). It specifies the coefficient system, the twisted anti-diagonal chain, an explicit algebraic one-form primitive, and the four puncture boundary terms. Brown–Dupont's scalar theorem is used as framework; the coefficient extension is the recorded derivation, not an attribution to that source.

The Brown–Schnetz numerators are antisymmetric under $z\leftrightarrow\bar z$. Their formal monodromy makes the order-zero logarithm polynomial radial, so antisymmetry kills it. The remaining finite paths carry positive normal order. The Green theorem handles those terms by explicit flag coordinates and identifies the central circle with the Tate residue. The required coefficient identities and local normalization are supplied in [zigzag-motivic-coefficient.md](zigzag-motivic-coefficient.md).

The remaining canonical identification concerns the actual total graph-to-word comparison through successive outer integrations. Equality of generic fiber matrix coefficients cannot be inserted into an arbitrary outer integral. The supported boundary cone and a counterexample to that shortcut are recorded in [zigzag-green-route.md](zigzag-green-route.md). A proved induction invariant for the total cochain maps and their joint boundaries is still required.

The endpoint collision is now treated in [zigzag-collision-route.md](zigzag-collision-route.md). The relevant vertical logarithmic coefficients have order at least two by the primitive graph inequality, and a central-to-nearby framed diagram identifies the actual graph specialization. This does not eliminate the separate total-comparison issue at the preceding recursive integrations.

For $Z_5$, the formal endpoint coefficient is already explicit:

\[
\widehat S_{1,0}^{1}(2,1)
-\widehat S_{1,0}^{1}(1,2)
=\frac{441}{8}\zeta^{\mathfrak m}(7).
\]

It becomes a canonical graph evaluation only after the total append comparison, or after a direct finite reduction of (6). Neither condition is asserted complete.

## Evidence and next calculation

The [six-check $Z_5$ certificate](zigzag-five-certificate.py) and its [output](zigzag-five-certificate.json) verify the graph identification, Kirchhoff polynomials, local rational map and measure. The existing local triangle-star and Henneberg computations were reused, not redundantly rechecked.

The two most concrete next calculations are:

* Reduce the nested rational kernel (6) by the compact path and shuffle methods that evaluated $W_4$.
* Complete the total graph/word comparison through outer integration, using the coefficient Green theorem and collision specialization while retaining their supported boundary cone. This could transfer the existing motivic coefficient algebra to the whole zigzag family.

The new all-loop insertion formula (5) is unconditional within the recorded canonical rational-correspondence framework. The all-loop zeta evaluation (1), and therefore the corresponding enlargement of the coaction-stable odd-zeta algebra, remain open in this exploration.
