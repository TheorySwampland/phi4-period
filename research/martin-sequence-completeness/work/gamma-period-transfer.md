# Gamma-weighted transfer from periods to Martin values

Research date: 2026-11-15. This extends the integer-dimension criterion to a nonconstant gamma multiplier. It uses the proposed Mellin-pole theorem, so it shares that theorem's pending-review status. It supplies a precise counterexample test if a suitable graph certificate is found; no such graph certificate is claimed here.

## Transfer theorem

Let \(Q_1,Q_2\) be loopless primitive \(2h\)-regular multigraphs with the same number \(n\) of vertices, where \(h\geq2\). Keep parallel edges distinct. Their decompletions have the common edge count \(m=h(n-2)\).

In integer dimension \(D=2hs\), \(s=1,2,\ldots\), give every edge exponent \(s\), and denote the normalized completed periods by \(\mathcal J_i(s)\). Suppose

\[
\mathcal J_2(s)=F(s)\mathcal J_1(s)
\qquad(s=1,2,\ldots),
\]

where

\[
F(s)=
\frac{\prod_{i=1}^{p}\Gamma(u_i s)}
{\prod_{i=1}^{p}\Gamma(v_i s)},\qquad
u_i,v_i\in\mathbb Z_{>0},\qquad
\sum_i u_i=\sum_i v_i=C.
\tag{1}
\]

Then

\[
M(Q_2^{[r]})=
\frac{\prod_i(v_i r)!}{\prod_i(u_i r)!}\,
M(Q_1^{[r]})
\qquad(r\geq1).
\tag{2}
\]

The equal argument counts and sums in (1) hold for a star/twist certificate with equal vertex counts at its endpoints. Each star insertion contributes three numerator and three denominator gamma arguments, with numerator argument sum \(D/2\) and denominator sum \(D\); contraction reverses this. The net vertex change is zero. Four-star reflections also preserve both balances.

## Proof by auxiliary simplex integrals

The [even-degree criterion](chamber-continuation.md) writes

\[
\mathcal J_i(s)=\frac{\Gamma(hs)}{\Gamma(s)^m}\,
\mathcal I_i(s),\qquad
\mathcal I_i(s)=\int \mathcal F_i(e^y)^{-s}\,dy,
\]

where \(\mathcal F_i\) is a positive Laurent polynomial with the origin inside its Newton polytope. The common gamma prefactor cancels at positive integer \(s\).

For the positive integer vector \(u=(u_1,\ldots,u_p)\), introduce

\[
U_u(z)=
\frac{(1+z_1+\cdots+z_{p-1})^C}
{z_1^{u_1}\cdots z_{p-1}^{u_{p-1}}}.
\]

Its Newton polytope contains the origin in its interior, and the Dirichlet integral gives

\[
B_u(s):=\int_{\mathbb R_{>0}^{p-1}}
U_u(z)^{-s}\prod_{j=1}^{p-1}\frac{dz_j}{z_j}
=\frac{\prod_i\Gamma(u_i s)}{\Gamma(Cs)}.
\tag{3}
\]

Also,

\[
b_{u,r}:=\operatorname{CT}U_u^r
=\frac{(Cr)!}{\prod_i(u_i r)!}.
\tag{4}
\]

Define \(U_v,B_v,b_{v,r}\) in the same way. Equation (1) implies

\[
\mathcal I_2(s)B_v(s)=\mathcal I_1(s)B_u(s)
\qquad(s=1,2,\ldots).
\tag{5}
\]

The two sides are Mellin integrals of products of positive Laurent polynomials in disjoint variables. Compact moment determinacy therefore extends (5) to their entire positive Mellin families. At nonpositive integers, apply the [Mellin-pole formula](mellin-converse.md), and divide the leading pole coefficient by the corresponding coefficient at zero. The positive tropical factors cancel, giving

\[
\operatorname{CT}\mathcal F_2^r\;b_{v,r}
=
\operatorname{CT}\mathcal F_1^r\;b_{u,r}.
\]

Using (4) and the common source normalization

\[
M(Q_i^{[r]})
=\frac{(r!)^m}{(hr)!}\operatorname{CT}\mathcal F_i^r
\]

proves (2). The case \(p=1\) is trivial because the common sum forces \(u_1=v_1\). ∎

This proof does not assume that an equality known at one physical dimension extends to other dimensions. Its hypothesis explicitly supplies the gamma-weighted identity at every positive integer dimension in the indicated family.

## Rational-weight counterexample criterion

The transfer argument also works when the positive gamma arguments \(u_i,v_i\) are rational. The auxiliary simplex expressions in (3) then involve rational exponents, rather than Laurent polynomials, but they are still positive coercive functions with a positive minimum and finite Mellin integrals for every \(s>0\). Compact moment determinacy requires only these properties. It extends (5) to the positive half-plane, after which the explicit gamma expressions give the meromorphic identity

\[
\mathcal J_2(s)=F(s)\mathcal J_1(s).
\]

Only the endpoint graph Laurent integrals need the proposed pole formula. Their signed interpolation has the same sign on both sides, so

\[
\frac{M(Q_2^{[r]})}{M(Q_1^{[r]})}
=\frac{F(-r)}{F(0)}.
\tag{6}
\]

At every nonpositive integer, \(F\) must therefore have a finite nonzero value: both endpoint interpolation values are nonzero. The quotient in (6) must be a positive rational number. A pole, zero, negative value, or proved irrational value is an obstruction to realizing that gamma multiplier between the proposed positive graph endpoints.

Gamma poles must be evaluated with their slopes. For instance,

\[
\Gamma(-m+c\epsilon)\sim\frac{(-1)^m}{m!\,c\epsilon}.
\]

Substituting a negative integer into a Pochhammer formula derived only on the positive integers can lose these slope factors. When all \(u_i r,v_i r\) are integers, evaluating (6) with the slopes reproduces the factorial formula (2).

Let \(G_1,G_2\) be admissible four-regular graphs of the same size. Suppose a homogeneous convergent period certificate starts with exponent \(s\) on every original edge, ends with the same exponent on every edge of the other graph, and gives

\[
\mathcal P_s(G_2)=F_{\rm phys}(s)\mathcal P_s(G_1).
\tag{7}
\]

All intermediate local exponents are rational multiples of \(s\). Let \(q\) clear their denominators, so \(F_{\rm phys}(qt)\) has the form (1) with integer arguments. Assume the same chain is valid in every positive integer dimension \(4k\), including four dimensions at \(s=1\). Homogeneous strict cut and local-star conditions suffice for this dimensional family.

If

\[
F_{\rm phys}(1)=1,
\]

then the original physical periods agree. Apply the transfer theorem to \(Q_i=G_i^{[q]}\), which are primitive \(4q\)-regular multigraphs. It gives

\[
\frac{M(G_2^{[qr]})}{M(G_1^{[qr]})}
=\frac{\prod_i(v_i r)!}{\prod_i(u_i r)!}.
\tag{8}
\]

The rational-argument version also gives the more sensitive test

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}
=\frac{F_{\rm phys}(-r)}{F_{\rm phys}(0)}
\qquad(r\geq1),
\tag{9}
\]

without waiting for an index divisible by \(q\).

If either displayed Martin ratio differs from one at any index, (7) is a counterexample certificate to the original conjecture. The Martin values are nonzero by the source lower bound for edge-connected regular graphs. Thus an exact nonunit ratio is enough to prove their distinction, even before computing the individual large integers.

Both ingredients are essential: a realizable graph identity (7) with valid convergence, and a distinct Martin value in (8) or (9). A gamma quotient with the desired numerical specialization alone is not a graph counterexample.

## Core-level caution

For a certificate between weighted transition cores, a gamma multiplier that becomes one on \(a+b+c=1\) proves the physical period equality after Barnes reconstruction. A nontrivial multiplier at another value of \(a+b+c\), however, does not alone prove that the original Martin sequences differ: the later Barnes integration might still cancel that discrepancy. One must establish an actual endpoint Martin distinction, or use a direct uniformly weighted completed-graph certificate as in (7)–(9).

The [physical gamma simplifier](physical_gamma.py) applies exact integer gamma shifts and affine-factor cancellation on a chosen total-parameter plane. It is only a sufficient identity screen; it does not implement every reflection or multiplication identity of the gamma function.

## Different endpoint sizes

The positive-integer-dimensional transfer also permits different endpoint vertex counts. Let \(Q_i\) have the same even degree \(2h\), with \(n_i\) vertices and \(m_i=h(n_i-2)\) decompletion edges. Put \(\Delta m=m_2-m_1\). Suppose

\[
\mathcal J_2(k)=F(k)\mathcal J_1(k)\qquad(k=1,2,\ldots),
\]

where \(F\) has equally many positive rational gamma arguments in numerator and denominator, and

\[
\sum_i u_i-\sum_i v_i=-\Delta m.
\tag{10}
\]

This is exactly the argument-sum balance of a homogeneous star/twist chain: insertion changes the vertex count by one and the gamma argument sum by \(-h\).

After removing the endpoint Schwinger prefactors, the identity becomes

\[
\mathcal I_2(k)=F(k)\Gamma(k)^{\Delta m}\mathcal I_1(k).
\]

Append \(\Delta m\) copies of argument 1 to the numerator gamma list when \(\Delta m>0\), or \(-\Delta m\) copies to the denominator when it is negative. Equation (10) makes the augmented total argument sums equal. The two lists can have different lengths; the corresponding positive simplex integrals still permit compact moment determinacy. Their product dimensions also agree, because the difference in list lengths is \(\Delta m\).

The preceding argument therefore gives the full meromorphic identity \(\mathcal J_2(s)=F(s)\mathcal J_1(s)\). The endpoint interpolation signs yield

\[
\frac{M(Q_2^{[r]})}{M(Q_1^{[r]})}
=(-1)^{\Delta m r}\frac{F(-r)}{F(0)}.
\tag{11}
\]

For original four-regular graphs, \(\Delta m=2(n_2-n_1)\) is even, so the sign disappears. The rationality, positivity, and nonvanishing tests thus apply across different graph sizes as well.

A genuine physical-unit certificate between admissible four-regular graphs of different sizes would already refute completeness by [raw-sequence size recovery](sequence-structure.md). This conclusion needs no gamma interpolation at negative integers; the interpolation ratios are stronger necessary filters on a proposed realization.

## First-Martin constraint for scalar star certificates

For the scalar star/twist/reflection move class, write the gamma multiplier in complementary pairs

\[
F(s)=\prod_{0<c<1}
\left(\frac{\Gamma(cs)}{\Gamma((2-c)s)}\right)^{e_c}.
\]

The complementary-argument form follows directly from the local star–triangle factor; middle argument \(c=1\) cancels. At zero,

\[
F(0)=\prod_c\left(\frac{2-c}{c}\right)^{e_c}.
\]

The gamma recurrence at \(s=-1\), where none of these arguments is an integer pole, gives

\[
\frac{F(-1)}{F(0)}
=\frac{(-1)^{\sum_c e_c}}{F(1)}.
\tag{12}
\]

For positive graph endpoints, (11) with \(h=2\) forces the sign to be positive. Therefore every such direct homogeneous certificate satisfies

\[
\frac{P(G_2)}{P(G_1)}=F(1)
=\frac{M(G_1)}{M(G_2)},\qquad
P(G_2)M(G_2)=P(G_1)M(G_1).
\tag{13}
\]

In particular its physical multiplier must be rational. If it is one, the first Martin terms agree automatically, although higher terms need not follow from this calculation. These conclusions are restricted to the indicated homogeneous gamma-certificate class and the transfer theorem; they are not a theorem about arbitrary numerical period equalities.

The subsequent [saddle obstruction](gamma-asymptotic-obstruction.md) strengthens this test for rational scalar arguments. The normalized negative-integer reflection factor is periodic, while the graph saddle formula forces it to have a limit. It must therefore equal one at every index. In particular \(F(0)=1\), the exact Hepp bounds agree, and \(M(G_2^{[r]})J_2(r)=M(G_1^{[r]})J_1(r)\) for every positive integer \(r\). This excludes the previously proposed denominator-sixteen and unequal-size denominator-ten potentials at all graph sizes.

Finally, [scalar gamma rigidity](scalar-gamma-rigidity.md) combines that saddle constraint with graph Lucas congruences and proves that the entire complementary counter vanishes. Thus every direct homogeneous rational scalar star/twist/reflection certificate between the stated primitive uniform four-regular endpoints has multiplier one, equal endpoint size, and identical full Martin sequences. This closes this particular counterexample criterion for that local move class; it does not turn the single numerical-period equality into the stronger certificate hypothesis.
