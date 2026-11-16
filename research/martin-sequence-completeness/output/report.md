# Martin sequence completeness exploration

Research date: 2026-11-15.

The full proposition remains unresolved. This exploration produces a complete **proposed equivalence between the raw Martin sequence and the whole positive Mellin family**, subject to independent review. It implies period recovery and gives an explicit interpolation of Martin values at negative integers. An exact symbolic certificate proves the previously unexplained all-index identity for \(P_{8,30}\) and \(P_{8,36}\), using star insertion, weighted twists, and star contraction. A direct integral argument proves their period equality and equality of all positive Mellin samples independently of the recovery theorem. Two approaches also give proposed all-index five-twist invariance. The full equivalence is established for pairs of admissible graphs with at most seven vertices, and separately on every fixed-size slice of an infinite \(K_5\)/octahedron product family. The general converse, equality of the single physical period implying equality of all Martin terms, remains the central research target.

A proposed rigidity theorem covers **every finite, strictly convergent scalar star/twist/reflection certificate between primitive uniform endpoints**, including real internal weights and the compressed weighted-duality extension: its gamma counter is zero, the graph sizes agree, and the complete Martin sequences agree. The proof combines gamma-weighted transfer, saddle asymptotics, elementary Lucas congruences, and rationalization of the finite move constraints. It needs no Gamma-value independence conjecture. This closes that counterexample mechanism, while leaving numerical equalities outside the certificate class unresolved.

A separate elementary result proves rational-function linear independence of distinct raw Martin sequences across all sizes. It yields an infinite algebraically independent family of zigzag Martin sequences; the analogous full-period-family statement uses the proposed negative-integer interpolation. An exact weighted-basis countermodel shows why several analytic and arithmetic properties still do not prove the graph converse. A new colored constant-term argument removes every fractional coefficient from the covered core Gamma multipliers. For equal-size first-transition cores it forces multiplier one. Combined with exact corner counts, it excludes every standard double- and triple-transition pointwise Gamma identity for \(31/35\), under the stated analytic premises. Finite frame symmetrization cannot rescue the corresponding discrete identities. The remaining single-transition candidate passes a new fully distinct parameter test, but no \(31/35\) certificate has yet been obtained.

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

A new [first-correction formula](../work/small-mellin-normalization.md) shows that the next coefficient depends only on Newton vertex coefficients. Those coefficients are one for graph polynomials, so \(I_H(s)=\mathcal H(H)s^{-d}+o(s^{1-d})\). Consequently \(J_H'(0)/J_H(0)=(m-2)\gamma\), with \(\gamma\) Euler's constant. The one-sided formula follows directly by dominated convergence; its interpretation as a holomorphic derivative uses the proposed continuation. This removes the remaining exponential normalization from the scalar multiplier theorem below.

## Mellin pole and interpolation

The reverse direction for the *whole family* now has a proposed proof. For any positive Laurent polynomial \(F\) with the origin inside its Newton polytope,

\[
\lim_{s\to-r}(s+r)^d I_F(s)
=\mathcal H_F\,\operatorname{CT}F^r
\qquad(r=0,1,2,\ldots).
\]

The proof decomposes logarithmic space into rational simplicial cones on which one monomial is maximal. Coordinate Taylor subtraction gives meromorphic continuation. At a nonpositive integer, only the full corner Taylor term contributes to the pole of order \(d\); its coefficient is exactly \(\operatorname{CT}F^r\). Summing the cone factors gives the tropical integral \(\mathcal H_F\).

For an admissible graph, define

\[
J_H(s)=\frac{\Gamma(2s)}{\Gamma(s)^m}I_H(s).
\]

The gamma zeros cancel these poles, giving

\[
J_H(1)=P(H),\qquad
J_H(0)=\frac{\mathcal H(H)}2,\qquad
M(G^{[r]})=\frac{J_H(-r)}{J_H(0)}.
\]

The complete derivation is in [the Mellin converse](../work/mellin-converse.md). Equality of all positive integer samples \(I_H(k)\) already determines the entire family: they are the moments of a finite measure on a compact interval under \(t=1/F_H(e^y)\). Thus the proposed equivalence is

\[
\text{equal raw Martin sequences}
\ \Longleftrightarrow\
\text{equal full Mellin families}
\ \Longleftrightarrow\
\text{equal positive integer Mellin samples}.
\]

The exact pole order at zero determines graph size. No assumption about numerical independence of periods is used in this result.

A further [sparse-index consequence](../work/sequence-rigidity.md) is that equality at infinitely many Martin indices already forces equality at every index. The size growth fixes the common normalization; the first differing saddle coefficient would force an eventual strict sign, contradicting an unbounded set of coincidences. Equal density germs then give the full Mellin family and all coefficients. Thus distinct admissible Martin sequences are eventually strictly ordered. This provides no finite-prefix cutoff, but it permits a certificate on a single infinite arithmetic progression, including direct graph transformations with rational parameter weights that become integral there.

## Sequence linear independence

An elementary [Lucas independence theorem](../work/lucas-linear-independence.md) now goes beyond pairwise equality. For any fixed \(l,m\), integer Laurent constant terms satisfy

\[
a(lp+m)\equiv a(l)a(m)\pmod p
\]

for all sufficiently large primes. Reducing a minimal constant linear relation at these indices forces every sequence in its support to be identical. Reducing polynomial-coefficient relations in the same way proves independence over \(\mathbb Q(r)\), provided each sequence has infinitely many nonzero terms. Graph sequences are positive at every index, so the exceptional sequence supported only at zero is absent.

The factorial normalization does not weaken the result across graph sizes. In a relation among \((r!)^{m_i}a_i(r)\), evaluate at \(r=lp\) and divide by the smallest power of \(p\). For fixed \(l\) larger than every coefficient degree, the smallest \(m_i\) group separates from the others. This contradicts the constant-coefficient independence. Consequently **distinct raw Martin sequences are linearly independent over \(\mathbb Q(r)\), even on an eventual tail and across different graph sizes**. This discrete result uses the source coefficient formula and elementary congruences, not the proposed Mellin-pole theorem.

Negative-integer interpolation then gives a conditional analytic counterpart: homogeneous period families representing distinct full Martin classes are linearly independent over \(\mathbb Q(s)\). The same results extend to \(\mathbb C(r)\) and \(\mathbb C(s)\) by finite-dimensional linear algebra over the rational evaluation matrix. Thus a genuine meromorphic rational-in-dimension additive identity among primitive uniform endpoints can only cancel coefficients within equal-Martin classes. No conclusion about a relation at the single physical point follows. An explicit nongraph pair with integer coefficients and cube support has equal integrals at \(s=1\) and first constant terms 9 and 10, illustrating that limitation.

The [functional algebraic-independence note](../work/functional-algebraic-independence.md) adds exact triangle-product factorization \(J_{G_1\#G_2}(s)=J_{G_1}(s)J_{G_2}(s)\). Its proof uses integer-dimensional Fubini and compact moment uniqueness with the doubled-triangle beta integral. Applying the linear theorem to all product graphs from the previously constructed independent-prime zigzag family proves algebraic independence of their raw Martin sequences over \(\mathbb C(r)\), without the Mellin-pole theorem. Their homogeneous period families are algebraically independent over \(\mathbb C(s)\), conditional on interpolation. These are identities of sequences and functions; algebraic independence of the physical numerical values at \(s=1\) remains unproved.

## All-index five twist

The previously recorded four-star obstruction is resolved in the gluing quotient. The fifteen-partition tree-gluing matrix has rank fourteen, with kernel

\[
u=(123|4)+(124|3)+(134|2)+(234|1)
-(12|34)-(13|24)-(14|23).
\]

Its restriction to the fourteen noncrossing partitions is invertible. The four-star discrepancy lies in this kernel, and the local Prüfer identity gives a recurrence modulo the kernel for every number of forest colors. For planar networks, noncrossing support upgrades the quotient identity to an entrywise tensor identity. Relative planar duality then transports a double transposition to the five-twist reflection. This gives a proposed direct proof that every unit-weight five-twist with admissible four-regular endpoints preserves the entire Martin sequence. See [the boundary quotient](../work/boundary-quotient.md), [the exterior recurrence](../work/boundary-exterior.md), and the [exact matrix calculation](../work/boundary-quotient.json).

A second derivation uses the general-dimensional theorem in the supplied five-twist paper. In dimension \(D=4k\), assign every edge weight \(\nu=k/(2k-1)\). The weighted period is

\[
P_{4k,\nu}(H)=\frac{\Gamma(2k)}{\Gamma(k)^m}I_H(k).
\]

The five-twist hypotheses scale uniformly, so the theorem gives equality at every positive integer \(k\). The compact moment argument and Mellin pole formula then give all Martin terms. More generally, equality of these weighted periods in every dimension \(4k\) forces equal graph size by factorial growth and hence equal Martin sequences. The proof is recorded in [the integer dimension criterion](../work/dimensional-lift.md).

These are exploration results pending independent review. Neither asserts that five-twists generate every numerical period equality.

## Exceptional all-index certificate

Let \(K_{G,u}(a,b,c)\) be the first-transition core: remove \(u\), put \(r=a+b+c\) copies on every surviving old edge, and add the three opposite-pair matchings of the four sorted neighbors with multiplicities \(a,b,c\). Exact symbolic chains establish

\[
\begin{aligned}
M(K_{P_{8,30},3}(a,b,c))&=M(K_{P_{8,36},1}(a,c,b)),\\
M(K_{P_{8,30},5}(a,b,c))&=M(K_{P_{8,36},2}(c,a,b)).
\end{aligned}
\]

Both hold for every nonnegative integer triple with \(a+b+c\geq1\). One star insertion, seven or six compensated twists, and one contraction suffice. The star–triangle identity is a direct consequence of the Martin recursion: for a triangle with selected bundle multiplicities summing to half the regular degree, its replacement star multiplies \(M\) by the ratio of the three star-weight factorials to the three triangle-weight factorials. The insertion and contraction factors cancel exactly in both chains.

The first-transition formula

\[
M(G^{[r]})=(r!)^4\sum_{a+b+c=r}
\frac{M(K_{G,u}(a,b,c))}{(a!b!c!)^2}
\]

then proves \(M(P_{8,30}^{[r]})=M(P_{8,36}^{[r]})\) for every \(r\geq1\), since its weights are symmetric in the parameters. The [complete derivation](../work/star-triangle-certificate.md) includes a readable move table; the [compact certificate](../work/star-triangle-certificate.json) contains every intermediate edge form and final vertex relabeling. Its [standalone replay](../work/star_triangle_certificate.py) passes exact degree, separator, nonnegativity, factorial, and isomorphism checks without sampling parameters or rerunning the search.

The same certificate now has a [direct analytic interpretation](../work/star-triangle-period.md). In dimension \(D=4k\), give each original edge propagator exponent \(k\). The Symanzik four-star representation reconstructs the original period from the complex weighted-core periods with the symmetric Barnes weight

\[
\frac{\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2}{\Gamma(k)^4},
\qquad a+b+c=k,\qquad
\Re a=\Re b=\Re c=k/3.
\]

Both stored chains preserve these core periods: their gamma factors cancel, weighted twists preserve the four-point amplitude, and [all 8,499 nontrivial cuts](../work/star-triangle-period.json) meet the strict convergence condition throughout the positive parameter tube. The core integrand's absolute value is bounded by its real-exponent integrand, while the gamma product decays exponentially on the Barnes contour. This justifies interchanging the integrals and proves the endpoint period equality for every positive integer \(k\), including the physical value \(k=1\). Compact moment determinacy then gives equality of their full positive Mellin families.

This direct period proof uses neither saddle reconstruction nor Mellin pole extraction; the Martin proof remains purely combinatorial. Both are exploration results subject to independent review, and no novelty claim is made. The other exceptional pair \(P_{8,31}/P_{8,35}\) is still unresolved.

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

## Exact product family

Let \(A=6\zeta(3)\) and \(B=20\zeta(5)\), the periods of \(K_5\) and the octahedron. Their repeated triangle products are admissible. A product with \(p,q\) copies has \(3+2p+3q\) vertices, period \(A^pB^q\), and first Martin value \(6^p14^q\). The prime valuations at 3 and 7 recover both counts.

Within a fixed vertex count, two count pairs differ by \((3t,-2t)\). Elementary rational bounds prove \(A^3<B^2\), so their periods agree only when \(t=0\). The full Martin sequences then agree by multiplicativity. This proves the original equivalence on every fixed-size slice of this infinite graph family, without numerical-independence assumptions or the proposed analytic recovery theorem.

A further [zigzag-product ordering theorem](../work/zigzag-product-order.md) settles all products of at most two arbitrary zigzag factors at each fixed total grade \(g=|V|-3\). It also gives strict separation for refinement-comparable grade partitions, and for majorization-comparable partitions of fixed length with every grade at least three. The main estimates are

\[
Z(g+h)>\frac{71442}{69169}Z(g)Z(h),\qquad
m(g+h)<m(g)m(h)\qquad(g,h\geq2),
\]

where \(Z(g)\) and \(m(g)\) are the zigzag period and first Martin value. Beyond the explicitly handled small-grade exception, \(Z(g)\) is strictly log-convex and \(m(g)\) strictly log-concave. These results give unconditional infinite comparison classes; they do not order arbitrary products with three or more incomparable factors.

The [arithmetic-converse note](../work/arithmetic-converse.md) also identifies the exact remaining number-theoretic question across sizes: completeness on all these products is equivalent to irrationality of \(\log B/\log A\). A third factor \(C=(441/8)\zeta(7)\), with first Martin value 34, produces an arithmetic obstruction even at fixed size. Writing \(U=A^3/B^2\), \(V=A^2/C\), completeness on all fixed-size three-factor slices is equivalent to irrationality of \(\log U/\log V\). Any relation \(U^s=V^t\) with positive integers \(s,t\) would give two explicit admissible graphs with \(3+6s+4t\) vertices, equal periods, and distinct first Martin values.

An elementary prime-avoidance argument constructs infinitely many zigzags with multiplicatively independent first Martin values. Thus the full conjecture would imply numerical multiplicative independence of the corresponding normalized odd-zeta periods. These are exact reductions and conditional consequences, not proofs of the required numerical independence.

For the displayed two-factor cross-size criterion and three-factor fixed-size criterion, the explicit hypothesis that nonzero homogeneous numerical MZVs of different weights cannot be equal is already sufficient. Under that hypothesis, the remaining equal-weight cases reduce to elementary strict inequalities. Numerical weight separation is not assumed in any of the unconditional product-ordering results above.

## Counterexample search

A reproducible finite screen of the version-locked Panzer–Schnetz ancillary data used 852 numerical graph periods, grouped into 299 distinct numerical values. It found no cross-loop collision, no nontrivial collision among 44,850 pair products, and no rational-ratio candidate within the stated denominator and precision bounds. These negative numerical findings are search evidence only. The [script](../work/screen_period_product.py), [result](../work/period-product-screen.json), and [source provenance](../work/counterexample.md#numerical-product-screen) are retained.

The [updated author table](../work/reference-update.md) adds 368 symbolic evaluations, giving 1,220 records and 434 canonical expression classes. No class mixes loop orders or exact Hepp bounds. All other decimal entries in that table are Monte Carlo estimates and were excluded from exact-equality checks.

An exact shuffle-algebra calculation goes beyond the earlier pair-product screen. Its 404 distinct nonunit ordinary-MZV expressions are irreducible and pairwise nonassociate as Lyndon-generator polynomials. Unique factorization therefore excludes formal product relations of any length among those expressions, even up to a rational factor. Separate extensions cover ordinary plus alternating expressions and ordinary plus sixth-root expressions. A proposed [ramification argument](../work/mixed-alphabet.md) now combines the sectors: their formal motivic fraction fields intersect in the ordinary-MZV field after common Tate and algebraic extensions. This excludes mixed formal product relations among all 433 nonunit classes. It does **not** prove numerical independence, identify canonical graph frames, or establish Martin equality within an expression class. The [product-relation note](../work/product-relation.md) gives the exact algebraic certificates; the additional mixed-category argument remains subject to independent review.

The [literature search](../work/literature.md) found no general public resolution. The newer 2026 self-duality examples and the five-twist v2 direct identities within \(\phi^4\) through eleven loops reduce to ordinary twists, so they do not supply counterexamples. Five-twist independence can involve intermediate graphs outside this class. The supplied five-twist paper explicitly leaves the conjectural eight-loop pairs \(P_{8,30},P_{8,36}\) and \(P_{8,31},P_{8,35}\) unexplained.

## Scalar certificate rigidity

The [gamma-weighted transfer theorem](../work/gamma-period-transfer.md) extends the integer-dimension criterion. Suppose an actual homogeneous convergent transformation between uniformly weighted primitive graphs gives \(J_2(k)=F(k)J_1(k)\) for every positive integer \(k\), where \(F\) is a balanced quotient of gamma functions with positive rational arguments. Auxiliary Dirichlet integrals and compact moment determinacy extend the identity meromorphically. At four-regular endpoints, including different vertex counts, the proposed pole interpolation then gives

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}=\frac{F(-r)}{F(0)}.
\]

The local star and reflection factors have complementary arguments \(c\) and \(2-c\). Their physical period ratio is necessarily the inverse first-Martin ratio, so \(P(G)M(G)\) is invariant under this specified class of direct certificates. A physical multiplier of one therefore preserves the first Martin term automatically. This conclusion does not apply to arbitrary numerical period equalities.

A stronger [saddle obstruction](../work/gamma-asymptotic-obstruction.md) uses all indices. Gamma reflection expresses

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}F(r)
\]

as an exactly periodic factor depending on divisibility of the rational gamma arguments. The unique graph saddle and the positive Laplace saddle show that the same quantity has a positive limit, even across different graph sizes. Hence the factor is identically one. In particular \(F(0)=1\), the endpoint Hepp bounds and saddle-Hessian determinants agree, and \(M(G_2^{[r]})J_2(r)=M(G_1^{[r]})J_1(r)\) at every positive integer. Exact prime-valuation conditions apply separately in each denominator gcd stratum.

The new [scalar gamma rigidity theorem](../work/scalar-gamma-rigidity.md) completes the exclusion of this entire certificate class. Write \(F(s)=\prod_{1\leq j<2q}\Gamma(js/q)^{E_j}\), with \(E_j=-E_{2q-j}\), \(E_q=0\), and the local size-charge balance. The graph Laurent polynomial has every exponent coordinate in \(\{-1,0,1\}\), so Frobenius gives the exact Lucas congruence

\[
a_{\ell p+t}\equiv a_\ell a_t\pmod p\qquad(0\leq t<p).
\]

The normalized ratio \(H_r=(r!)^{m_2-m_1}F(r)=a_{1,r}/a_{2,r}\) inherits this relation away from finitely many primes for each fixed pair of digits. At indices \(qhp+1\) and primes \(p\equiv1\pmod q\), exact Pochhammer blocks turn it into

\[
\prod_j(\{j/q\})_{jh}^{E_j}
=\prod_j\Gamma(jh)^{E_j}\qquad(h\geq1).
\]

Consecutive \(h\) produce a rational-function identity. Its largest nonzero argument index \(N\in(q,2q)\) would give an uncancellable root at \(-1/N\), in a gap containing no shifted numerator roots. Thus every \(E_j\) vanishes. The size charge then forces equal vertex counts, and the full period families and Martin sequences agree. No assumption of physical multiplier one, lower-argument pairing, or Gamma-value algebraic independence is needed. Twenty targeted exact checks validate the new prime-block bookkeeping; the universal conclusion rests on the proof and its stated transfer and saddle premises.

The [finite-certificate rationalization corollary](../work/finite-certificate-rationalization.md) removes rational internal weights as a restriction. Fixing the finite move topology, exact support, and uniform endpoints gives rational linear equations; local positivity and strict convergence give open rational inequalities. A real witness therefore has a rational replacement. Scaling the numerical four-dimensional chain supplies the dimensional family automatically. The rational theorem proves equality of the endpoint families, and real-slope Dirichlet moments then show that the original real gamma multiplier is also identically one with empty counter. Negative residual edges are allowed. Additive identities, divergent or regularized steps, and identities involving later Barnes integration remain outside this argument.

The [new compressed weighted-duality move](../work/weighted-planar-duality.md#uniform-endpoint-consequence) contributes the same complementary scalar counter and vertex charge. Once its finite support and planar embedding are fixed, its realization equations are also rational linear and its convergence conditions are open. The same proposed rigidity conclusion therefore covers chains that include this move, with rational or real internal weights and primitive uniform four-regular endpoints.

The [rational-prefactor extension](../work/rational-prefactor-rigidity.md) permits an additional \(R(s)\in\mathbb Q(s)\), including factors obtained from integer affine gamma shifts. Polynomial approximation in a finite differentiability norm extends the compact moment argument to polynomial factors in the sample index. Lucas congruences then give the previous gamma rational-function quotient multiplied by \(R(-qh)/R(-q(h+1))\). Every gamma zero and pole lies in the single interval \((-1,0]\), whereas a rational shift quotient has total divisor order zero on each integer-translation orbit. Thus a rational prefactor cannot cancel the forbidden gamma divisor: the counter vanishes and \(R=1\). The rational-only case also forces equal endpoint sizes. An arbitrary positive exponential normalization first reduces to \(A^s\); graph integrality supplies the rational-power condition needed by the prime argument, and the first small-Mellin correction then forces \(A=1\). No separate physical-period equality is needed for this stronger multiplier conclusion.

A [meromorphic regularization extension](../work/regularized-scalar-gamma.md) separates genuine endpoint identities from formal finite-part calculations. If a mixed-sign gamma quotient with rational prefactor is actually the ratio of the positive endpoint families on the right half-plane, infinitely many isolated positive poles eliminate every negative slope. Complementarity reduces the rational-slope case to the preceding theorem. Integer samples alone are insufficient: an explicit complementary quotient equals a positive gamma quotient at every positive integer but differs by \(4\cos^2(\pi s)-3\) between them. Regulator residues can also add derivative terms or destroy the final counter's complementarity. Those operations need their complete endpoint identity and residue terms; the existence of a formal regulator does not establish or refute completeness.

The [scalar gamma analysis](../work/scalar-gamma-charge.md) and [formal move lattice](../work/move-lattice.md) distinguish algebraic potentials from executable graph chains. They produced a same-size denominator-sixteen potential with physical multiplier one and required second-Martin ratio \(1925/168912\), and an unequal-size denominator-ten potential with physical multiplier one and second ratio \(637/117612\). Both meet several earlier local and arithmetic tests. The new saddle obstruction excludes both at every graph size, and excludes every nonzero integer multiple, because their zero-limits are respectively \(35035/36363\) and \(627/1568\). A different two-dimensional denominator-ten family is also excluded by simultaneous rationality at indices two and four and the known transcendence of the relevant fifth-Gamma values, conditional on the transfer theorem.

The [divisibility-stratum calculation](../work/scalar-periodic-filter.md) combines the new exact conditions with the recurrence-and-Gauss-generated physical-unit relations. For every denominator from 2 through 80, the resulting counter space is zero, even after relaxing the vertex-count constraint. At denominator 16, the stratum conditions alone force every complementary scalar counter to vanish. These are precisely scoped exclusions; no completeness theorem for identities among rational gamma values is assumed.

The same note proves that those earlier algebraic filters cannot settle every denominator. At the prime denominator 701, a paired charge-zero family has 350 unknowns but at most 347 prime-valuation constraints. Nonzero formal potentials satisfying those tests therefore exist. The new Lucas theorem excludes all of them from graph realization, without constructing a vector or searching graph paths. Their formal algebraic existence remains valid; it is not evidence for a surviving graph counterexample.

Separately, the [exact published-data filter](../work/gamma-catalogue-filter.md) closes all 10,119 irreducible source records under formal products through eleven loops. Its 7,253 distinct \((\text{grade},M_1,M_2)\) signatures deliberately overapproximate all realizable products. No first Martin value occurs at two different grades. Thus a physical-unit certificate of the specified scalar class cannot change vertex count anywhere in this finite range, regardless of its denominator. No new Martin values or numerical periods were calculated for this exclusion. The same data independently excludes the two candidate potentials in the range, although the saddle obstruction is now stronger for those particular candidates.

## Core certificate rigidity

The proposed [multivariate core theorem](../work/multivariate-core-gamma-rigidity.md) removes the arbitrary-rational-denominator gap. Suppose a genuine homogeneous pointwise identity between standard one-transition core families has a complementary gamma multiplier \(F(a,b,c)\), with the recorded transfer, negative-index interpolation, and periodic saddle premises. If its physical specialization \(a+b+c=1\) is constant on an open parameter set, then **the full counter is empty, that constant is one, and the endpoint sizes and full families agree**. The result does not infer a homogeneous identity from equality of two numerical periods.

The new arithmetic input is a colored graph construction. Write each core as \(aK_a+bK_b+cK_c\), where its three corner graphs are four-regular and four-edge-connected, although their periods may diverge. Their decompletions have two spanning trees, so the corresponding corner constant terms are positive. For \(m=2n-4\), the exact normalization is \(M(K(a,b,c))=(a!b!c!)^m A(a,b,c)/(2r)!\), with \(A\) a multivariate integer Laurent constant term. Frobenius at indices \(pqh+e_i\), with \(p\equiv1\pmod q\), turns the gamma ratio into rational shift identities. After grouping proportional argument vectors, the largest surviving noninteger coefficient produces an uncancelled denominator root. This eliminates every noninteger argument at once, without computing a graph prefix or scanning denominators.

The remaining integer arguments are closed by [physical gamma rigidity](../work/physical-gamma-rigidity.md). The [endpoint-domain lemma](../work/core-gamma-domain.md) supplies the reduced coefficient bounds when the identity is initially established only on a smaller chamber. Finite real-coefficient certificates also fall under the result: rationalize the internal linear data while preserving the endpoint families, inherit physical constancy from their unchanged ratio, and then use real-slope Dirichlet moments to recover the original real counter. No nonlinear Gamma-value equation is imposed during rationalization. These extensions retain the stated ordinary-convergence and analytic premises.

A sharper [first-core normal form](../work/first-core-gamma-normal-form.md) removes the physical-constancy assumption for equal-size standard first-transition endpoints. Both endpoints converge on the larger signed cone \(a+b,a+c,b+c>0\). Any surviving Gamma argument and its complement must remain positive there; an interior positivity facet would otherwise produce an isolated pole in a sufficiently large integer dimension. After fractional-coefficient elimination, only the pairs \(r-a,r+a\), \(r-b,r+b\), and \(r-c,r+c\) remain. The size charge fixes their exponents, giving

\[
P_2=\mathcal U_r^{\,n_2-n_1}P_1,
\qquad
\mathcal U_r=
\frac{\Gamma(a+b)\Gamma(a+c)\Gamma(b+c)}
{\Gamma(r+a)\Gamma(r+b)\Gamma(r+c)}.
\]

Thus equal-size first cores require an empty counter, even if a nonconstant multiplier was allowed initially. The remaining \(K_{31,3}/K_{35,1}\) target must already be Gamma-one in this class. Rationalization and the real-slope moment argument give the same conclusion for finite ordinary real-coefficient certificates.

The new [rational-prefactor extension](../work/first-core-rational-prefactor.md) also permits an additional \(R(a,b,c)\in\mathbb Q(a,b,c)\), without assuming it is regular at coordinate corners. Positive low digits \(e_i+qk\) replace the corner digits in the Lucas argument. The resulting Gamma shift divisor lies in one half-open fundamental strip, while a rational shift quotient has total divisor order zero on each translation orbit. This removes every fractional Gamma coefficient and makes \(R\) homogeneous of degree zero. Comparing the remaining coefficient and integral saddle amplitudes then forces \(R\equiv1\). The same argument works for finite color mixtures, so the common-good-corner exclusions below also cover rational prefactors. Integer affine Gamma shifts are included when recurrence reduces them to the required homogeneous complementary counter; arbitrary shifted products need not have that structure.

An [arbitrary-color extension](../work/corner-mixture-gamma-rigidity.md) applies whenever both endpoint families are positive mixtures of four-edge-connected four-regular corners and every positive mixture is strictly convergent. Integer physical closure works in every color dimension, by separating the possible \(0,1,2\) coefficient patterns and their pole hyperplanes. More strongly, without physical constancy, fractional-coefficient elimination and the size charge force the corner invariant

\[
2^{-n_1}M(G_{1,i})=2^{-n_2}M(G_{2,i})
\]

at every selected common good corner. This uses positive corner constant terms, not finite boundary periods. A finite real-coefficient certificate can again be rationalized with unchanged endpoints, so a corner violation excludes it as well under the stated premises.

The [double-corner classification](../work/double-transition-good-corner.md) supplies full-rank common good supports for all \(14\times4\times72=4032\) source/target/frame cases. All targets and thirteen source templates have nine good unit corners; the final source template has eight. The same eight colors, omitting cell \((a,d)\), give a rank-five common cone containing the central point in every case. The [triple-corner classification](../work/triple-transition-good-corner.md) supplies rank-seven common supports and strictly convergent positive mixtures in all \(10\times2\times1296=25920\) triple cases.

A further [unit-corner Martin obstruction](../work/double-transition-corner-martin.md) now rules out that pointwise double-core target altogether. Exact complementary-tree counts give disjoint source and target corner-matrix classes in all 4,032 cases. Their marginals already suffice: target vertices have only signatures \(U=(144,240,240)\) or \(V=(172,226,226)\), while the source has no \(V\) and only one vertex with \(U\). No pair of distinct source vertices can have a target pair's marginal profile. This counts 162 small auxiliary corner graphs, not another prefix of the original ten-vertex sequences.

The [common-good-corner comparison](../work/independent-transition-good-martin.md) strengthens this to arbitrary complementary homogeneous Gamma multipliers. All 4,032 double cases differ on common good support; their existing corner counts suffice. Only 324 additional seven-vertex unit-corner graphs are counted for the triple case, and every one of its 25,920 frames also has a positive-positive mismatch. Each elimination has an exact retained witness. Since the endpoints have equal size, every mismatch contradicts the corner-scaling invariant. Thus **no standard double- or triple-transition pointwise identity with a complementary homogeneous Gamma multiplier, constant or nonconstant, survives** under the recorded transfer, interpolation, saddle, and size-charge premises. The target graph has no independent set of size four, so these exhaust the shared independent-transition counts above one.

There is also an unconditional discrete conclusion. If two pure multivariate Laurent constant terms agree on an open integer cone and share a nonzero interior value, reduction at \(ph+u\) forces equality at every nonnegative \(u\), including corners where periods diverge. The corner mismatch therefore excludes pointwise equality of the discrete core families on any such cone. Summing unused unit matching choices gives a separate reduction from more transitions to the double-corner obstruction. These discrete conclusions require no period interpolation.

The new [multivariate Lucas independence theorem](../work/multivariate-lucas-independence.md) also excludes a full finite frame symmetrization as a workaround. Distinct pure constant-term families, each nonzero somewhere on an eventual open cone, are linearly independent over \(\mathbb Q\) there. Consequently equal finite orbit sums force one fixed frame identity. The colored core construction has a common frame-invariant factorial normalization, so an all-parameter \(S_3\) symmetrized one-core Martin identity is equivalent to a fixed parameter permutation; the same holds for the standard \(S_3\wr S_p\) frame group after independent transitions. In particular, full frame symmetrization cannot rescue the excluded double or triple discrete target. The extension to \(\mathbb Q(x)\) coefficients requires eventual pointwise nonvanishing, as the note specifies.

These obstructions leave the original single-period conjecture and identities after the outer transition sum or Barnes integration open. Those sums range over an index set that grows with \(r\) and retain nonconstant factorial weights, so the finite-orbit theorem does not apply to them.

Two [parameter-dependent gamma cycles](../work/chamber-gamma-cycle.md) provide concrete tests of those restrictions. Both have valid complementary star counters, zero vertex charge, physical multiplier one, and a nonunit multiplier in dimension eight. The integer-form chamber cycle has an interior pole at \(a=5/12\) when \(a+b+c=2\), so it cannot equal a ratio of positive convergent core periods. The rational full-cone cycle has no such pole, but the integer ray \((a,b,c)=(1,2,1)t\) produces fixed sixteen-regular endpoints whose required gamma reflection factor is periodic and nonconstant: \(C(6)/C(1)=323/6435\). The even-degree saddle argument requires that factor to be constant, excluding this cycle as well. The argument correctly allows a constant other than one at higher degree.

The earlier [all-ray residue condition](../work/residue-direction-balance.md) remains useful as a finite filter. Unique factorization forces exponent balance separately for each proportional-form direction and each noninteger coefficient denominator. These balances alone are insufficient: an explicit variable-dependent denominator-five counter has zero charge and passes every residue-product test, but fails physical constancy. The exact [denominator-five theorem](../work/rational-gamma-five.md) combines these balances with physical divisors and charge to force an empty counter. A new [denominator-six classification](../work/rational-gamma-six.md) is stronger within that finite support: direction balance leaves only twelve integer pairs and five scalar pairs, and physical divisors plus scalar prime valuations remove them all, without a charge assumption. The general implementation records every intermediate kernel. These finite controls remain valid; the colored Lucas theorem supplies the separate argument removing the denominator bound for actual covered core identities.

For any fixed rational support, a separate [physical constancy criterion](../work/physical-divisor-comb.md) makes the remaining analytic condition finite. In each gradient direction, the periodic rational pole lattice and finite omitted-center measure must cancel. The trigamma series then makes the surviving quotient an exponential of an affine function; the digamma asymptotic gives its slope explicitly as \(2\sum_i e_i u_i\log u_i\). Exact prime-valuation rows decide whether the total gradient vanishes. Together these conditions are necessary and sufficient for physical constancy, without numerical Gamma evaluation. They do not decide whether the resulting constant equals one, and they do not replace the independent ray or graph-realizability conditions.

An exact [degree-six control](../work/degree-six-duality-control.md) shows why the four-regular hypothesis matters. The doubled \(K_4\) and the triangle with each side tripled are six-regular and have equal basepoint periods \(1\) in the homogeneous \(D=6s\) family. Their Martin sequences are \(((2r)!/r!)^3\) and \(1\), respectively. Ordinary beta integration gives their full families \(\Gamma(s)^3/\Gamma(2s)^3\) and \(1\). This is a graph example outside the specified \(\phi^4\) domain, not a counterexample to the research problem; its gamma complement is \(c\mapsto3-c\).

## Remaining converse

The recovery proof does not reverse for general positive polynomials. The new [weighted basis countermodel](../work/weighted-basis-countermodel.md) preserves much more of the graph setup than the earlier Laurent examples. With \(x_{ij}=x_ix_j\), take

\[
\begin{aligned}
\Psi_A&=3x_{12}+3x_{13}+3x_{14}+x_{23}+x_{24}+x_{34},\\
\Psi_B&=2x_{12}+2x_{13}+6x_{14}+x_{23}+x_{24}+x_{34}.
\end{aligned}
\]

Both are positive integer homogeneous multiaffine polynomials of half total degree, with real stability, full exponent lattice, convergent square-form periods, and integral normalized coefficient sequences at every index. An exact Clausen calculation gives the same period \(4\operatorname{Cl}_2(\pi/3)/(3\sqrt3)\), while their first normalized terms are 9 and 10. A common matroid two-sum gives a six-variable extension with first terms 27 and 30. These are **not graph counterexamples**: the basis coefficients are weighted and their common \(U_{2,4}\) support is nongraphic. They also fail the real determinant/Dodgson-square condition and a unit-coefficient graph bound \(\min F\geq4M_1^2\). Thus the remaining graphic restrictions are substantive.

The [coefficient-one continuation](../work/rank3-matroid-classification.md) completely classifies convergent rank-three matroid basis polynomials on six elements. They are \(e_3\) with zero, one, two disjoint, two intersecting, three, or four suitable triples deleted, giving six isomorphism classes and 271 labeled realizations. Their periods satisfy the [strict analytic order](../work/rank3-period-order.md) \(P_0<P_1<P_D<P_I<P_3<P_4\). Inclusion handles every comparison except the disjoint/intersecting pair; integrating two variables makes their common kernel strictly decreasing in a product that differs by a positive monomial. The argument works for every positive Mellin parameter. The first two normalized sequence terms also distinguish all six classes. Thus period equality, full normalized-sequence equality, and matroid isomorphism are equivalent within this finite class, without numerical period estimates or the proposed interpolation theorem. This does not classify higher-rank matroids or settle the graph converse.

A separate [determinantal test](../work/determinantal-period-scan.md) enforces the real rank-two Gram condition. Its exact period is an entropy expression in \(\log u,\log v,\log(u+v)\). Prime valuations give an exact test for rational proportionality. One bounded scan of 304,192 reduced pairs \(1\leq u\leq v\leq1000\) finds no nontrivial collision, without numerical logarithms. This does not establish an unweighted matroid or graph counterexample, nor a general determinantal injectivity theorem.

The [monotonicity analysis](../work/monotonicity-limit.md) also separates two tempting analytic claims. The graph integral \(I(s)\) is completely monotone because its Laurent function is at least four. The normalized \(J(s)\) is neither completely monotone nor globally log-convex for a nonunit graph, because it decays faster than every exponential. In the weighted countermodel, the two \(I\) families have the same Hepp constant and agree at \(s=1\), but their ordering reverses between small and large positive \(s\). Complete monotonicity and the other retained properties therefore do not make evaluation at one point injective outside the graph class.

A [pointwise-order obstruction](../work/pointwise-graphic-order.md) sharply limits that comparison strategy for actual graph polynomials. A global bound between two equal-rank coefficient-one basis polynomials forces inclusion of their basis sets. D. Lucas's published weak-map theorem excludes proper inclusion for connected binary matroids; the source statement is [Geelen–Oxley–Vertigan–Whittle, Theorem 7.1](https://homepages.ecs.vuw.ac.nz/~whittle/pubs/weak_maps_and_stabilizers.pdf#page=23). Hence two distinct primitive graph polynomials under any fixed edge identification have a ratio unbounded above and approaching zero. Neither original integrand admits a global pointwise ordering, even up to a constant factor. This does not preclude comparisons after partial integration, such as the nonbinary matroid comparison above.

The remaining claim can now be expressed precisely as rigidity of the graph Mellin family: does equality of the single value \(I_{H_1}(1)=I_{H_2}(1)\) force equality of the entire Mellin families? Equivalently, does \(J_{H_1}(1)=J_{H_2}(1)\) force equality of all their integer-dimensional weighted periods? Known graph moves cover some equalities, but their completeness for numerical equality is unproved. Equality across different vertex counts would immediately refute the specified proposition, because the raw sequence recovers that count.

The remaining exceptional eight-loop pair \(P_{8,31}/P_{8,35}\) is a concrete target. Both original exceptional pairs have common seventeen-edge cores, and the Martin recursion gives exact factorial sums valid for every index. Exhaustive structural comparisons exclude termwise graph relabeling after one, two, or three independent vertex eliminations. A small five-vertex replacement connecting \(P_{8,30}\) to \(P_{8,36}\) is not a universal identity: on another admissible background it changes \(M\) from \(78\) to \(86\). The new star–triangle certificate uses the specific exceptional background. The [pair reduction](../work/exceptional-pair.md) and [geometry calculation](../work/exceptional-geometry.md) retain the formulas and valid restricted obstructions.

The fixed-vertex exclusion extends to chains of compensated weighted twists: the generic target transition cores are twist-rigid, have no three-vertex product cut, and admit no uniform nontrivial edge-cut factorization. Star insertion escapes that restricted class and resolves two of the three previously surviving pointwise candidates. The \(31/35\) candidate remains unproved. See [weighted symmetry](../work/weighted-symmetry.md), [cut rigidity](../work/weighted-core-cut.md), and [the new certificate](../work/star-triangle-certificate.md).

The remaining one-transition candidate survived one [fully distinct parameter test](../work/telescoping-core-distinct.md): all six permutations of \((3,2,1)\) give exact equality between \(K_{31,3}\) and \(K_{35,1}\). This tests the six-element parameter orbit missing from the earlier \((2,1,1)\) calculation. The identity frame and the \(b\leftrightarrow c\) frame pass all six comparisons; the other frames do not. The bounded run used 21,136 cached states and did not retest the proved \(30/36\) cases or extend the original graph-sequence prefix. It leaves the one-transition pointwise candidate viable, without proving it.

A new [exterior-function formulation](../work/first-core-exterior.md) turns that candidate into a concrete integral identity. Delete the chosen vertex, mark its four neighbors, and integrate the other five vertices with exponent \(r=D/4\). After placing three marked neighbors at \(0,1,\infty\), the exterior is a function \(F_D(z)\). The first-core period is exactly the two-distance Mellin transform \(\int |z|^{-2b}|1-z|^{-2c}F_D(z)\,d^Dz/\pi^{D/2}\). Positivity and Fourier uniqueness show that equality on any open fixed-dimension parameter set is equivalent to equality of the exterior functions almost everywhere. The note gives the exact distance Jacobian and a Gaussian-regularized inversion. Its graph factorization expresses the source using three one-loop kernels and two remaining integrations, and the target using two two-loop kernels and one remaining integration. Equality of these two explicit functions is still open. If established in one dimension, closing them with the removed four-star proves the original period equality in that dimension; the all-dimensional identity remains necessary for the proposed full-sequence route.

Their [positive Dirichlet representation](../work/first-exterior-dirichlet.md) has twelve edge variables and a degree-six three-color forest polynomial \(\Phi\). The first graph determinant cancels after scale integration, leaving \(\Gamma(2r)\Gamma(r)^{-12}\int\prod s_e^{r-1}\Phi^{-2r}\). The [exact colored supports](../work/first-exterior-polynomial.md) have sizes \((116,183,183)\) and \((133,176,176)\), excluding an edge permutation or an invertible monomial map preserving the full density. A positive electrical star-to-triangle change reduces the two networks further, but introduces a necessary quadratic factor for each eliminated star. Keeping those factors gives a concrete rational recoupling target.

At the equilateral boundary shape, both forest potentials have exact positive stationary points in \(\mathbb Q(\sqrt6)\). Their common minimum is \(112896+46080\sqrt6\), and their eleven-dimensional logarithmic Hessian determinants both equal \(55/216-(2155/20736)\sqrt6\). Their first boundary-distance derivatives agree too. These exact computations show matching exponential rate and Gaussian amplitude; they do not establish equality of the integrals or their higher asymptotic terms.

The [first exterior coefficient](../work/first-exterior-residue.md) also agrees as a polynomial in all three boundary distances, by an exact complementary-forest lookup. A separate [origin-collision analysis](../work/first-core-collision.md) finds the same unique bubble–tetrahedron–bubble marginal chain. Both functions grow as \(\Theta(\log^3(1/\epsilon))\), with the same proved positive lower coefficient \(\kappa_r^3P_D(K_5)/6\), equal to \(8\zeta(3)\) in dimension four. Identifying this with the complete leading coefficient still requires a uniform projective-tail estimate; the record does not claim that estimate or exterior equality.

An [exact one-edge integration](../work/first-exterior-edge.md) reduces the exterior to an eleven-edge product potential \(AB/\prod y\). A new support-exchange certificate proves all forty-eight edge-face factors irreducible over the boundary-distance field. Their factor support counts sum to 482 on the source and 485 on the target. Unique factorization therefore excludes every one-edge beta integration followed by a monomial birational projective change, even allowing boundary-dependent coefficients. A second integration instead yields an explicit \({}_2F_1(r,r;2r;\cdot)\) kernel; a useful transformation must retain that kernel or use a change involving additions.

The [transition-transform kernel](../work/transition-transform-kernel.md) explains why the known outer reconstruction cannot supply this stronger identity by a general inversion. Seven vertex choices in the same \(P_{8,31}\) give distinct positive pure constant-term core families, each reconstructing the same original sequence. Their span has dimension seven and the reconstruction has an exact six-dimensional kernel. Full \(S_3\) orbit sums also give independent positive symmetric arrays with identical unit-corner values, though these sums are not asserted to be individual pure graph-core families. A prime-carry formula identifies the extra prime-dependent polynomial omitted by a naive Lucas inversion. Independent matching weights do recover every coefficient by a finite positive interpolation grid. However, leaving the exterior unchanged permits only the original star or a boundary perfect matching as primitive unit-edge completions: any larger added component has a forbidden cut of at most four edges. A richer realization must change the exterior or leave that completion class.

A new [four-star reflection](../work/four-star-reflection.md) compresses another exact local operation. At a vertex of degree \(2k\) with four spoke multiplicities \(w_i\leq k\), it sends

\[
(w_1,w_2,w_3,w_4)\longmapsto
(k-w_2,k-w_1,k-w_4,k-w_3),
\]

with compensating shifts on two opposite neighbor edges and Martin multiplier \(\prod_i(k-w_i)!/\prod_iw_i!\). Its proof simply swaps two opposite transition entries, leaving every eliminated graph unchanged. A Mellin-variable swap gives the corresponding gamma-factor identity for convergent periods. The three opposite-entry swaps generate an eight-element local group. A hypersimplex argument classifies this precise mechanism: for support valence at least five, no nontrivial uniform transition-coordinate permutation can preserve the eliminated graph through a fixed exterior adjustment. This excludes that higher-valence shortcut, while leaving more general summation identities open.

The same note identifies when an inserted star can first enable a new twist: its center must enter the separator, and the corresponding support disconnection depends only on which triangle bundles were removed completely. This supplies a structural search criterion. The bounded \(31/35\) partial-triangle search at maximum twelve vertices now reaches 93,069 combined states and exhausts one side's queue without a certificate. A reflection extension is retained separately; the bounded search results are not an impossibility theorem for the exceptional identity.

The analytic interpretation permits a further [chamber continuation principle](../work/chamber-continuation.md): it suffices to prove the weighted-core identity on one open homogeneous parameter region. The initial cores in fact converge on the larger connected tube \(\Re(a+b),\Re(a+c),\Re(b+c)>0\), with \(a+b+c=k\); one parameter may be negative. Holomorphy extends an identity from any open real part of this domain to the positive Barnes tube, giving equality in every integer dimension and hence all original Martin terms. The even-degree criterion also gives pointwise Martin equality at integer triples with exactly one zero parameter and the other two positive. Corners with two zero parameters may diverge and require separate treatment.

For the two surviving specific cores, the [maximal signed-domain certificate](../work/first-core-domain.md) is stronger: their ordinary convergence cones coincide exactly with \(a<r,b<2r,c<2r\), where \(r=a+b+c>0\). All 246 cuts per core are nonnegative combinations of these three facets, and each facet has an explicit cut witness. At \(r=1\) the domain is the open triangle with vertices \((-3,2,2),(1,-2,2),(1,2,-2)\). This includes new signed chambers beyond the universal pair-sum cone. A genuine identity on any open part of it would continue to the positive region. The coincident domains do not prove the identity, but enlarge the region available to construct it.

The first [bounded chamber search](../work/ordered-cone-search.md) finds no \(31/35\) certificate: three representative orderings each exhaust 36 whole-triangle states at eleven vertices, and partial insertion on \(a>b>c>0\) exhausts 436 states at ten vertices. Of the latter, 384 contain forms that require the chamber restriction. Thus the method enlarges the available states, but these bounds do not yet resolve the pair.

An [exact arbitrary-chamber closure](../work/chamber-escape.md) strengthens the whole-triangle exclusion: of 1,826 formal twists from the 36-state component, only the same 432 are positive on any open parameter chamber, and every feasible insertion or contraction stays in the component. Thus changing the positive chamber cannot enlarge that particular eleven-vertex whole-triangle class.

The subsequent [signed period move](../work/signed-period-move.md) escapes its edge-positivity restriction. Compensated twists preserve every strict completed cut inequality for arbitrary real edge exponents. Inverse star insertion with positive local arguments also preserves convergence even if a residual edge becomes a numerator. Gamma potentials are unique, and the coefficient bounds from cut convergence make the specified search finite at a fixed vertex bound. These intermediate objects are period integrals; no Martin invariant is assigned to a negative multiplicity. The [initial signed searches](../work/signed-period-search.md) leave a 10,021-state eleven-vertex frontier and exhaust a 2,604-state one-auxiliary class without a connection.

The [safe reflection closure](../work/signed-reflection-closure.md) tests 5,336 additional full-cone four-star reflections on that completed 2,604-state component and finds no new graph or gamma conflict. All 348 extra reflection candidates requiring a smaller positive-parameter chamber also fail: the [exact chamber obstruction](../work/chamber-reflection-obstruction.md) identifies a fixed spoke \(-a\) in each case. Starting afresh in the larger convergence tube, with \(a=-x,b=x+y,c=x+z\) and \(x,y,z>0\), instead exhausts [2,189 signed states](../work/negative-cone-search.md) at ten vertices. Again there is no target and only the original nine-vertex core. These bounded exclusions leave larger auxiliary constructions and other local moves open.

The [two-star local reduction](../work/two-star-local.md) gives more selective search rules: nonadjacent contractions commute, adjacent elimination orders agree directly or through a safe reflection, and a whole second insertion followed by old-star contraction reduces to the existing whole/two-saturated class. A [targeted interaction test](../work/two-star-targeted.md) then constructs all 38 specified second insertions across the blocked numerator edge. None admits a separator containing both marked centers. Its reflection/contraction closure exhausts 3,146 new states, all with eleven vertices; every contraction returns to the known component, with no new smaller core or target. The separator test was corrected to filter marked boundaries before output deduplication, and the earlier record is retained as superseded. These reductions do not justify removing every star greedily: alternating exposure of the two centers remains outside this test.

The subsequent [two-stage alternating-exposure experiment](../work/alternating-star-exposure.md) does escape the old lower component. Its first new ten-vertex graph has a [direct one-saturated insertion](../work/new-lower-insertion.md) on the initial \(K_{31,3}\): on the triple \(\{2,4,7\}\), select \(\beta_{24}=b+c\), \(\beta_{27}=b\), and \(\beta_{47}=2a+c\). The residuals are \(a,0,-2a-c\); the previously absent third edge becomes a numerator. This exact local witness supplies a new seed without replaying the two-star history. A [bounded continuation](../work/alternating-star-continuation.md) retains exactly 150,000 total records, including 5,750 prior anchors. All 3,073 new ten-vertex states have been processed; they have fourteen gamma profiles, but no new nine-vertex core, gamma conflict, or target appears. The checkpoint retains 1,015 eleven-vertex reduction jobs, including the interrupted job, so the higher closure remains incomplete. No third exposure stage or additional insertion was run.

The subsequent [direct one-saturated closure](../work/one-saturated-closure.md) now determines the scope of that new seed. All 138 ordered integer selections give 26 unordered profiles, but only \(\{r,a,b+c\}\) and its permutations can provide a first active placement. Every active source placement already lies in the original 2,604-state component. The [pruning proof](../work/one-saturated-pruning.md) retains old-separator relocation, possible changes of saturation, reciprocal gamma factors, and the unique contractible-center case. The target closure exhausts at 1,147 states, disjoint from the source anchors in all six parameter frames. Thus these full-cone integer profiles give no new reduced core at one auxiliary vertex. The earlier witness is an inert one-auxiliary placement; it remains valid for a construction using two auxiliaries, which the exclusion does not cover.

The new [rational-profile reduction](../work/rational-profile-wall.md) keeps \(f\) independent in \(0<f<r\) and inserts \(\{r,f,r-f\}\). For ten-vertex paths valid on the entire resulting prism, cut convergence bounds every integer edge coefficient and makes the graph state space finite. A first support-cancellation profile has reduced denominator at most thirteen. A specialization can also enable a reflection without canceling an edge; its first full-base-cone positivity box has endpoints in \(\{0,1/3,1/2,2/3,1\}\). These bounds do not control later paths restricted to smaller chambers. One fresh static experiment, consisting of an active insertion and at most one safe twist or reflection, analyzes 558 generic states. Its contractions return only the initial cores, its support walls are the six old integer profiles, and it has no new reflection window or target. Longer rational-profile paths remain open; this is not an orbit exhaustion.

The [two-transition reconstruction](../work/two-transition-reconstruction.md) opens a different core family by removing two nonadjacent vertices. The two parameter triples each sum to \(r\), with the corresponding product of symmetric factorial weights and a four-dimensional Barnes contour. Every such core has a convergent chamber around equal parameters, although the whole positive product domain need not converge. A gamma-one core identity on an open common chamber therefore reconstructs the original periods in all integer dimensions. The [whole-triangle search](../work/double-transition-star.md), including all 72 within-block and block-exchange parameter frames, exhausts 3,593 states at at most ten vertices without a target; it produces 23 eight-vertex states and no smaller core.

A new [compressed weighted planar-duality identity](../work/weighted-planar-duality.md) acts on a positive planar decompletion with edge exponents \(0<\alpha_e<h\), where the completed degree is \(2h\). Dual edge exponents are \(h-\alpha_e\); the completion may be signed, and its convergence follows from the interior of the matroid base polytope. Projective inversion gives the exact factor \(\prod_e\Gamma(\alpha_e)/\Gamma(h-\alpha_e)\). For nonnegative integer completions, the spanning-tree coefficient formula independently gives the Martin factor \(\prod_e(h-\alpha_e)!/\alpha_e!\), retaining the raw dual edge labels. This move is distinct from duality of the expanded regular multigraph. A [static scan of 3,114 earlier one-transition anchors](../work/compressed-weighted-duality.md) finds no positive planar decompletion, even after allowing any open positive-parameter chamber. A [structural lemma](../work/planar-decompletion-obstruction.md) shows that a direct single insertion into an initial graph with no planar decompletion can first create one only by saturating all three triangle edges and deleting the inserted center.

On the 3,593 two-transition states, however, the [static duality scan](../work/double-transition-duality.md) finds 977 eligible decompletions. Constructing the 58 with at most ten dual vertices gives 29 distinct outputs; every one passes exact degree and all nontrivial cut checks, totaling 12,235 cuts. The outputs include a new nonnegative ten-vertex graph and a new signed eight-vertex graph with total gamma counter zero. No output is a target. The signed eight-vertex anchor's no-insertion continuation exhausts in two states. An exact parameter-rank obstruction is stronger: this anchor's edge forms span three dimensions, while every target spans five. Twists, reflections, contractions, whole-triangle insertions, and further compressed duality using inherited forms preserve that span, so no chain of those moves can reach a target from this anchor. Insertions introducing independent parameter forms are outside that discrete invariant.

An analytic [parameter-kernel rigidity lemma](../work/parameter-kernel-rigidity.md) removes that last move-class restriction for gamma-one identities. At fixed dimension, the logarithm of a convergent completed position-space period is strictly convex along every nonzero degree-preserving variation of its aggregated edge exponents. Strict Hölder supplies the inequality; equality would make a sum of logarithmic squared distances constant, which isolated pair collisions and degree balance force to be the zero variation. The Hessian is their covariance, so its kernel for a linear parameter family is exactly the kernel of the edge-exponent map. Equal period families have the same parameter kernel. The new signed anchor has two flat parameter directions at fixed \(r\), while all 117 target frames have none, as certified by four explicit nonzero minors. Therefore **no gamma-one pointwise identity from this anchor to those target families exists on an open chamber**, even through arbitrary-profile insertions. This argument is independent of the proposed Mellin recovery and interpolation. Nonconstant gamma prefactors, nonlinear parameter changes, and identities obtained after Barnes integration remain outside it.

The [nontermwise twin reconstruction](../work/twin-convolution.md) instead combines the original nonnegative twin core's two triples into \(A=a+d,B=b+e,C=c+f\). Its convolution weight has an exact positive separated representation using \(\lfloor r/2\rfloor+1\) common spectral nodes; that node count is optimal within the stated evaluation form. The boundary \(A=B=r,C=0\) is the fourth-Franel sequence divided by \((r!)^4\). A symbolic recurrence certificate excludes a single rational-times-integer-affine-factorial formula defined on that boundary. At index one, the source's universal transition polynomial has a repeated irreducible matching quadric, while each target has two distinct factors, excluding scalar regrouping and relabeling alone. These are structural obstructions, not Martin-prefix comparisons. A graph-dependent relation after applying the Martin functional could still match the explicit spectral contraction.

A separate [bounded extension from the new ten-vertex dual](../work/double-transition-duality-extension-summary.json) first reaches 10,000 new states without a target or genuinely new core on eight or fewer vertices. A [structural continuation](../work/double-transition-transport.md) proves an order-two symmetry of both the source graph and its gamma counter, reducing those 10,001 stored states to 7,241 classes. Resuming the existing queue with that quotient reaches 75,591 stored states at the 120-second search limit, again without a target or new rank-five lower graph. The checkpoint retains 62,464 queued representatives and partial state 13,126. This is an unfinished frontier, not an exhaustion result. Different embeddings, the 919 larger eligible dual completions, and further insertions remain untested.

The later common-good-corner obstruction changes the role of this archive: its standard double-core endpoint target is impossible even with a nonconstant complementary homogeneous Gamma multiplier, under the stated analytic and counter premises. The states and transport information remain valid, but further expansion toward that same target is unnecessary. A future use would need a different criterion, such as an identity after parameter integration.

The [transport analysis](../work/central-transport-structure.md) distinguishes finite central projections from potentially infinite symbolic families. Central integer edge weights at this size lie in \([-28,5]\), but slopes vanishing at the central parameter point can grow without affecting those tests. A repeat word with an exact infinite-order parameter transport would certify an infinite symbolic orbit; none has been found. Conversely, an actual gamma-one transport preserves the positive logarithmic Hessian on the effective parameter space. If all iterates retain a fixed coefficient lattice, their edge-form matrices are bounded and their orbit is finite. In full parameter rank, the transport satisfies \(T^{120}=I\). This last obstruction uses strict convexity, not the proposed Mellin interpolation.

A separate [weighted five-twist census](../work/weighted-five-patch.md) tests connected planar patches of the two initial cores, including signed exterior and completion corrections. All 478 and 488 convergent labeled reflections in the signed mode return a weighted-isomorphic starting core. The subsequent [leaf-compensated census](../work/weighted-leaf-patch.md) similarly finds only starting-core isomorphisms among 378 and 480 convergent moves, all with gamma factor one. The [patch structure](../work/leaf-reflection-structure.md) explains these failures and reduces the potentially active square and two-triangle replacements to existing signed four-star reflections and star insertion/contraction. They may shorten an auxiliary construction, but do not supply a new independent identity.

The proposed Barnes-compatible linear target extension is now closed for standard first-transition cores. The [endpoint-domain theorem](../work/core-gamma-domain.md) proves that such a map must be a parameter permutation. At a wall where a new parameter becomes zero while the other two remain positive, the Barnes gamma weight diverges, but both core periods have finite strictly positive limits. Applying this argument to the map and its inverse forces a positive-cone automorphism, hence a permutation. The [exact target helper](../work/barnes_target.py) remains an algebraic normalization check; its synthetic nonpermutation example cannot be realized by these endpoint core periods. An elementary [gamma-charge diagnostic](../work/gamma-charge-diagnostic.md) separately derives the restriction for exact formal counters generated by the recorded complementary moves. For \(p\) independent transition triples, it gives the entire literal frame group \(S_3\wr S_p\), of order \(6^p p!\). Thus the 72 two-transition frames exhaust this literal matching class; gamma functional equations and contour residues remain outside that statement.

An exact excess-degree identity gives a more focused all-index target. If one vertex \(x\) of a loopless graph \(K\) has degree \(2k+2\), every other vertex has degree \(2k\), and the graph has at least four vertices, then

\[
\sum_{j\ne i}m_j M(K-xi-xj+ij)
\]

is independent of the chosen neighbor \(i\), where \(m_j\) is the multiplicity of \(xj\). Fixing one half-edge and summing over its partner enumerates every full pairing at \(x\) exactly once. Applied to the exceptional edge slide, this yields

\[
M(G_{30}^{[r]})-M(G_{36}^{[r]})
=-\frac12\sum_{t=0}^{r-1}
\frac{\binom{r+1}{t+1}}{r+1}\,E_t.
\]

The [four-dimensional note](../work/four-dimensional.md) defines the auxiliary graph sums \(E_t\) and derives the formula. Exact tests disprove both separate auxiliary parities and combined pointwise reflection antisymmetry. The new star–triangle certificate now implies vanishing of this binomial-weighted total sum through equality of its endpoints; a direct cancellation mechanism within these auxiliary sums has not been obtained.

The [polynomial certificate formulation](../work/telescoping-module.md) replaces an unrestricted weighted-graph search by 360 fixed differential operators on 45 edge variables. It gives an explicit cubic attachment identity and a background term whose Martin evaluation now vanishes by the new exceptional identity, though an explicit certificate within this fixed module remains unavailable. The operators are not proved to generate every Martin relation at ten vertices. Their fixed-degree quotient has dimension one for four vertices at every degree; a generic orthogonal reduction at larger size has explicit polynomial torsion that cannot be ignored. Of the three stronger **pointwise** weighted-core candidates, the two involving \(30/36\) now have exact star–triangle certificates; the one involving \(31/35\) remains conjectural.

Transformations preserving the full circuit polynomial or the Tutte polynomial alone cannot connect the exceptional graphs: both invariants differ, and spanning-tree counts are disjoint across all fixed decompletions. The [Brauer response reduction](../work/brauer-jet.md) instead isolates the derivative at the critical dimension. It expresses the \(30/36\) comparison using two explicit five-vertex unicyclic response matrices and a finite coefficient sum with \(O(r^4)\) summands. The coefficient extraction in each summand remains nontrivial; the needed derivative orthogonality is unproved. A simple common closure gives Martin values \(6\) and \(4\), so a universal equality of the two open responses is false; the specific exceptional exterior is essential. See also [rotor symmetry](../work/rotor-symmetry.md).

A targeted search of newer four-dimensional “magic identities” also produced no direct counterexample. An explicit four-loop identity closes to a rational-multiple relation involving a numerator-weighted graph; its two positive closures are isomorphic to the same zigzag. Promising five-loop pairs retain internal numerator edges that external-only gluing cannot remove. The [magic-identity note](../work/magic-identity.md) records the exact closure and source. Chains through weighted graphs and higher identities remain possible directions.

The [six-loop extension](../work/magic-six-closure.md) examines the eight dihedral seeds in the published magic relation at the vertex count of the exceptional eight-loop pair. Exact extraction and signed graph matching identify every seed in the authors' 26-integrand catalogue. All eight standard closures retain numerators. Allowing every monomial boundary closure without added vertices leaves six seeds blocked by internal numerators, one by incompatible opposite-edge balances, and one with exactly two admissible closures, both isomorphic to \(P_{8,3}\). Neither exceptional graph occurs. This excludes the specified direct six-loop closure mechanism, without asserting that larger exteriors or additive elimination of weighted terms are impossible.

The newer [binary DCI family analysis](../work/binary-closure.md) gives an all-loop exclusion for a separate candidate source, using [He–Jiang, arXiv:2506.20095v3](https://arxiv.org/abs/2506.20095v3) and its corrected ancillary data. Among canonical binary integrands, a monomial closure on the same four boundary vertices is a primitive unit graph exactly when the word strictly alternates; its unique closure is the completed zigzag. Every occurrence of \(00\) leaves a numerator defect that a simple boundary closure cannot remove. Thus the rational ladder/zigzag period ratios do not produce two distinct admissible canonical graphs. An exact classification of the source's 1,307 mapped representatives retains twelve primitive unit graphs. The two identified equal-period pairs have all-index explanations: one is a common three-cut product, and \(P_{10,19}/P_{10,33}\) has an explicit ordinary-twist certificate. Noncanonical representatives, larger exterior graphs, and identities eliminating numerator terms remain outside the all-loop closure theorem.

A distinct source lead, [Jiang, arXiv:2511.21493v1](https://arxiv.org/abs/2511.21493v1), supplies a numerator-free nonplanar patch related to the \(2\times2\) fishnet. The [exact rooted-duality certificate](../work/fourier-fishnet-patch.md) fixes its boundary normalization and proves the identity in every dimension \(D=4k\) with edge exponents \(k\), using the published graphical-function duality theorem. Exhausting common primitive closures with zero, one, or two added exterior vertices gives \(P_{6,2}\) with itself, \(P_{7,5}/P_{7,10}\), and \(P_{8,19}/P_{8,27}\). All have equal full Martin sequences by Fourier-split. The note derives a weighted local replacement with explicit gamma factor, boundary-charge correction, and relative-dual embedding convention. Thus this positive source yields a usable all-dimensional move, rather than a dimension-four counterexample.

The [initial-core Fourier-split scan](../work/relative-fourier-initial.md) covers replacements omitted by the older dual–reflect–dual patch census. Of 544 placements per core, only twenty singleton-star placements are eligible. Their entire continuous allocation family \(\ell_1+\ell_2+\ell_3=r\) has exact regularity and full product-simplex cut certificates, with signed residual boundary edges. Three positive allocations replace the star by a three-vertex triangle patch, with multiplier \(\prod_i\Gamma(\ell_i)/\Gamma(2r-\ell_i)\). The specialization \(\ell=(a,b,c)\) supplies 270 distinct two-sided seed classes. A bounded positive-patch twist meet reaches 10,000 states without a connection and retains 9,275 unprocessed states. A separate static signed-interior pass adds 12,746 classes, again without a cross-side meet. Those new outputs were not expanded.

The uniform-star replacement now has an [exact local factorization](../work/relative-fourier-factorization.md) into the earlier moves. With three positive allocations the word is insertion, reflection, insertion, twist; with two it is insertion, reflection, twist; with one it is the original star relabeled. Every original terminal stays unintegrated, all local gamma arguments and convergence inequalities are retained, and the words use the minimum possible number of auxiliary vertices. This proves a move-level reduction for this specialization, without asserting membership in an older bounded search frontier. Its inverse pattern was tested statically on all 22,746 saved Fourier states: 270 eligible reductions gave only the six existing initial-core parameter-frame classes, with gamma factor one. No new nine-vertex core or opposite-side hit was found, and no output was expanded.

Further concrete exclusions are recorded in [the four-dimensional exploration](../work/four-dimensional.md) and [the Gram-identity note](../work/gram-identity.md): bare electrical transformations preserve logarithmic volume, unit-exponent uniqueness reductions are divergent, and direct completed integration-by-parts terms require a common regulator.

A new [pointwise independence theorem](../work/unit-propagator-independence.md) removes the vertex-count bound for one Gram strategy. In complex dimension \(D\), simple unit-propagator patches with one fixed internal degree vector bounded by \(D\) are linearly independent over rational functions of the external coordinates. At an internal vertex, generic common zeros of its at most \(D\) incident distance quadrics isolate its neighbor set; deleting that vertex gives an induction. Thus in dimension four, a pointwise Gram relation cannot be supported solely on distinct admissible unit graphs. Averaging over internal relabelings also shows that canceling auxiliary weighted terms by graph isomorphisms alone cannot leave a nontrivial unit-graph relation. Integrated weighted identities, integration by parts, and changes of variables remain outside this theorem.

The [new four-point Gram catalogue exploration](../work/higher-gram-exterior.md) uses Jiang's July 2026 primary source with 412 basis integrands and 710 relations. A bounded exact finite-field diagnostic at two external configurations leaves four apparent unit-sector combinations. Explicit graph automorphisms and ordinary conformal double transpositions explain all four in every covered dimension. This is not a generic symbolic-rank certificate for the catalogue: its external conformal identifications go beyond the relabeling-only theorem. No primitive counterexample is produced.

The new [local integration-by-parts classification](../work/ibp-logarithmic.md) treats every polynomial field through degree three that avoids doubled poles at a generic four-star. Quadratic fields are multiples of one conformal stabilizer and have identically zero density divergence. The cubic space has dimension eight; an exact nonzero minor of determinant 6144 supplies the required genericity certificate. Its only nonzero reflection-even moment is

\[
\int_{\mathbb R^4}
\frac{R^2+z^2-|u|^2}{q_1q_2q_3q_4}\,d^4x=0,
\]

where the neighbors lie on a radius-\(R\) sphere in their three-plane, and \(z\) is the transverse coordinate. In dimension \(D=4k>4\), the same fixed numerator has a strictly positive remainder proportional to \(2(D-4)/(D-3)\). This is a genuine dimension-specific additive mechanism. Its exact distance expansion, however, has four unavoidable squared-distance terms, giving numerator factors and individually divergent graph terms. An exterior-only attachment cannot turn it directly into two admissible unit-edge insertions; a regulated cancellation with other identities remains necessary.

The [contact-cancellation analysis](../work/contact-cancellation.md) likewise retains the mixed-gradient and boundary-collapse terms in Green's identity. The ten unit-edge expansions of a six-valent contact core are linearly independent as functions of six generic boundary points, proved by their different clustering singularities. An explicit shared-core graph pair has first Martin values 108 and 92 and rigorously unequal periods. A separate combinatorial argument excludes two different bare contact pairings of four trivalent vertices: the unused matching becomes a forbidden parallel pair. Six trivalent vertices avoid that support obstruction, but an explicit hexagon attachment produces the two seven-vertex graphs with first Martin values 36 and 34 and unequal periods. These witnesses disprove automatic contact-pairing invariance, while leaving background-dependent additive cancellations open.

The [two-star endpoint theorem](../work/two-star-endpoint.md) strengthens the local exclusion to rational boundary prefactors: two distinct adjacent unit insertions of the same boundary-degree profile have logarithmic versus finite collision behavior, so their ratio cannot be rational in boundary squared distances. A separate [two-moment calculation](../work/two-star-moment.md) proves that exterior-only combinations of the cleared even moments cannot cancel all squared-distance terms when the adjacent stars share two or three neighbors. The relevant joint integrals are absolutely convergent, so these exclusions do not discard untracked regulator residues.

The [cross-dependent extension](../work/cross-star-moment.md) allows denominators on the two missing cross spokes when the stars share two external neighbors; quadratic vanishing makes these joint moments absolutely integrable. Constant multipliers cannot remove the non-multiaffine remainder. The [complete ten-coefficient linear ansatz](../work/cross-star-linear.md), with multipliers linear in the four corresponding boundary distances and a constant, also fails generically. Plane specialization forces two barycentric-coordinate multipliers, and an exact six-point Gram reduction leaves a nonzero two-by-two obstruction determinant \(-1/64\). This excludes the specified first cross-dependent family without discarding boundary terms. Higher-degree multipliers, three or more internal stars, and cancellation against a particular exterior remain open.

The minimal [three-star triangle](../work/triangle-star-collision.md) now has a separate exact endpoint exclusion. With two external spokes per internal vertex and boundary-degree profile \((2,2,1,1)\), there are three labeled attachment patterns. Under a shared/private boundary collision, the two path patterns have leading terms \((4/3)g(B)^2g(D)\log^3(1/\epsilon)\) and \(12\zeta(3)g(B)^2g(D)\log(1/\epsilon)\), respectively. The cubic logarithm corrects the earlier tentative quadratic-log guess. A second collision distinguishes the repeated-pair pattern by a logarithm versus a finite \(20\zeta(5)\) limit. Exact bubble convolutions, a positive tetrahedron-residue squeeze, and exterior bounds retain every region. Consequently no two of these three kernels are rationally proportional on generic boundary configurations. Particular exterior integrals and larger additive identities remain open.

A proposed [Dodgson-ratio rigidity lemma](../work/dodgson-ratio.md) also closes the logarithmic power-substitution route. If \(\Psi=axy+bx+cy+d\), multiaffinity and \(bc-ad=\Delta^2\) force the nonconstant ratio \(ad/(bc)\) to have no proper rational power representation, even up to a constant. Comparing logarithmic monodromy then shows that a rational-prefactor identity between two nondegenerate graph kernels can only preserve or invert that ratio, allowing birational background changes. Further integration, sums of kernels, and compensating variable rescalings remain outside this result.

There are now finite exact criteria for two- and three-edge partial diagonals. The two-edge sequence depends precisely on the unordered products \(\{ad,bc\}\). For three edges, the eight graph coefficients obey the principal-minor hyperdeterminant identity; their four antipodal products determine every partial diagonal, and the first four **polynomial** terms recover those products. This is not a four-term test for full Martin sequences. Exhaustive exact comparisons exclude both partial-diagonal strategies for the exceptional pairs under a background-edge permutation. The proofs and case counts are in [fishnet symmetry](../work/fishnet-symmetry.md) and [the three-edge criterion](../work/three-edge-diagonal.md). Direct homogeneous Yang–Baxter, monomial, and single-coordinate mutation routes also have explicit obstructions; composites with more general background changes remain open.

## Continuation state

Research is paused at Owner's explicit request after the weekly quota record reached 99% used on 2026-11-15. The general converse and \(31/35\) certificate remain unresolved; this is a resource pause, not completion. The natural batch is saved, all subagents are terminal, and no computation is running. The proposed results and exact certificates are recorded for a separately assigned review if Owner chooses one. The first-transition searches retain 1,015 alternating-exposure jobs and 9,275 original Fourier-meet states plus 12,746 additional signed-twist outputs; these classes remain incomplete. The 75,591-state double-transition archive is preserved, including its old queue, but its standard complementary-Gamma pointwise target is now excluded and is no longer an expansion target.

The proposed colored-corner framework now also excludes rational prefactors under its analytic premises. Every standard double- and triple-transition complementary-Gamma pointwise target for \(31/35\) is excluded by a common good corner, and finite frame symmetrization cannot rescue the corresponding discrete target. The remaining first-core candidate has a concrete equivalent exterior-function formulation, explicit twelve-variable colored forest polynomials, and a larger exact common signed convergence cone. Its exact equilateral capacity, Hessian determinant, boundary gradient, first auxiliary polynomial, and logarithmic growth all agree. These matches do not prove the function identity.

The most focused constructive target is a positive nonmonomial rational recoupling of the two colored forest integrals, with its full projective measure preserved. Electrical coordinates and one- and two-edge integrations are explicit building blocks, with their quadratic or hypergeometric factors retained. Direct monomial matching, including after one beta integration, is excluded. The collision calculation leaves a specific uniform-tail estimate open before the proposed exact leading coefficient can be claimed. The generic rational-profile one-move census is terminal; longer continuations, especially those valid only on a smaller chamber, remain untested.

The exact six-dimensional transition-transform kernel prevents a general inversion from the outer sequence to the marked core family. The twin source's positive spectral contraction therefore still requires a graph-dependent relation after summation. The all-size pointwise independence theorem also prevents Gram identities plus graph relabelings alone from producing a new primitive pair; genuinely integrated weighted identities remain outside it. General numerical period-map relations and arithmetic at the single physical value remain unresolved. All new computations are terminal, and the input and repository instructions were not modified.
