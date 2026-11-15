# Scalar Gamma charge and physical normalization

Research date: 2026-11-15. The exact scalar calculation produces nonzero Gamma potentials whose multiplier is one in dimension four and is not identically one. At equal endpoint sizes, the smallest denominator in the recurrence-plus-Gauss relation calculation below is ten; the more restrictive paired recurrence family first has a kernel at denominator sixteen. The rationality obstruction below excludes the entire charge-zero denominator-ten family. **Subsequent result:** the [Gamma saddle obstruction](gamma-asymptotic-obstruction.md) also excludes the denominator-sixteen potential and the unequal-size denominator-ten potential at every graph size, because each has \(F(0)\ne1\). The [stratum calculation](scalar-periodic-filter.md) records the stronger necessary condition and the remaining larger-denominator formal possibility. These graph-endpoint implications use the proposed transfer and Mellin-pole argument and retain its pending-review status. The exact Gamma algebra recorded here remains valid; none of these counters is a graph certificate.

**Further continuation:** the [scalar Gamma rigidity theorem](scalar-gamma-rigidity.md) now excludes every nonzero complementary rational scalar counter from the direct homogeneous graph-certificate class, including the larger-denominator formal vectors. It adds graph Lucas congruences to the transfer and saddle premises; it does not settle arbitrary equality of numerical periods.

## Local restriction

Use the scalar convention

\[
D=4qt,\qquad h=D/2=2qt,\qquad
F(t)=\prod_{j=1}^{2q-1}\Gamma(jt)^{e_j},
\]

with original endpoint edges of exponent \(qt\). Physical dimension four is \(t=1/q\). A convergent positive-argument star insertion selects integers \(\beta_1,\beta_2,\beta_3>0\) summing to \(2q\) and adds

\[
\sum_{i=1}^3(E_{\beta_i}-E_{2q-\beta_i})
\]

to the Gamma counter. A four-star reflection adds the analogous four-term counter with positive spoke indices summing to \(4q\). Thus every such counter satisfies

\[
e_j=-e_{2q-j},\qquad e_q=0,\qquad \sum_j e_j=0.
\tag{1}
\]

The first index moment changes by \(-2q\) for an insertion, by \(2q\) for a contraction, and by zero for a reflection. Equal-size endpoints therefore require

\[
\sum_j j e_j=0,
\quad\text{equivalently}\quad
C(e):=\sum_{j=1}^{q-1}(q-j)e_j=0.
\tag{2}
\]

The separate [move-lattice derivation](move-lattice.md) proves that (1) and (2) are the complete additive integer restrictions on a *formal signed multiset* of same-size local moves. This does not imply that the moves can be concatenated on one graph. In particular, the older [dimension-specific Gamma toy](dimension-specific-gamma.json) was only an algebraic example and did not satisfy (1).

## Paired recurrence family

Impose the additional condition

\[
e_j=e_{q-j}=u_j,
\qquad 1\leq j<q/2.
\]

For odd \(q\), (2) says \(\sum_j u_j=0\). For even \(q\), the midpoint is fixed by

\[
e_{q/2}=-2\sum_j u_j.
\]

Gamma recurrence gives

\[
\frac{\Gamma(j/q)}{\Gamma(2-j/q)}
\frac{\Gamma(1-j/q)}{\Gamma(1+j/q)}
=\frac{q^2}{j(q-j)}.
\]

Consequently

\[
F(1/q)=
\begin{cases}
\displaystyle\prod_j\left(\frac{q^2}{j(q-j)}\right)^{u_j},&q\text{ odd},\\[6pt]
\displaystyle\prod_j\left(\frac{q^2}{4j(q-j)}\right)^{u_j},&q\text{ even}.
\end{cases}
\tag{3}
\]

This is an exact rational-unit problem: use the prime valuations of the factors as matrix rows, and add the charge row \((1,\ldots,1)\) for odd \(q\). The [calculation](scalar_gamma_charge.py) uses rational row reduction; [its record](scalar-gamma-charge.json) retains every matrix for \(2\leq q\leq16\). The column count is \(\lfloor(q-1)/2\rfloor\). Each matrix has full column rank for \(2\leq q\leq15\); the \(q=16\) matrix has rank six and nullity one.

At \(q=16\), with rows ordered by primes \(2,3,5,7,11,13\), the matrix is

\[
\begin{pmatrix}
6&4&6&2&6&4&6\\
-1&0&-1&-1&0&-1&-2\\
-1&0&0&0&-1&-1&0\\
0&-1&0&0&0&0&-1\\
0&0&0&0&-1&0&0\\
0&0&-1&0&0&0&0
\end{pmatrix}.
\]

Its primitive kernel is generated, up to sign, by

\[
u=(-1,1,0,2,0,1,-1),\qquad e_8=-4.
\tag{4}
\]

In particular,

\[
F(1/16)=
\left(\frac{64}{15}\right)^{-1}
\frac{16}{7}\left(\frac43\right)^2
\frac{16}{15}\left(\frac{64}{63}\right)^{-1}=1.
\]

The disappearance of a Gamma residual here is a consequence of the pairing assumption. No claim is made that every rational Gamma relation must have this form.

## Gauss extension

Write

\[
G_j=\frac{\Gamma(j/q)}{\Gamma(1-j/q)},\qquad
g_j=\log G_j,\qquad
g_{q-j}=-g_j.
\]

For arbitrary lower counter \((e_1,\ldots,e_{q-1})\), recurrence rewrites the physical multiplier as

\[
F(1/q)=
\prod_{j<q/2}G_j^{e_j-e_{q-j}}
\prod_{j=1}^{q-1}\left(\frac{q}{q-j}\right)^{e_j}.
\tag{5}
\]

For \(m\mid q\) and \(1\leq a<q/m\), taking the quotient of two [Gauss multiplication formulas](https://dlmf.nist.gov/5.5.E6) gives the exact relation

\[
\sum_{k=0}^{m-1}g_{a+kq/m}-g_{ma}
=\left(1-\frac{2ma}{q}\right)\log m.
\tag{6}
\]

The code adds rational coefficients of these relations as auxiliary variables. Its rows require: cancellation of each remaining \(g_j\), cancellation of each rational prime valuation after (6), and charge zero. Projecting the rational kernel onto the actual Gamma-counter coordinates gives:

| Denominator \(q\) | Counter-space dimension |
| --- | ---: |
| 2–9 | 0 |
| 10 | 2 |
| 11 | 0 |
| 12 | 3 |
| 13 | 0 |
| 14 | 3 |
| 15 | 3 |
| 16 | 4 |

These are exact ranks of the explicitly generated relation module. They are not an assertion that recurrence and multiplication generate every possible identity among rational Gamma values.

## Denominator-ten potential

At \(q=10\), a saturated integer basis of the two-dimensional counter space is

\[
\begin{aligned}
C&=(1,-2,0,0,0,2,-2,4,-3),\\
E&=(0,1,0,-4,0,2,4,-1,-2).
\end{aligned}
\tag{7}
\]

These are lower counters \(e_1,\ldots,e_9\); extend them using (1). The first and second coordinates show directly that the span is saturated: for \(aC+bE\), the first coordinate is \(a\), and the second coordinate is \(-2a+b\). Thus an integral vector in their rational span has integral \(a,b\). The JSON calls the second vector `D`.

The [duplication formula](https://dlmf.nist.gov/5.5.E5) gives

\[
L_1:=\frac{G_1}{G_2G_4}=2^{3/5},\qquad
L_2:=\frac{G_2}{G_3G_4}=2^{1/5}.
\]

For each vector in (7), the recurrence factor in (5) is \(1/4\). Their complete physical multipliers are therefore

\[
F_C(1/10)=\frac14L_1^4L_2^{-2}=1,
\qquad
F_E(1/10)=\frac14L_1^2L_2^4=1.
\tag{8}
\]

They are not homogeneous Gamma identities. At \(t=1\), which here means dimension forty,

\[
F_C(1)=\frac{20825}{34606},\qquad
F_E(1)=\frac{203125}{263296}.
\tag{9}
\]

The formal Martin factors at duplication index ten are

\[
\prod_j(j!)^{-C_j}=\frac{75411}{44200},\qquad
\prod_j(j!)^{-E_j}=\frac{1008423}{765625}.
\tag{10}
\]

The first has 19-adic valuation \(+1\), because \(C_{19}=-1\) is the only index large enough to include 19 in its factorial. The second has 17-adic valuation \(+1\). The inverse sign in \((j!)^{-e_j}\) is essential: the period and Martin factors have opposite Gamma/factorial counters.

Each vector has full \(\ell^1\)-norm 28. The [formal move construction](move-lattice.md) realizes each using four reflection counters or six star counters, and proves these counts minimal. It also shows that every individual reflection can be embedded in a convergent weighted \(K_5\). None of these local realizations supplies common uniform endpoints.

## Endpoint parity restriction

This section adds a necessary endpoint condition beyond the abstract additive move lattice. Suppose a homogeneous chain is actually realized between primitive uniform graphs of equal size. Apply the rational extension of the [Gamma-weighted transfer theorem](gamma-period-transfer.md), together with its proposed Mellin-pole interpolation. Then

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
=\frac{F(-r/q)}{F(0)}>0.
\tag{11}
\]

The Gamma quotient has the finite positive zero-limit

\[
F(0)=\prod_j j^{-e_j}.
\]

Complement antisymmetry cancels its pole orders at every \(-r/q\): the condition \(q\mid rj\) holds simultaneously for \(j\) and \(2q-j\). Applying [Gamma reflection](https://dlmf.nist.gov/5.5.E3) before taking the limit gives

\[
\frac{F(-r/q)}{F(0)}
=\frac{(-1)^{\sum_{j<q,\ q\nmid rj}e_j}}{F(r/q)}
\prod_{\substack{1\leq j<2q\\q\mid rj}}j^{-e_j}.
\tag{12}
\]

For a nonpole complementary pair, its sine quotient is \(-1\). For a pole pair, the quotient of the sine slopes is \(j/(2q-j)>0\), which explains the final product. Every factor except the sign in (12) is positive. Hence an actual uniform-endpoint chain must satisfy

\[
\sum_{\substack{1\leq j<q\\d\nmid j}}e_j\equiv0\pmod2
\qquad(d\mid q).
\tag{13}
\]

Equivalently, each sum over a fixed \(\gcd(q,j)\) stratum is even. This condition is not automatic for a formal local counter: at \(q=3\), the reflection spokes \((1,3,4,4)\) give lower counter \((1,-2)\), which has odd total. It can be a valid weighted local identity, but cannot by itself be the complete counter between the primitive uniform endpoints in (11).

The denominator-ten vectors and the denominator-sixteen vector all pass (13). For \(r=1\), there are no pole arguments because \(e_q=0\), so (11)–(13) imply

\[
\frac{M(G_2)}{M(G_1)}=\frac1{F(1/q)}.
\]

Thus an actually realizable physical-unit counter of this class necessarily preserves the first Martin term. A discrepancy must appear later.

Without imposing physical multiplier one, the same formula gives the stronger invariant

\[
P(G_2)M(G_2)=P(G_1)M(G_1),\qquad
\frac{P(G_2)}{P(G_1)}=F(1/q)=\frac{M(G_1)}{M(G_2)}\in\mathbb Q_{>0}.
\]

This applies across endpoint sizes under the unequal-size transfer theorem. It is a restriction on the direct homogeneous scalar certificate class, not on arbitrary numerical period equalities.

## Denominator-ten rationality obstruction

The denominator-ten formal construction fails a stronger endpoint condition. Set

\[
A=\frac{\Gamma(1/5)}{\Gamma(4/5)},\qquad
B=\frac{\Gamma(2/5)}{\Gamma(3/5)},\qquad
R_r=\frac{F(-r/10)}{F(0)}.
\]

Exact recurrence and duplication give

\[
\begin{aligned}
R_{C,2}&=\frac{6722800}{41067}A^{-6}B^8
\approx1.05504344586587012569320955177,\\
R_{E,2}&=\frac{67392000000}{102487}A^{-8}B^{-6}
\approx1.03004655800467877955785338479,\\
R_{C,4}&=\frac{167133645333769863937500}{220907829190836403}A^{-8}B^{-6},\\
R_{E,4}&=\frac{47151929775808}{6689375443281825}A^6B^{-8}.
\end{aligned}
\tag{15}
\]

All these values are finite and positive. At indices two and four, the only potentially integral Gamma indices are \(j=5,10,15\), whose counters vanish. The remaining first few values are rational:

| Index \(r\) | \(R_{C,r}\) | \(R_{E,r}\) |
| --- | --- | --- |
| 1 | 1 | 1 |
| 3 | \(202379310848/181001754983\) | \(3474871553/3272791808\) |
| 5 | \(3453125/8083152\) | \(15065589/104857600\) |
| 10 | \(75411/44200\) | \(1008423/765625\) |

At index five the pole-slope factors in (12) are \(49/144\) and \(49/384\), respectively. The complete exact expressions for indices one through ten are retained in the JSON. The decimal values in (15) are evaluations of the exact Gamma expressions, not rationality certificates.

**Proposition, conditional on Gamma-period transfer and Mellin-pole interpolation.** No nonzero element of the denominator-ten counter space generated by \(C,E\) can be the complete counter of a homogeneous convergent chain between the primitive uniform endpoints in (11).

**Proof.** Suppose the counter is \(aC+bE\), with \((a,b)\ne(0,0)\). Since Martin invariants are positive integers, both \(R_2\) and \(R_4\) must be positive rational numbers. The rational factors in (15) then show that

\[
A^xB^y\in\mathbb Q_{>0},\qquad
A^{-y}B^x\in\mathbb Q_{>0},
\qquad
x=-6a-8b,\quad y=8a-6b.
\]

The exponent matrix has determinant

\[
x^2+y^2=100(a^2+b^2)>0.
\]

Elimination implies that both \(A\) and \(B\) are algebraic. Gamma reflection now gives

\[
\Gamma(1/5)^2=\frac{\pi A}{\sin(\pi/5)},\qquad
\Gamma(2/5)^2=\frac{\pi B}{\sin(2\pi/5)}.
\]

The sine values are algebraic. Thus both Gamma values would be algebraic over \(\overline{\mathbb Q}(\pi)\), contradicting the Grinspan–Vasil'ev theorem that at least one is transcendental over \(\mathbb Q(\pi)\). This theorem is explicitly cited in [Rivoal's research paper, page 1](https://rivoal.perso.math.cnrs.fr/articles/gammater.pdf#page=1), with the original reference to Grinspan's thesis, Theorem 3.3.5, page 52. ∎

The argument does not require proving that either single expression in (15) is irrational. It uses the simultaneous rationality of two required Martin ratios. The four-reflection and six-star *formal* decompositions remain correct; the proposition supplies an obstruction to assembling them into the specified uniform-endpoint graph certificate.

## Denominator-sixteen continuation

For the paired vector (4), Gamma recurrence reduces every positive integer-dimensional value to a rational number. With \((x)_k=x(x+1)\cdots(x+k-1)\),

\[
F(k/q)=\prod_{j<q/2}
\left[
\frac{((k/2)_k)^2}
{(kj/q)_k(k-kj/q)_k}
\right]^{u_j}
\quad(q\text{ even},\ k\geq1).
\]

In particular,

\[
F(2/16)=\frac{6256}{5775},\qquad
F(0)=\frac{35035}{36363},\qquad
F(1)=\frac{85195979}{22624875}.
\]

Exact Laurent limits, retaining each pole slope \(j\), give

\[
\begin{aligned}
\frac{F(-1/16)}{F(0)}&=1,\\
\frac{F(-2/16)}{F(0)}&=\frac{1925}{168912},\\
\frac{F(-1)}{F(0)}&=\frac{1412945625}{5522248457}
=\frac{3\cdot5^4\cdot7^3\cdot13^3}{11^4\cdot23^3\cdot31}.
\end{aligned}
\tag{14}
\]

The last expression is the formal factorial factor at duplication index sixteen, with 31-adic valuation \(-1\). The middle expression would already distinguish the second Martin terms if a graph certificate with this potential existed. Substituting a negative integer into the positive-dimensional Pochhammer formula without accounting for Gamma pole slopes gives an incorrect answer.

## Graph realization gap

The denominator-sixteen scalar mechanism meets the complement, size-charge, and endpoint-parity conditions, and its integer-index ratios are rational. It also has a short signed local-move decomposition. However, the subsequent [Gamma saddle obstruction](gamma-asymptotic-obstruction.md) requires \(F(0)=1\), excluding this counter at every graph size. Its formal move decomposition cannot be assembled into the specified uniform-endpoint chain under that theorem's premises. Independently, twists, reflections, and contractions preserve the existing scalar coefficient lattice; starting with uniform weight \(q\), a finer star insertion is needed before indices coprime to \(q\) can arise. The [move-lattice note](move-lattice.md) gives the regularity argument that removes the apparent division by two in a compensated twist.

The charge-zero denominator-ten family is eliminated by the preceding rationality obstruction, conditional on transfer. The denominator-sixteen counter is eliminated by the stronger saddle test. The algebraic counter, a formal signed move multiset, and an executable graph certificate remain distinct levels of evidence.

## Unequal-size recurrence potential

The equal-size restriction matters. If the endpoint vertex change is \(\Delta n=n_2-n_1\), the local calculation instead imposes

\[
C(e)=q\Delta n,\qquad \sum_j j e_j=-2q\Delta n.
\tag{16}
\]

The root exploration supplied the following new paired candidate at denominator ten:

\[
(e_1,\ldots,e_9)=(1,1,0,-2,-2,-2,0,1,1),
\qquad C(e)=-10,\qquad\Delta n=-1.
\tag{17}
\]

Extend by complement antisymmetry as before. Its physical multiplier is one by recurrence alone:

\[
F(1/10)=
\frac{(100/9)(25/4)}{(25/6)^2\cdot4}=1.
\tag{18}
\]

The midpoint exponent \(e_5=-2\) contributes the last factor \(1/4\). Every positive integer-dimensional value and every normalized negative-integer value reduces to a rational number. Thus the fifth-Gamma obstruction used for (7) does not apply. Its zero-limit and dimension-eight multiplier are

\[
F(0)=\frac{627}{1568},\qquad
F(2/10)=\frac{13068}{637}.
\]

The exact normalized negative values are:

| Index \(r\) | \(F(-r/10)/F(0)\) |
| --- | --- |
| 1 | 1 |
| 2 | \(637/117612\) |
| 3 | \(114911381/137294942400\) |
| 4 | \(1414189/1760856926400\) |
| 5 | \(51/8789580800\) |
| 10 | \(5491/14277159707317812264960000\) |

The last ratio is exactly the inverse factorial counter and has 19-adic valuation \(+1\). All divisor-stratum parity conditions (13) hold. The code retains all indices one through ten, including prime valuations.

Interpreting this table as Martin ratios requires the **unequal-size** extension of [Gamma-period transfer](gamma-period-transfer.md). The equal-size theorem alone is insufficient because its endpoint Schwinger normalizations have different powers of \(\Gamma(s)\). Under the unequal-size extension and Mellin-pole interpolation, the table gives necessary endpoint constraints, including equal first Martin values and a second-term ratio \(637/117612\). **Subsequent exclusion:** the [Gamma saddle obstruction](gamma-asymptotic-obstruction.md) requires \(F(0)=1\), whereas this counter has \(627/1568\). Thus it cannot be realized between the specified uniform endpoints at any size, conditional on that theorem; its algebraic identities and formal local-move expressions remain valid.

Reproduce the exact finite calculation with:

    uv run research/martin-sequence-completeness/work/scalar_gamma_charge.py
