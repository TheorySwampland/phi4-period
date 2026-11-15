# Martin sequence completeness exploration

Research date: 2026-11-15.

The full proposition remains unresolved. This exploration produces a complete **proposed proof of equal Martin sequences implying equal periods**, subject to independent review, and a proof of the full equivalence for pairs of admissible graphs with at most seven vertices. The general converse, numerical period equality implying equality of all Martin terms, remains the central research target.

## Proposed period recovery theorem

Let \(G_1,G_2\) satisfy the graph hypotheses of the [specified problem](../input/25-martin-sequence-completeness.md). The proposed result is

\[
M(G_1^{[r]})=M(G_2^{[r]})\quad\text{for every }r\geq1
\quad\Longrightarrow\quad
P(G_1\setminus v_1)=P(G_2\setminus v_2).
\]

The derivation has four parts.

1. **Recover graph size.** If \(G\) has \(n\) vertices, its raw Martin sequence satisfies

    \[
    \lim_{r\to\infty}\frac{\log M(G^{[r]})}{r\log r}=2n-6.
    \]

    Thus equal sequences force equal \(n\). With \(m=2n-4\), the known Panzer–Yeats formula then converts the raw sequence to

    \[
    a_r=\frac{(2r)!}{(r!)^m}M(G^{[r]})
    =[x_1^r\cdots x_m^r]\Psi_{G\setminus v}^{2r}.
    \]

2. **Express both objects using one Laurent polynomial.** Set \(d=m-1\) and

    \[
    F_H(x)=\frac{\Psi_H(x_1,\ldots,x_d,1)^2}{x_1\cdots x_d}.
    \]

    Then \(a_r=\operatorname{CT}F_H^r\) and \(P(H)=\int_{\mathbb R^d}F_H(e^y)^{-1}dy\). Period convergence forces the origin into the interior of the Newton polytope. The connected cycle matroid of \(H\) supplies a full exponent-difference lattice. These facts give a unique nondegenerate positive minimum and a unique torus saddle of maximal modulus.

3. **Recover a local density from coefficient asymptotics.** Let \(\lambda=\min F_H(e^y)\), and let \(\rho(E)\) be the density of the pushforward of \(dy\) under \(E=\log(F_H(e^y)/\lambda)\). Near zero it has a convergent expansion

    \[
    \rho(E)=E^{d/2-1}\sum_{j\geq0}h_jE^j.
    \]

    The full saddle expansion is

    \[
    a_r\sim\frac{\lambda^r}{(2\pi)^d}
    \sum_{j\geq0}(-1)^j h_j\Gamma(d/2+j)r^{-d/2-j}.
    \]

    Therefore the integer sequence determines \(\lambda\) and every \(h_j\). A direct Gaussian expansion establishes the alternating signs.

4. **Continue the density and integrate.** Strict convexity and coercivity make \(\rho\) real analytic at every \(E>0\). Its germ consequently determines it on the entire positive axis. This determines

    \[
    I_H(s)=\lambda^{-s}\int_0^\infty e^{-sE}\rho(E)\,dE
    \qquad(\operatorname{Re}s>0),
    \]

    including \(P(H)=I_H(1)\).

Complete arguments are in [sequence structure](../work/sequence-structure.md), [the graph bridge](../work/graph-bridge.md), [density analyticity](../work/density-analyticity.md), and [period recovery](../work/recovery.md). This is a proposed derivation from the present exploration, not a proof attributed to the cited announcement. Its novelty has not been established, and no separate independent review has been commissioned.

The recovered Mellin family also determines the Hepp bound: with the explicit tropical normalization in the graph bridge, \(\mathcal H(H)=\lim_{s\downarrow0}s^d I_H(s)\). This follows by scaling logarithmic coordinates and bounding the positive polynomial between constant multiples of its largest monomial.

## Exact finite range

Every admissible graph is either the doubled triangle or a simple graph on at least five vertices. Up to seven vertices, there are exactly five isomorphism types:

| Completed graph | Period | First Martin term |
| --- | --- | --- |
| Doubled triangle | \(1\) | \(1\) |
| \(K_5\) | \(6\zeta(3)\) | \(6\) |
| \(K_6\) minus a perfect matching | \(20\zeta(5)\) | \(14\) |
| \(\overline{C_7}\) | \(\frac{441}{8}\zeta(7)\) | \(34\) |
| \(\overline{C_3\sqcup C_4}\) | \(36\zeta(3)^2\) | \(36\) |

Elementary bounds separate all five period values; no conjectural independence of zeta values is used. Hence the full equivalence holds for every pair in this range. The classification, known evaluation sources, and rational inequalities are recorded in [counterexample exploration](../work/counterexample.md#exact-small-graph-result).

## Counterexample search

A reproducible finite screen of the version-locked Panzer–Schnetz ancillary data used 852 numerical graph periods, grouped into 299 distinct numerical values. It found no cross-loop collision, no nontrivial collision among 44,850 pair products, and no rational-ratio candidate within the stated denominator and precision bounds. These negative numerical findings are search evidence only. The [script](../work/screen_period_product.py), [result](../work/period-product-screen.json), and [source provenance](../work/counterexample.md#numerical-product-screen) are retained.

The [literature search](../work/literature.md) found no general public resolution. The newer 2026 self-duality examples and the five-twist v2 direct identities within \(\phi^4\) through eleven loops reduce to ordinary twists, so they do not supply counterexamples. Five-twist independence can involve intermediate graphs outside this class. The supplied five-twist paper explicitly leaves the conjectural eight-loop pairs \(P_{8,30},P_{8,36}\) and \(P_{8,31},P_{8,35}\) unexplained.

## Remaining converse

The recovery proof does not reverse. Even positive integer Laurent polynomials of the same dimension with full difference lattice can have the same integral at \(s=1\) and different constant-term sequences. With \(Q=x+2+x^{-1}\), take

\[
F_1=6Q,\qquad F_2=Q^2.
\]

Both positive integrals equal \(1/6\), whereas \(\operatorname{CT}F_1=12\) and \(\operatorname{CT}F_2=6\). These polynomials do not form an admissible graph counterexample. They show that proving the converse requires further graph-specific structure.

The remaining claim can be expressed precisely as rigidity of the graph Mellin family: does equality of the single value \(I_{H_1}(1)=I_{H_2}(1)\) force equality of their coefficient sequences? Known graph moves cover some equalities, but their completeness for numerical equality is unproved. Equality across different vertex counts would immediately refute the specified proposition, because the raw sequence recovers that count.

The next concrete route is the five-twist boundary calculation: reduce the exterior by Martin recursion and determine whether the resulting five-boundary tensors satisfy the proposed transformation for every edge multiplicity. A naive entrywise recursion preserving each boundary partition already fails on a four-star: a three-leaf block in one forest cannot survive elimination to a matching. The viable question concerns tensors modulo exterior-tree compatibility relations, rather than entrywise equality. The [five-twist note](../work/five-twist.md) records this obstruction and the remaining route. Success could establish a new family of converse instances or expose a counterexample, although it would still leave arbitrary numerical period equality unresolved.

## Continuation state

The research goal remains active. The proposed recovery argument and the exact small range are ready for a separately assigned review if Owner chooses one. Continuing exploration should prioritize the general converse and the local identity calculation, with all graph-size normalization retained. The task input and repository instructions were not modified.
