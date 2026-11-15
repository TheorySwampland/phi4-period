# Recovery from a constant-term sequence

Status: a proposed complete proof of the implication “equal Martin sequences imply equal periods,” together with the graph-to-Laurent-polynomial bridge recorded separately by the research lead. The analytic argument below is original work in this exploration, not a theorem attributed to the supplied paper. It remains to be independently reviewed. The converse implication is untouched.

## Source and normalization

For a completed graph on $n$ vertices, put $H=G\setminus v$, $m=2n-4$, and $d=m-1$. Panzer–Yeats’ Corollary 5.20, equation `eq:martin-power-diagonal` in [the supplied source](../input/arxiv-2304.05299v2/source/main.tex), gives

$$
a_r=[x_1^r\cdots x_m^r]\Psi_H^{2r}
=\frac{(2r)!}{(r!)^m}M(G^{[r]}).
$$

The use of $\Psi$ in place of the Kirchhoff polynomial follows by complementing every spanning tree monomial. After setting $x_m=1$, define

$$
F_H(x_1,\ldots,x_d)=\frac{\Psi_H(x_1,\ldots,x_d,1)^2}{x_1\cdots x_d}.
$$

Homogeneity of $\Psi_H^{2r}$ gives $a_r=\operatorname{CT}(F_H^r)$. The change of variables $x_j=e^{y_j}$ gives

$$
P(H)=\int_{\mathbb R^d} F_H(e^y)^{-1}\,dy.
$$

Thus the desired recovery direction becomes a question about a positive Laurent polynomial. Equal raw Martin sequences must first be shown to have equal $n$: otherwise the displayed factorial normalization differs. The research lead’s size lemma supplies this step.

## Analytic statement

Let

$$
F(x)=\sum_{a\in A}c_a x^a,
\qquad c_a>0,
\qquad A\subset\mathbb Z^d\text{ finite}.
$$

Assume

1. $0$ lies in the interior of $\operatorname{conv}(A)$.
2. The exponent-difference lattice $\langle a-b:a,b\in A\rangle_{\mathbb Z}$ is all of $\mathbb Z^d$.

Then the sequence $\bigl(\operatorname{CT}F^r\bigr)_{r\geq0}$ determines

$$
I_F(s)=\int_{\mathbb R^d}F(e^y)^{-s}\,dy
\qquad(\operatorname{Re}s>0).
$$

“Determines” means that any two Laurent polynomials satisfying these hypotheses and having the same constant-term sequence have the same $I_F$. The reconstruction by analytic continuation need not be efficient or numerically stable.

The lattice hypothesis is essential. The polynomials $F_k(x)=x^k+2+x^{-k}$ have the same constant-term sequence $\binom{2r}{r}$ for every positive integer $k$, while $I_{F_k}(1)=1/k$. Their exponent-difference lattices are $k\mathbb Z$. This is an example outside the graph class, not a counterexample to the research proposition.

## Positive geometry

Write

$$
\phi(y)=\log F(e^y),\qquad \lambda=\min_{y\in\mathbb R^d}F(e^y).
$$

The Hessian of $\phi$ is the covariance matrix of the exponent vectors under the strictly positive probability weights $c_a e^{a\cdot y}/F(e^y)$. It is positive definite because the exponent vectors affinely span $\mathbb R^d$.

The interior hypothesis gives $\epsilon>0$ such that

$$
\max_{a\in A}a\cdot y\geq\epsilon\lVert y\rVert.
$$

Consequently $\phi(y)\geq\epsilon\lVert y\rVert+\log(\min c_a)$. In particular, $\phi$ is proper and strictly convex, has a unique minimum $y_*$, and has a positive-definite Hessian there. The integral $I_F(s)$ converges absolutely for every $\operatorname{Re}s>0$.

Put $E(y)=\phi(y)-\log\lambda$. Let $\rho_F(E)$ be the density of the pushforward of Lebesgue measure by $y\mapsto E(y)$. Then

$$
I_F(s)=\lambda^{-s}\int_0^\infty e^{-sE}\rho_F(E)\,dE.
$$

For $E>0$, the level set is compact and regular. The density is real analytic throughout $(0,\infty)$. One direct construction writes $y=y_*+r(E,\omega)\omega$ with $\omega\in S^{d-1}$. Strict convexity gives $\partial_r\phi(y_*+r\omega)>0$ for $r>0$, so the analytic implicit-function theorem gives the locally analytic radius $r(E,\omega)$. The formula

$$
\rho_F(E)=\int_{S^{d-1}}
\frac{r(E,\omega)^{d-1}}
{\partial_r\phi(y_*+r(E,\omega)\omega)}\,d\omega
$$

is analytic in $E$ locally at every positive $E$, by compactness of the sphere and a uniform local holomorphic extension. An equivalent proof by analytic flow on compact level sets is recorded in [the density note](density-analyticity.md).

Near $y_*$, the real analytic Morse lemma gives real analytic coordinates $y=Y(z)$ with positive Jacobian determinant $J(z)$ and

$$
E(Y(z))=z_1^2+\cdots+z_d^2.
$$

Integrating in polar coordinates gives a convergent expansion

$$
\rho_F(E)=\frac12 E^{d/2-1}\int_{S^{d-1}}J(\sqrt E\,\omega)\,d\omega
=E^{d/2-1}\sum_{j\geq0}h_j E^j.
$$

Odd Taylor terms of $J$ vanish under sphere integration. This is a convergent germ, not merely a formal asymptotic expansion.

## Saddle calculation

Let $a_r=\operatorname{CT}F^r$. Shifting each coefficient contour to radius $e^{(y_*)_j}$ gives

$$
a_r=\frac1{(2\pi)^d}\int_{[-\pi,\pi]^d}
F(e^{y_*+i\theta})^r\,d\theta.
$$

The triangle inequality gives $|F(e^{y_*+i\theta})|\leq\lambda$. Equality holds precisely when all phases $e^{ia\cdot\theta}$ are equal. The full exponent-difference lattice therefore makes $\theta=0$ the unique equality point on the torus. Outside any fixed neighborhood of this point the contribution is exponentially smaller than $\lambda^r$.

The coefficient comparison can be made directly, without deforming contours. Expand

$$
\phi(y_*+z)=\log\lambda+\frac12 z^TQz+\sum_{k\geq3}\phi_k(z),
$$

where $\phi_k$ is homogeneous of degree $k$. Rescale $z=u/\sqrt r$ for the real Laplace integral and $z=iu/\sqrt r$ for the torus integral. In either expansion a product with multiplicities $p_k$ has total degree $K=\sum k p_k$, number of factors $P=\sum p_k$, and order $r^{-j}$ with $j=K/2-P$. Its real Laplace sign is $(-1)^P$, while its torus factor is $i^K$. Odd $K$ vanishes under the centered Gaussian. For even $K$ the ratio is

$$
\frac{i^K}{(-1)^P}=(-1)^{K/2-P}=(-1)^j.
$$

Every term at the same order therefore has this same sign ratio. The usual finite-order Laplace and saddle expansions, justified by Taylor expansion on a shrinking neighborhood and exponentially small complementary tails, give

$$
\boxed{
a_r\sim\frac{\lambda^r}{(2\pi)^d}
\sum_{j\geq0}(-1)^j h_j\Gamma(d/2+j)r^{-d/2-j}.
}
$$

No global deformation of the positive orthant to the torus is assumed. Equivalently, in the analytic Morse coordinate above the real Gaussian coefficient of degree $2j$ is

$$
\pi^{d/2}\frac{\Delta^jJ(0)}{4^j j!},
$$

The same coefficients without the alternating sign occur in the local Laplace integral over the real domain, namely

$$
I_F(s)\sim\lambda^{-s}\sum_{j\geq0}h_j\Gamma(d/2+j)s^{-d/2-j}
\qquad(s\to+\infty).
$$

For the leading term, if $Q=\operatorname{Hess}\phi(y_*)$, the formulas specialize to

$$
a_r\sim\frac{\lambda^r}{(2\pi r)^{d/2}\sqrt{\det Q}},
\qquad
I_F(s)\sim\frac{\lambda^{-s}(2\pi/s)^{d/2}}{\sqrt{\det Q}}.
$$

The one-dimensional example $F=x+2+x^{-1}$ gives $a_r=\binom{2r}{r}$ and $I_F(s)=\Gamma(s)^2/\Gamma(2s)$, consistent with the signs and normalization above.

## Recovery argument

Suppose $F_1$ and $F_2$ have equal constant-term sequences and satisfy the hypotheses. The saddle expansion gives

$$
\lambda_i=\lim_{r\to\infty}a_r^{1/r}.
$$

Thus the minima agree. If the dimensions were not already fixed, the exponent of $r$ in the leading term would determine $d$ as well. Uniqueness of a full asymptotic expansion then shows $h_{1,j}=h_{2,j}$ for every $j$. Concretely, each coefficient is recovered by subtracting the preceding terms and taking the corresponding scaled limit.

The convergent Morse expansions imply $\rho_{F_1}(E)=\rho_{F_2}(E)$ on some interval $0<E<\delta$. Both densities are real analytic on the connected interval $(0,\infty)$, so the real analytic identity theorem gives equality everywhere there. Their Laplace transforms agree, hence

$$
I_{F_1}(s)=I_{F_2}(s)\quad\text{for }\operatorname{Re}s>0.
$$

In particular, their positive real integrals at $s=1$ agree.

## Graph application and remaining direction

To apply the analytic statement to $F_H$, the graph bridge must establish the two hypotheses:

* Convergence of the given period forces $0$ into the interior of the Newton polytope of $F_H$. A separating direction otherwise yields an infinite cylinder on which $F_H$ stays bounded above.
* Connectedness of the cycle matroid of $H$ implies that differences of spanning-tree incidence vectors generate the full root lattice $\{u\in\mathbb Z^m:\sum u_e=0\}$. The support of $\Psi_H^2$ contains differences of the support of $\Psi_H$ by fixing one summand. Setting $x_m=1$ projects that root lattice isomorphically onto $\mathbb Z^{m-1}$.

The research lead records the completed bridge in [the graph note](graph-bridge.md). The converse implication, equality of one integral $I_{F_H}(1)$ forcing equality of its entire constant-term sequence, does not follow from the analytic argument. It remains the outstanding direction of the specified proposition.

## Boundary of the converse

The analytic hypotheses alone cannot imply the converse, even for positive integer coefficients, the same dimension, and full exponent-difference lattice. Put

$$
Q(x)=x+2+x^{-1}=\frac{(1+x)^2}{x},
\qquad F_1=6Q,\qquad F_2=Q^2.
$$

Both Laurent polynomials satisfy the two hypotheses above in dimension one. Their positive real integrals agree:

$$
I_{F_1}(1)=\frac16\int_0^\infty\frac{dx}{(1+x)^2}=\frac16,
\qquad
I_{F_2}(1)=\int_0^\infty\frac{x\,dx}{(1+x)^4}
=B(2,2)=\frac16.
$$

Their constant terms already differ, $\operatorname{CT}F_1=12$ and $\operatorname{CT}F_2=6$. More generally,

$$
\operatorname{CT}(F_1^r)=6^r\binom{2r}{r},
\qquad
\operatorname{CT}(F_2^r)=\binom{4r}{2r}.
$$

This is not a graph counterexample: these polynomials are not obtained from admissible decompletions by the specified construction. In dimension one that construction has two edges and gives $Q$ itself; in particular, $F_2$ has exponents outside $\{-1,0,1\}$. The unresolved graph statement therefore requires additional rigidity: equality of the single Laplace value $I(1)$ would have to force equality of the entire density for this special graph family. Positivity, convexity, integrality, lattice saturation, and real analyticity do not provide that rigidity by themselves.

## Relation to the announced Mellin approach

[Panzer’s September 2025 talk](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf) discusses Mellin transforms and Apéry recovery; its PDF page 35 still states recovery as a conjecture. Pages 40–43 connect torus coefficients and positive-domain Mellin moments. The argument above supplies a different route through the full saddle expansion and real analytic density, without needing a recurrence-transfer theorem or a choice of Apéry solution.

The slide notation must be handled carefully: the coefficient sequence is $a_r=\binom{2r}{r}A_r$, where $A_r=M(G^{[r]})/(r!)^{m-2}$. A recurrence for $A_r$ cannot be transferred literally to the unnormalized Mellin moments. The doubled triangle already shows this: $A_r=1$ but $I(s)=\Gamma(s)^2/\Gamma(2s)$.
