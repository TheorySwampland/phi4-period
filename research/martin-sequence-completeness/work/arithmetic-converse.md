# Arithmetic strength of the period converse

Research date: 2026-11-15. The main unconditional result here settles the stated equivalence on every fixed-size slice of an infinite two-factor family of triangle-product graphs. Across different sizes, that family gives an exact reduction to the rationality of one explicit logarithm ratio. Adding a third factor produces a corresponding arithmetic obstruction even at fixed graph size. A further construction supplies infinitely many zigzag factors whose Martin sequences are multiplicatively independent. The arithmetic consequences of the full conjecture are conditional; no new numerical independence theorem is claimed.

## Fixed-size product family

Let \(K=K_5\) and let \(O\) be the octahedral graph. Their established values are

\[
A=P(K)=6\zeta(3),\qquad B=P(O)=20\zeta(5),
\qquad M(K)=6,\qquad M(O)=14.
\tag{1}
\]

The period evaluations are the first two cases of the [Brown–Schnetz zigzag theorem](https://arxiv.org/abs/1208.1890v2). The first Martin values appear in the supplied [Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex), table first-martins, and follow from its closed zigzag formula.

Both graphs have two edge-disjoint triangles. The [triangle-gluing construction](product-gluing.md) therefore realizes every product of \(p\) copies of \(K\) and \(q\) copies of \(O\), where \(p,q\geq0\) and \(p+q\geq1\), as an admissible graph. Write \(\mathcal G_{p,q}\) for all graphs obtainable by such gluings; the particular available triangles and identifications may vary.

Every \(G\in\mathcal G_{p,q}\) satisfies the exact identities

\[
\begin{aligned}
|V(G)|&=3+2p+3q,\\
P(G)&=A^pB^q,\\
M(G^{[r]})&=M(K^{[r]})^p M(O^{[r]})^q
\qquad(r\geq1).
\end{aligned}
\tag{2}
\]

In particular, its first Martin value is \(6^p14^q\). Prime valuations at 3 and 7 recover \(p\) and \(q\), respectively.

**Theorem.** Fix any integer \(N\). For every pair of graphs in

\[
\bigcup_{2p+3q=N}\mathcal G_{p,q},
\]

equality of periods is equivalent to equality of full Martin sequences. This is an unconditional statement, independent of the proposed analytic recovery theorem and of any conjectural independence of zeta values.

**Proof.** Elementary integral-tail bounds give

\[
1<\zeta(3)
<
1+\frac18+\frac1{27}+\int_3^\infty x^{-3}\,dx
=\frac{263}{216},
\qquad \zeta(5)>1.
\]

Consequently

\[
A^3<\left(\frac{263}{36}\right)^3<400<B^2,
\tag{3}
\]

where the middle strict inequality has positive rational margin \(470953/46656\).

Two exponent pairs with the same \(N\) differ by

\[
(p-p',q-q')=(3t,-2t),\qquad t\in\mathbb Z.
\]

Their period ratio is \((A^3/B^2)^t\), which equals one only for \(t=0\), by (3). Thus equal periods force equal exponent pairs. Conversely, equal exponent pairs give equal periods and all Martin terms by (2). Finally, equal Martin sequences force equal first terms, whose 3- and 7-adic valuations again give equal exponent pairs. ∎

For \(t>0\), the first graph's period is strictly smaller while its first Martin value is strictly larger:

\[
\frac{P(G)}{P(G')}=\left(\frac{A^3}{B^2}\right)^t<1,
\qquad
\frac{M(G)}{M(G')}=
\left(\frac{6^3}{14^2}\right)^t
=\left(\frac{54}{49}\right)^t>1.
\]

Thus this infinite collection has an exact opposite ordering of period and first Martin value inside each fixed-size slice. No ordering of every higher Martin term is asserted.

## Exact cross-size reduction

Let \(\mathcal G=\bigcup_{p,q}\mathcal G_{p,q}\). On this whole product family, the specified completeness proposition is equivalent to

\[
\frac{\log B}{\log A}\notin\mathbb Q.
\tag{4}
\]

Indeed, the Martin sequence detects the exponent pair unconditionally. The period does so exactly when \(A,B\) are multiplicatively independent, which for positive \(A,B>1\) is equivalent to (4).

More explicitly, any failure of (4) has

\[
\frac{\log B}{\log A}=\frac mn,\qquad
m,n\in\mathbb Z_{>0},
\]

and yields

\[
P(G_{m,0})=A^m=B^n=P(G_{0,n}),
\qquad
M(G_{m,0})=6^m\ne14^n=M(G_{0,n}).
\tag{5}
\]

The two displayed graphs are admissible by triangle gluing, so (5) would be an explicit graph counterexample once the rational relation were established.

Any such counterexample is necessarily a cross-size collision. Equation (3) gives \(\log B/\log A>3/2\). Also,

\[
B<20\left(1+\frac1{32}+\int_2^\infty x^{-5}\,dx\right)
=\frac{335}{16}<36<A^2,
\]

so

\[
\frac32<\frac{\log B}{\log A}<2.
\tag{6}
\]

In particular \(2m>3n\), and the first graph in (5) has strictly more vertices:

\[
|V(G_{m,0})|=3+2m>3+3n=|V(G_{0,n})|.
\]

This reduction is exact. It neither proves the rationality nor proves the irrationality of the ratio in (4). Checking larger finite products numerically cannot decide it.

## Three-factor fixed-size reduction

Add the completed five-loop zigzag \(T=C^7_{1,2}\), with established values

\[
C=P(T)=\frac{441}{8}\zeta(7),\qquad M(T)=34.
\]

It also has two edge-disjoint triangles. An admissible triangle product with \(p,q,r\) copies of \(K,O,T\), respectively, has

\[
|V|=3+2p+3q+4r,\qquad
P=A^pB^qC^r,\qquad
M=6^p14^q34^r.
\tag{7}
\]

The prime valuations at 3, 7, and 17 recover all three factor counts from the first Martin value.

The integer lattice of count differences at fixed size is

\[
2\Delta p+3\Delta q+4\Delta r=0
\quad\Longleftrightarrow\quad
(\Delta p,\Delta q,\Delta r)
=s(3,-2,0)+t(2,0,-1),
\qquad s,t\in\mathbb Z.
\]

Define

\[
U=\frac{A^3}{B^2},\qquad V=\frac{A^2}{C}.
\]

Both lie strictly between zero and one. The inequality for \(U\) is (3), while

\[
A^2<\left(\frac{263}{36}\right)^2
<\frac{441}{8}<C
\]

has middle margin \(2273/1296>0\).

The period ratio for a fixed-size count difference is \(U^sV^t\). Thus the completeness statement on **all fixed-size slices of this three-factor family** is equivalent to multiplicative independence of \(U,V\), or

\[
\frac{\log U}{\log V}\notin\mathbb Q.
\tag{8}
\]

Here the two corresponding first-Martin ratios are \(54/49\) and \(18/17\). They are multiplicatively independent: valuations at 7 and 17 force the two relation coefficients to vanish.

There is a direct same-size counterexample criterion. If positive integers \(s,t\) satisfy \(U^s=V^t\), then

\[
A^{3s}C^t=A^{2t}B^{2s}.
\]

Realize the left side by \(3s\) copies of \(K\) and \(t\) copies of \(T\), and the right side by \(2t\) copies of \(K\) and \(2s\) copies of \(O\). Both resulting admissible graphs have \(3+6s+4t\) vertices, but their first Martin values differ because 17 divides the left one and not the right one.

Conversely, any period collision between distinct factor counts at a fixed size yields a nonzero relation \(U^sV^t=1\). Since \(0<U,V<1\), the nonzero exponents have opposite signs, giving the displayed positive-power criterion. Any integer count difference can be shifted by a sufficiently large common nonnegative count vector to realize both sides as graph products.

This establishes an arithmetic obstruction to a general fixed-loop converse, even though the two-factor fixed-loop family is settled by the elementary ordering theorem. No rationality claim about (8) is made.

## Conditional weight separation

A sufficient arithmetic hypothesis for both reductions is **pairwise numerical MZV weight separation**. Let \(\mathcal Z_w\subset\mathbb R\) be the rational span of products of convergent multiple zeta values of total weight \(w\), and let \(\mathcal Z_0=\mathbb Q\). Assume

\[
\mathcal Z_w\cap\mathcal Z_{w'}=\{0\}
\qquad(w\ne w').
\]

This is an explicit assumption about numerical values. The arguments below use only its restriction to monomials in \(A,B,C\), of weights 3, 5, and 7. They do not require algebraic independence of all monomials of the same weight. A formal or motivic weight grading alone does not supply the assumption: the numerical period map could identify nonzero classes of different weights.

Under this assumption, equality \(A^m=B^n\) with \(m,n>0\) forces \(3m=5n\), hence \(m=5t,n=3t\) for a positive integer \(t\). But

\[
A^5-B^3>
\left(\frac{27}{4}\right)^5-
\left(\frac{335}{16}\right)^3
=\frac{19800253}{4096}>0.
\]

Here \(A>27/4\) follows from \(\zeta(3)>1+1/8\), and the upper bound on \(B\) was proved above. Therefore all two-factor products \(A^pB^q\) are distinct unless their exponent pairs agree. This conditionally establishes the full equivalence on the \(K_5\)/octahedron product family, including comparisons across sizes.

For the three-factor family at a fixed graph grade, equal periods additionally force equal numerical MZV weight:

\[
\begin{aligned}
2p+3q+4r&=2p'+3q'+4r',\\
3p+5q+7r&=3p'+5q'+7r'.
\end{aligned}
\]

The count difference must therefore be \(t(1,-2,1)\). Its period ratio is \((AC/B^2)^t\). The elementary bounds

\[
\zeta(7)<1+\frac1{128}+\int_2^\infty x^{-7}\,dx
=\frac{97}{96},
\qquad B>\frac{165}{8},
\]

together with \(A<263/36\), give

\[
B^2-AC>
\left(\frac{165}{8}\right)^2
-\frac{263}{36}\frac{441\cdot97}{8\cdot96}
=\frac{56761}{3072}>0.
\]

Thus equality forces \(t=0\), so the three count vectors coincide. Pairwise numerical weight separation therefore also establishes the full equivalence on every fixed-size slice of the three-factor family. This is a conditional conclusion; numerical weight separation has not been proved in this exploration.

## General product criterion

Let \(F_1,\ldots,F_t\) be admissible graphs each having two edge-disjoint triangles. Suppose their positive integers \(M(F_i)\) are multiplicatively independent; equivalently, the finite prime-valuation matrix of those integers has column rank \(t\).

Then the conjecture on the family of all iterated triangle products of these factors is equivalent to multiplicative independence of their numerical periods \(P(F_i)\).

The proof is the same as above. For an exponent vector \(e\in\mathbb Z_{\geq0}^t\), the full sequence and the period multiply factorwise, while the first Martin value \(\prod_iM(F_i)^{e_i}\) uniquely determines \(e\). Any nonzero integer relation among the logarithms of the periods can be split into its positive and negative parts and realized as a pair of admissible product graphs. If one side is empty, use the doubled triangle as the unit graph. Thus any such numerical relation contradicts the converse on this product family.

This criterion concerns the actual period normalizations of the specified graphs. A relation only up to an unrelated rational factor does not automatically yield two graphs of equal period.

## Infinite independent Martin family

There are infinitely many completed zigzags whose first Martin values, and hence full Martin sequences, are multiplicatively independent. The following construction uses only the supplied exact zigzag formula.

Write \(Z_n=C^n_{1,2}\), \(n\geq5\), and put

\[
M(Z_n)=2b_n,\qquad
b_n=
\frac{(3n-2)2^{n-4}-(-1)^n}{9}.
\tag{9}
\]

Each \(b_n\) is a positive odd integer. Integrality follows from the source Martin formula; the numerator in (9) is odd and its denominator is odd. Also \(b_n>1\) for \(n\geq5\).

**Prime avoidance lemma.** For any finite set \(S\) of odd primes, there are arbitrarily large \(n\) for which

\[
b_n\equiv1\pmod p\qquad(p\in S).
\tag{10}
\]

**Proof.** Choose an integer \(L\) divisible by \(2\), by \(9p\), and by \(\varphi(9p)\), for every \(p\in S\). Take \(n\equiv4\pmod L\). Then \(n\) is even and, modulo \(9p\),

\[
3n-2\equiv10,\qquad
2^{n-4}\equiv1,\qquad
(-1)^n=1.
\]

Euler's congruence applies because \(p\) is odd. The numerator of (9) is therefore congruent to 9 modulo \(9p\). Dividing this congruence by 9 gives (10). This includes \(p=3\), where the modulus is 27 and the required Euler exponent is 18. Arbitrarily large representatives of the progression may be used. ∎

Start, for example, with \(n_1=5\), \(n_2=6\), whose odd parts are 3 and 7. At each later step, let \(S\) contain all prime divisors of the previously chosen odd parts and use the lemma to choose a larger \(n_j\). Then the \(b_{n_j}\) are pairwise coprime and greater than one.

Choose any prime divisor \(p_j\mid b_{n_j}\). It divides none of the other \(b_{n_i}\) and is odd. Applying its valuation to a finite relation

\[
\prod_j M(Z_{n_j})^{e_j}=1,\qquad e_j\in\mathbb Z,
\]

forces \(e_j=0\). Hence all first Martin values in this infinite family are multiplicatively independent. The common factor 2 causes no ambiguity.

Every \(Z_n\) has two edge-disjoint triangles, so all finite products of this family have admissible realizations. The full completeness conjecture would therefore imply that the corresponding infinite family

\[
\{P(Z_{n_j})\}_{j\geq1}
\]

is numerically multiplicatively independent, or equivalently that its real logarithms are linearly independent over \(\mathbb Q\). Brown–Schnetz identify each of these periods as an explicit rational multiple of \(\zeta(2n_j-7)\). The conclusion concerns these normalized periods; it is not a proof of multiplicative independence of the unscaled zeta values modulo arbitrary rational factors.

The prime-avoidance construction and its graph consequence are exact deductions. No large graph or zeta-value computation is required.

## Arithmetic scope

The rationality problem in (4) is not settled by the primary arithmetic theorems checked in this focused search.

Fischler's [linear-independence theorem](https://arxiv.org/abs/2109.10136v3), also in an [author version dated March 26, 2026](https://www.imo.universite-paris-saclay.fr/~stephane.fischler/siegel.pdf), gives an asymptotic lower bound for the dimension of the span of \(1,\zeta(3),\zeta(5),\ldots,\zeta(s)\). Its introduction distinguishes this from conjectural algebraic independence. Such a linear statement does not exclude the binomial polynomial relation

\[
6^m\zeta(3)^m-20^n\zeta(5)^n=0.
\]

The November 12, 2026 preprint [Fischler–Lai–Sprang–Zudilin](https://arxiv.org/abs/2611.16156v1) gives an asymptotic count of irrational odd zeta values. That theorem likewise does not address the displayed power relation. No conclusion here depends on the status of any individual irrationality claim.

Even transcendence of two positive numbers and rational linear independence of them together with 1 would not suffice in general: for transcendental \(t>1\), the numbers \(t^2,t^3\) have those properties but satisfy \((t^2)^3=(t^3)^2\). Algebraic independence of \(\zeta(3),\zeta(5)\) would be sufficient for (4), but it is a stronger input than is needed by the graph subfamily.

The safe literature conclusion is limited: the checked primary results do not decide (4), and this focused search found no proof of it. This is not an exhaustive literature-wide claim that no such proof exists.

## Consequence for the exploration

The product route now has a complete unconditional result at every fixed loop order for the \(K_5\)/octahedron family, and an exact arithmetic obstruction to extending that result across loop orders. Adding the five-loop zigzag produces a similar explicit obstruction within a single loop order. Numerical weight separation is a sufficient conditional input for both restricted problems. Further unconditional comparison classes follow from [zigzag product order](zigzag-product-order.md), including refinement-comparable partitions and all products with at most two zigzag factors at fixed total grade. The infinite prime-avoidance family shows that the full graph conjecture would also impose infinitely many numerical multiplicative-independence statements. Thus a proof of the general converse must address possible numerical coincidences beyond the completeness of any particular finite list of graph transformations.
