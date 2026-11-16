# Multivariate Lucas rigidity for rational core Gamma factors

Research date: 2026-11-15. A multivariate constant-term Lucas argument removes the arbitrary-rational-denominator gap for physical-constant Gamma multipliers between standard one-transition cores. It first eliminates every Gamma argument with a noninteger coefficient. The existing integer-form physical rigidity theorem then empties the counter.

This is a proposed general theorem, conditional on the Gamma-transfer, negative-index interpolation, and periodic saddle conclusions specified below. It is not a proof of the unrestricted equality-of-periods converse. No denominator scan or numerical Gamma computation is used.

## Statement and analytic premise

Let \(K_\nu(a,b,c)\), \(\nu=1,2\), be standard one-transition core families of nonunit primitive completed four-regular graphs. Initially suppose the two cores have the same number \(n\) of vertices. Put

\[
x=(a,b,c),\qquad r=a+b+c,
\qquad m=2n-4.
\]

Suppose a genuine homogeneous pointwise core identity has multiplier

\[
F(x)=\prod_L\Gamma(L(x))^{E_L},\qquad
E_{2r-L}=-E_L,\qquad
\sum_LE_LL=0.
\tag{1}
\]

The counter is finite and integral. Every \(L\) is a rational linear form with coefficient vector in \([0,2]^3\); \(0,2r\) are excluded and the self-complementary form \(r\) cancels. Let \(q\) clear all coefficient denominators and write \(L=N\cdot x/q\), where \(N\) is a nonnegative integer vector. All nonzero arguments are strictly positive on the interior cone.

The identity is assumed to supply, on every positive integer ray, the [Gamma-weighted transfer](gamma-period-transfer.md), negative-index interpolation, and [even-degree periodic saddle conclusion](chamber-gamma-cycle.md). In particular those results give, at each \(x\in\mathbb Z_{>0}^3\),

\[
\frac{M(K_2(x))}{M(K_1(x))}
=\frac{F_0(x)}{F(x)},\qquad
F_0(x)=\lim_{t\to0}F(tx)=\prod_LL(x)^{-E_L}.
\tag{2}
\]

This uses periodic constancy with value \(F_0(x)\); it does **not** set a higher-degree ray constant equal to one. The local equal-size charge in (1) is needed in the transfer and prime-block normalization.

**Theorem.** Under these premises, every argument with a noninteger coefficient has exponent zero. If, additionally, \(F\) is constant on a nonempty open part of \(r=1\), then the entire counter is empty: \(F\equiv1\), and the physical constant is one.

Thus the only remaining factors before imposing physical constancy belong to the twelve-pair integer full-cone class. The theorem concerns a pointwise homogeneous core identity; an isolated numerical period equality or a factor appearing only inside an unevaluated Barnes integral does not supply its hypotheses.

## Colored constant term and corner positivity

Write each core as a linear combination of its three corner graphs:

\[
K_\nu(a,b,c)=aK_{\nu,a}+bK_{\nu,b}+cK_{\nu,c}.
\]

Each corner is a four-regular smoothing of the removed vertex in the original graph. It need not be primitive. Nevertheless, every corner is four-edge-connected. To see this, take a nontrivial cut \(S\mid S^c\) of its vertices and let \(j\) of the removed vertex's four neighbors lie in \(S\). Write \(B\) for the number of surviving old edges crossing the cut. Assigning the removed vertex to the better original side gives an original cut of size

\[
B+\min(j,4-j)\geq6.
\]

The corner matching contributes \(\min(j,4-j)\) crossings except when \(j=2\) and the matching pairs within both sides; then it contributes zero. Thus the corner cut is at least four. Singleton cuts have size four by regularity. This uses the four distinct neighbors of a nonunit primitive four-regular graph.

Decomplete each corner at the same retained vertex. Its decompletion has \(m=2n-4\) labeled edges. Take three disjoint colored copies of these edge sets, retaining parallel copies as distinct variables, and let \(T_\nu\) be the spanning-tree polynomial of their union. It is multiaffine and homogeneous of degree \(n-2=m/2\). Define the integer Laurent polynomials

\[
Z_{\nu,i}=\frac{T_\nu^2}{\prod_{e\text{ of color }i}z_e},
\qquad
A_\nu(a,b,c)=\operatorname{CT}\prod_{i=a,b,c}Z_{\nu,i}^{x_i}.
\tag{3}
\]

The weighted tree-coefficient normalization gives

\[
M(K_\nu(a,b,c))
=\frac{(a!b!c!)^m}{(2r)!}\,A_\nu(a,b,c)
\qquad(a,b,c\in\mathbb Z_{\geq0},\ r>0).
\tag{4}
\]

For interior indices, the standard cores are primitive and these coefficients are positive. The three corner coefficients are positive as well. The needed packing criterion is [Nash–Williams, “Edge-Disjoint Spanning Trees of Finite Graphs” (1961), Theorem 1](https://doi.org/10.1112/jlms/s1-36.1.445), which explicitly permits parallel edges. For a partition of a corner decompletion into \(s\) blocks, add the deleted vertex as an extra singleton block. Summing the completed cut bounds gives at least \(2(s+1)\) crossing edges, and deleting its four incident edges leaves at least \(2(s-1)\). There are therefore two edge-disjoint spanning trees. Their total edge count is exactly \(m\), so they partition the decompletion edges. Their ordered pair contributes to \(A_\nu(e_i)\), proving

\[
A_\nu(e_i)>0.
\tag{5}
\]

No period at a corner is invoked. Corner periods may diverge; only finite tree coefficients enter this proof.

## Multivariate weak Lucas congruence

Frobenius in (3) gives, for a fixed nonnegative integer vector \(u\),

\[
A_\nu(pu+e_i)
\equiv A_\nu(u)A_\nu(e_i)\pmod p
\qquad(p>2).
\tag{6}
\]

The justification is a support bound. In \(Z_{\nu,i}\), exponent coordinates of color \(i\) lie in \([-1,1]\); the other coordinates lie in \([0,2]\). For \(p>2\), the only exponent vector divisible coordinatewise by \(p\) is zero. The constant term of the Frobenius product consequently factors. The general fixed-low-index version follows by the same bounded-support argument, but (6) suffices here.

Because the endpoint sizes agree, the prefactors in (4) cancel. Equations (1), (2), and Gamma recurrence yield the positive rational interior function

\[
H(x):=\frac{A_1(x)}{A_2(x)}
=\frac{F(x)}{F_0(x)}
=\prod_L\Gamma(1+L(x))^{E_L}
\qquad(x\in\mathbb Z_{>0}^3).
\tag{7}
\]

For a coordinate \(i\), define its finite positive Gamma boundary value

\[
B_i=\prod_L\Gamma(1+L(e_i))^{E_L}.
\]

This value is rational without any boundary period identity: evaluate (7) at one interior point \(qh+e_i\), with \(h\in\mathbb Z_{>0}^3\), and use the rational Pochhammer shift to divide back to \(e_i\). In general we do not assume that \(B_i=A_1(e_i)/A_2(e_i)\).

## Denominator-compatible prime block

Fix \(h\in\mathbb Z_{>0}^3\) and \(i\). For each argument put

\[
d_N=N\cdot h\in\mathbb Z_{>0},\qquad
c_{N,i}=N_i/q\in[0,2],
\]

and define

\[
b_{N,i}=
\begin{cases}
\{N_i/q\},&N_i/q\notin\mathbb Z,\\
1,&N_i/q\in\{0,1,2\}.
\end{cases}
\tag{8}
\]

Choose a sufficiently large prime \(p\equiv1\pmod q\). In each complete block of \(p\) factors of \((1+c)_{pd}\), exactly one factor is divisible by \(p\). The divisible factors are

\[
p b,\ p(b+1),\ldots,p(b+d-1).
\]

For fixed \(c,d\), sufficiently large \(p\) makes their valuations exactly one. The other factors in each block have product \(-1\) modulo \(p\). Hence

\[
\frac{(1+c)_{pd}}{p^d}
\equiv(-1)^d(b)_d\pmod p.
\tag{9}
\]

For integer \(c=0,1,2\), the value in (9) is always \(b=1\), not zero. For noninteger \(c\), the first divisible factor is \(p\{c\}\); the possible integer shift of \(1+c\) only changes its position inside the block.

The exact Gamma shift is

\[
H(pqh+e_i)=B_i\prod_N(1+c_{N,i})_{p d_N}^{E_N}.
\]

The total power of \(p\), and the total sign exponent, are both

\[
\sum_NE_Nd_N=q\sum_LE_LL(h)=0.
\]

Using (6), (7), and (9), and excluding the finitely many primes dividing the fixed positive corner and interior coefficients, gives

\[
B_i\prod_N(b_{N,i})_{d_N}^{E_N}
\equiv
\left[\prod_N(d_N!)^{E_N}\right]
\frac{A_1(e_i)}{A_2(e_i)}
\pmod p.
\]

All quantities here are fixed rational numbers independent of \(p\). Infinitely many primes satisfy \(p\equiv1\pmod q\), so the congruence becomes the exact identity

\[
\prod_N
\left[\frac{(b_{N,i})_{N\cdot h}}{(1)_{N\cdot h}}\right]^{E_N}
=\frac{A_1(e_i)}{A_2(e_i)B_i}
\qquad(h\in\mathbb Z_{>0}^3).
\tag{10}
\]

The possibly unknown boundary constant on the right is harmless. Comparing (10) at \(h+e_j\) and \(h\) cancels it and gives

\[
\boxed{
\prod_N
\left[
\frac{(N\cdot h+b_{N,i})_{N_j}}
     {(N\cdot h+1)_{N_j}}
\right]^{E_N}=1
\qquad(i,j\in\{a,b,c\}).
}
\tag{11}
\]

The empty Pochhammer for \(N_j=0\) is one. Since the positive integer lattice is Zariski dense, (11) is an identity of rational functions in the three coordinates of \(h\).

## Largest denominator root

Unique factorization separates the affine linear factors in (11) according to their homogeneous normal direction. Fix a primitive nonnegative integer vector \(V\), and write the arguments on that direction as \(N=tV\), \(t\in\mathbb Z_{>0}\). Put \(z=V\cdot h\).

Suppose a surviving argument on this direction has a noninteger coefficient in coordinate \(i\). Let \(T\) be the largest \(t\) such that

\[
E_{tV}\ne0,\qquad tV_i/q\notin\mathbb Z.
\]

Terms whose coefficient in coordinate \(i\) is integer have \(b_{tV,i}=1\), so their numerator and denominator cancel identically in (11), even if their \(t\) is larger than \(T\). Choose \(j\) with \(V_j>0\). The denominator for \(t=T\) has a root at

\[
z_*=-1/T,
\]

with nonzero order \(-E_{TV}\). No denominator for \(t<T\) vanishes there, since that would require the positive integer \(1+k=t/T<1\).

No numerator can cancel this root either. A numerator indexed by \(t\leq T\) could vanish only if

\[
b_{tV,i}+k=t/T\leq1.
\]

Since \(0<b_{tV,i}<1\), this forces \(k=0\). Writing \(\alpha=V_i/q\) and \(u=\lfloor t\alpha\rfloor\geq0\), the required equality would give

\[
\alpha=\frac1T+\frac ut.
\]

If \(u=0\), then \(T\alpha=1\), contrary to the choice of a noninteger coefficient. If \(u\geq1\), then

\[
T\alpha=1+uT/t\geq2,
\]

contrary to \(0<T\alpha<2\). The latter strict bound follows from the full-cone coefficient bound and nonintegrality. Thus the numerator has no root at \(z_*\). Factors from a different homogeneous direction cannot share this entire affine hyperplane.

The nonzero divisor at \(z_*\) contradicts (11). There can therefore be no surviving coefficient-noninteger argument in any direction or coordinate. This part of the proof does not need complement symmetry; it needs the coefficient bound, the balanced prime-block identity, and corner nonvanishing.

The remaining arguments have coefficients in \(\{0,1,2\}\). If \(F\) is physically constant, the [integer-form physical rigidity theorem](physical-gamma-rigidity.md) empties the remaining complementary counter. This proves the theorem. ∎

## Different endpoint size

The same noninteger elimination extends to different core sizes provided the corresponding transfer/saddle identity (2) and size charge hold. Put

\[
m_\nu=2n_\nu-4,\qquad\delta=m_2-m_1,
\qquad \sum_LE_LL=-\delta r.
\]

The colored normalization now gives

\[
\frac{A_1(x)}{A_2(x)}
=(a!b!c!)^\delta\prod_L\Gamma(1+L(x))^{E_L}.
\]

Use the effective counter obtained by adding \(\delta\) copies of each of the integer forms \(a,b,c\). Its total argument charge is zero. The entire prime-block argument applies to it, and the added terms cancel individually in (11) because their coefficients are integers. Hence every noninteger argument of the original counter still vanishes. Physical constancy and complement symmetry then empty its integer part; the size charge forces \(\delta=0\). Thus, under the differing-size analytic premises, a physical-constant identity also forces equal core sizes.

## Finite real certificate

There is also a real-coefficient extension for a finite ordinary convergent certificate with these fixed rational endpoint families. Its scope is the same finite-topology, homogeneous, strictly convergent setting as [certificate rationalization](finite-certificate-rationalization.md): no additive identity, regulator residue, or fixed irrational external edge data is introduced.

Choose a rational point of the common open convergence chamber on \(r=1\), avoiding the finitely many unintended coincidences of distinct linear forms. Treat every internal edge-form and selected triangle-form coefficient as an unknown. The fixed move topology, endpoint families, degree identities, selected exact zero forms, and desired cancellations impose rational linear equations. Positivity of the local Gamma arguments, preserved nonzero support signs, and strict completed cuts at that rational point impose strict rational linear inequalities. If the surviving full-cone Gamma coefficient bounds are imposed explicitly, fix the rational boundary faces occupied by the original solution and use strict inequalities in the remaining coordinates. Thus the real witness lies in a nonempty relatively open rational polyhedron, which has a rational point.

The resulting rational certificate has exactly the same endpoint core families and is valid on a neighborhood of the chosen point. Its physical multiplier is the ratio of those same endpoint periods, so physical constancy is inherited automatically. It is unnecessary to impose a nonlinear equation involving Gamma values during rationalization. Subject to the rational theorem's analytic premises, the replacement certificate proves equality of the full endpoint families and forces equal sizes. When full-cone bounds are not initially supplied, their reduction is the separate [endpoint-domain premise](core-gamma-domain.md), as in the rational setting.

The original real multiplier is consequently one at every integer dimension in its own chamber. To pass from these samples to a meromorphic identity, choose a generic ray \(x=t x_0\) in that chamber with \(\sum_i(x_0)_i=1\), on which distinct surviving forms have distinct positive slopes. Its numerator and denominator Gamma lists have equal counts and, after equal endpoint sizes have been proved, equal slope sums. The real-slope Dirichlet moment argument in [certificate rationalization](finite-certificate-rationalization.md) therefore applies to the identities \(F(kx_0)=1\), \(k\geq1\), and gives \(F(tx_0)\equiv1\). Countably many integer-dimension hyperplanes alone are not used as an analytic identity theorem.

Now a largest surviving slope \(c\) gives the unique nearest negative pole at \(t=-1/c\); every smaller slope has its Gamma argument strictly between \(-1\) and zero there. Its nonzero exponent would contradict the meromorphic identity on this ray. Repeating removes all slopes. Because the generic ray separates the distinct original forms, the real homogeneous counter itself is empty.

This extension rationalizes a finite graph certificate while retaining its endpoint period ratio. It does not rationalize an arbitrary isolated numerical equality, and it does not replace the genuine homogeneous/meromorphic identity assumptions needed above.

## Scope and consequence

The earlier [denominator-five](rational-gamma-five.md) and [denominator-six](rational-gamma-six.md) intersections remain exact finite controls. They are no longer the main rational-denominator limitation for genuine standard-core certificates: the additional colored constant-term Lucas identities eliminate every noninteger argument at once, including scalar multiples of \(r\).

Once a standard pointwise core multiplier is identically one, the usual Barnes reconstruction gives equality of the original homogeneous families, and hence of their full Martin sequences. A physical-unit factor produced inside an additive or Barnes-integrated identity need not satisfy the pointwise premises. Likewise the proof does not infer a homogeneous certificate from equality of two numerical periods.

The use of corner coefficients is essential and explicit. In an unrelated family whose two corner coefficients both vanish, first-order Lucas at that corner supplies no identity of the form (10). Boundary Gamma-value rationality alone does not repair that gap. Here the four-edge-connectivity of each smoothing supplies the required positive coefficients without assuming finite corner periods.
