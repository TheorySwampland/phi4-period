# Collision distinction for the three-star triangle

Research date: 2026-11-15. The minimal internal triangle with boundary-degree profile \((2,2,1,1)\) has three labeled attachment patterns. Their collision behavior distinguishes every pair, even after multiplication by a rational function of boundary distances. In the two path patterns, the relevant leading powers are **cubic logarithm versus single logarithm**, not the previously tentative quadratic-versus-single logarithm.

This is a local kernel result for generic boundary data. It does not exclude equality after integration against a particular exterior, larger insertion supports, or additive identities retaining other graph terms.

## Kernel and attachment classification

Use \(g(u)=|u|^{-2}\) and \(d\mu(u)=d^4u/\pi^2\). Join three integrated vertices \(x,y,z\) in a triangle. Each receives two unit spokes to distinct boundary vertices. For boundary pairs \(E_1,E_2,E_3\), write

\[
\mathcal T(E_1,E_2,E_3)
=\int d\mu(x)d\mu(y)d\mu(z)\,
g(x-y)g(y-z)g(z-x)
\prod_{a\in E_1}g(x-a)
\prod_{b\in E_2}g(y-b)
\prod_{c\in E_3}g(z-c).
\]

Permuting the three pairs relabels the integrated vertices and does not change the kernel.

Fix distinct boundary labels \(A,B,C,D\), with degrees \(2,2,1,1\). The spoke pairs form a loopless multigraph on these four labels with that degree sequence. Up to permutation of the three internal vertices, there are precisely

\[
\begin{aligned}
\mathcal T_0&=\mathcal T(AB,AB,CD),\\
\mathcal T_1&=\mathcal T(AC,AB,BD),\\
\mathcal T_2&=\mathcal T(AD,AB,BC).
\end{aligned}
\tag{1}
\]

The last two are related by exchanging \(C,D\), or by exchanging \(A,B\), but are distinct kernels at the same fixed boundary positions. Every kernel in (1) converges for distinct generic boundary points. At a pinned boundary collision of a subset of the integrated vertices, the number of incident spokes is at most two; all local convergence degrees are positive. Free internal collisions and the infinity sectors are also strictly convergent.

## Main collision formula

Put \(A=0\), \(C=\epsilon e\), with \(|e|=1\), and keep \(B,D\) distinct and nonzero. Let \(L=\log(1/\epsilon)\), using a fixed reference length. Then

\[
\boxed{\begin{aligned}
\mathcal T_1
&=\frac{4}{3}\,g(B)^2g(D)\,L^3+O(L^2),\\
\mathcal T_2
&=12\zeta(3)\,g(B)^2g(D)\,L+o(L).
\end{aligned}}
\tag{2}
\]

Changing the reference length alters only lower logarithmic orders. The second formula, including control of the exterior region, is proved in [the tetrahedral cluster note](triangle-cluster-residue.md) and [its exterior estimate](triangle-outside-bound.md). The first formula is derived below by two nested bubble convolutions and a final shifted bubble.

In particular,

\[
\frac{\mathcal T_1}{\mathcal T_2}
\sim\frac{L^2}{9\zeta(3)}.
\tag{3}
\]

## Normalized bubble formula

For any \(r,\rho>0\), the normalized angular average in four dimensions is

\[
\frac1{|S^3|}\int_{S^3}g(r\omega-\rho e)\,d\omega
=\frac1{\max(r^2,\rho^2)}.
\tag{4}
\]

For \(r<\rho\), this is the mean-value property of the harmonic function \(g\) on a ball avoiding its pole. The expression is symmetric in \(r,\rho\), proving the other case; the equality case follows by integrability and continuity.

Thus, for \(0<\epsilon<\delta\) and a nonnegative integer \(p\),

\[
\begin{aligned}
B_p(\epsilon,\delta)
&=\int_{|x|<\delta}d\mu(x)\,
g(x)g(x-\epsilon e)
\bigl(\log(\delta/|x|)\bigr)^p\\
&=2\epsilon^{-2}\int_0^\epsilon
r\bigl(\log(\delta/r)\bigr)^p\,dr
+2\int_\epsilon^\delta
\frac{\bigl(\log(\delta/r)\bigr)^p}{r}\,dr\\
&=\frac{2}{p+1}\bigl(\log(\delta/\epsilon)\bigr)^{p+1}
+O\!\left((1+\log(\delta/\epsilon))^p\right).
\end{aligned}
\tag{5}
\]

In particular \(B_0=1+2\log(\delta/\epsilon)\). The first integral in (5) explicitly retains the inner collision region; it is not discarded as a boundary or contact term.

## The first convolution

For \(x,y\) close to \(0\), define the box

\[
\Phi(x,y)=\int d\mu(z)\,
g(z-x)g(z-y)g(z-B)g(z-D).
\]

Let \(h(z)=g(z-B)g(z-D)\), which is smooth near the origin. Uniformly for \(x,y\) in a sufficiently small fixed ball,

\[
\Phi(x,y)=2h(x)\log(1/|x-y|)+O(1).
\tag{6}
\]

To prove this, choose a fixed-radius cutoff about \(x\). The constant part \(h(x)\) gives the logarithmic bubble coefficient two from (4)–(5). In the remaining local integral, \(h(z)-h(x)=O(|z-x|)\); the extra factor makes its integral uniformly bounded as \(y\to x\). Outside the cutoff, the moving poles are separated, while the fixed poles at \(B,D\) are locally integrable and infinity is integrable. This proves the uniform remainder.

For the aligned path \(\mathcal T_1\), factor off the two spokes at \(x\):

\[
\mathcal T_1
=\int d\mu(x)\,g(x)g(x-\epsilon e)H(x),
\]

where

\[
H(x)=\int d\mu(y)\,
g(y)g(y-B)g(x-y)\Phi(x,y).
\tag{7}
\]

## The second convolution

Let \(r=|x|\). Splitting the \(y\)-integration in (7) into a fixed small ball and its complement, and applying (6), gives

\[
H(x)=2g(B)^2g(D)\bigl(\log(1/r)\bigr)^2
+O(1+\log(1/r)).
\tag{8}
\]

Here is the coefficient calculation and the remainder control. On the small ball, replace \(g(y-B)\) by \(g(B)+O(|y|)\) and \(h(x)\) by \(h(0)+O(r)\). The leading integral is

\[
\int_{|y|<\delta}d\mu(y)\,
g(y)g(x-y)\log(1/|x-y|).
\]

Changing variables \(v=x-y\) changes the cutoff only on a bounded annulus away from its singularities. Formula (5) with \(p=1\) therefore gives

\[
\bigl(\log(1/r)\bigr)^2+O(1+\log(1/r)).
\]

The \(O(1)\) remainder in (6) integrates to an ordinary bubble, hence contributes \(O(1+\log(1/r))\). The factor \(O(|y|)\) removes its logarithmic radial divergence and contributes a bounded term. Finally \(O(r)\log^2(1/r)\) is bounded. The estimates are uniform in the direction of \(x\).

The complementary \(y\)-region is uniformly bounded. For \(|y|\geq\delta\) and sufficiently small \(|x|\), \(g(x-y)\leq4g(y)\). The positive Schwinger representation of the box has a denominator equal to a nonnegative linear combination of external squared distances. Replacing \(x\) by \(0\) changes each nonzero such distance by a factor bounded below by \(1/4\); the previously zero distance can only add a nonnegative term. Since the box denominator has power two,

\[
\Phi(x,y)\leq16\Phi(0,y).
\]

Thus the complementary integral is bounded by

\[
64\int_{|y|\geq\delta}d\mu(y)\,
g(y)^2g(y-B)\Phi(0,y)<\infty.
\tag{9}
\]

The only marginal clusters of this coalesced two-variable integral at the origin contain \(y\), and are removed by the cutoff. At \(B,D\), free internal collisions, and infinity, all convergence degrees are strict. Equivalently, bounded-bubble estimates control the fixed collisions at \(B,D\), and the box decays sufficiently at infinity. This proves (8) with no omitted integration region.

## The third logarithm

Insert (8) into (7) and apply (5) with \(p=2\). The main term is

\[
2g(B)^2g(D)\cdot\frac23L^3
=\frac43g(B)^2g(D)L^3.
\]

The error in (8) contributes \(O(L^2)\), by the same bubble formula. The inner region \(|x|=O(\epsilon)\) is included in the first term of (5) and is \(O(L^2)\), so it cannot change the cubic coefficient.

The region \(|x|\geq\delta\) is uniformly \(O(1)\), because \(g(x-\epsilon e)\leq4g(x)\) there and the resulting coalesced integral with that cutoff converges. For clarity, at the fused point \(0\) the numbers of external spokes on \(x,y,z\) are \(2,1,0\). The only marginal clusters are

\[
\{x\},\qquad\{x,y\},\qquad\{x,y,z\}.
\]

All contain \(x\) and are excluded by \(|x|\geq\delta\). Every other collision cluster has positive convergence degree. For a free cluster of two or three internal vertices, those degrees are respectively \(4-2=2\) and \(8-6=2\); at \(B\) at most two spokes are incident, and at \(D\) only one. The strict infinity estimates are unchanged by fusing the two external points. A finite dyadic partition by these cluster scales therefore gives convergent geometric sums. This completes the first formula in (2).

The three marginal sets form a nested flag. The successive normalized bubble factors are two, and the ordered three-scale integration supplies \(1/3!\), consistently with \(2^3/3!=4/3\). The convolution proof above, rather than this flag mnemonic, establishes the coefficient and remainder.

## The primitive split cluster

For \(\mathcal T_2\), each internal vertex has one spoke tending to the fused point. Its local coalesced kernel is

\[
g(x)g(y)g(z)g(x-y)g(y-z)g(z-x).
\]

It has no marginal proper origin cluster. The projective residue is twice the tetrahedron period:

\[
2P(K_4)=12\zeta(3).
\]

One rigorous positive squeeze keeps every inner region. Integrating two variables over all space at fixed third variable gives \(P(K_4)/|y|^2\), so the remaining shifted bubble gives an upper bound \(P(K_4)(1+2L)\). Restricting the two projective variables to radius \(M\) gives the same expression with \(P_M\uparrow P(K_4)\) and cutoff divided by \(M\). Taking \(\epsilon\to0\), then \(M\to\infty\), fixes the coefficient. Smooth far spokes freeze to \(g(B)^2g(D)\); the [exterior estimate](triangle-outside-bound.md) is uniformly bounded. The detailed argument in [triangle-cluster-residue.md](triangle-cluster-residue.md) yields the second formula in (2).

## The repeated-pair pattern

To distinguish \(\mathcal T_0\) from either path, let \(C,D\to O\), with \(A,B,O\) distinct. Write

\[
\mathcal D=q_{AB}q_{AO}q_{BO}.
\]

The vertex carrying \(CD\) gives one logarithmic bubble. The remaining two-vertex kernel has pairs \(AB,AB\), joined to \(O\); completion by the external triangle gives \(K_5\). Consequently

\[
\mathcal T_0=\frac{12\zeta(3)}{\mathcal D}\,L+O(1).
\tag{10}
\]

For either path, the two merging spokes are on different vertices and the limit is convergent. The resulting three-boundary insertion has pairs \(AO,AB,BO\). Completion by its external triangle gives the octahedron \(K_6\) minus a perfect matching. The established period evaluations therefore give

\[
\mathcal T_1,\mathcal T_2\longrightarrow
\frac{20\zeta(5)}{\mathcal D}.
\tag{11}
\]

The prefactors follow from the three-point conformal weights, which are two at each of \(A,B,O\), and the supplied completion identity. The values \(6\zeta(3)\) and \(20\zeta(5)\) are already used in [the exact small-range result](counterexample.md#exact-small-graph-result).

For convergence in (11), the fused point has only two incident spokes in total, on different centers. Every subset of internal vertices has positive collision degree: even the full triangle has only five singular edges in twelve dimensions. The usual local bubble bounds therefore give uniform integrability as the two boundary points coalesce. This is a finite limit, not a formal substitution into a divergent integral.

## Rational boundary multiplier obstruction

The asymptotic ratios are

\[
\frac{\mathcal T_1}{\mathcal T_2}
\sim\frac{L^2}{9\zeta(3)}
\quad(C\to A),
\qquad
\frac{\mathcal T_0}{\mathcal T_i}
\sim\frac{3\zeta(3)}{5\zeta(5)}L
\quad(C\to D,\ i=1,2).
\]

A rational function of boundary squared distances restricts along a generic linear collision path to a rational function of \(\epsilon\). Its first nonzero asymptotic term is a power \(c\epsilon^m\), never a nonzero power of \(\log(1/\epsilon)\). Hence no two distinct kernels in (1) are rationally proportional on generic configurations.

This resolves the proposed local three-star opening for profile \((2,2,1,1)\). A combination of even moments or Green identities cannot cancel all other terms and leave an ambient-independent two-term identity among these distinct unit-edge triangle insertions with rational boundary factors.

It remains possible for different kernels to have equal integrals against a particular exterior, or for a larger additive identity to retain other insertions. The collision results do not establish the unrestricted numerical-period converse.
