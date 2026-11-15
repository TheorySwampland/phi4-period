# Primitive rank-three matroid period classification

Research date: 2026-11-15. There are exactly six isomorphism classes of coefficient-one rank-three matroid basis polynomials on six elements with convergent projective period. Their periods, and their full positive Mellin families, are strictly ordered by elementary inclusion and a two-variable integration inequality. Consequently this entire small unweighted class contains no equal-period pair with different normalized Martin sequences. This is a finite nongraph classification, not a general matroid or graph completeness theorem. No numerical period evaluation is used.

## Domain and convergence restriction

Let \(M\) be a rank-three matroid on \(E=\{1,\ldots,6\}\), and write its ordinary basis polynomial as

\[
\Psi_M(x)=\sum_{B\text{ basis}}\prod_{e\in B}x_e.
\]

All coefficients are one. Define

\[
P(M)=\int_{\mathbb R_{>0}^5}\Psi_M(x_1,\ldots,x_5,1)^{-2}\,dx_1\cdots dx_5,
\]

\[
a_M(r)=[x_1^r\cdots x_6^r]\Psi_M^{2r},\qquad
M_M(r)=\frac{(r!)^6}{(2r)!}a_M(r).
\tag{1}
\]

The notation \(M_M\) denotes the polynomial normalization, not the Martin recursion of an associated completed graph. Its integrality follows from the [uniform-squarefree argument](weighted-basis-countermodel.md).

Convergence requires the barycenter \((1/2,\ldots,1/2)\) to lie in the interior of the basis polytope inside the full five-dimensional hyperplane \(\sum_e x_e=3\). This is the general Newton-interior necessity for the Laurent integral \(\Psi_M^2/\prod x_e\), proved in [the graph bridge](graph-bridge.md) without using graphicness. Every basis satisfies \(|B\cap S|\leq r_M(S)\), so a proper set with \(|S|\geq2r_M(S)\) puts that barycenter on or outside a supporting hyperplane and causes divergence.

In particular, a convergent example has no loops, no parallel pair, and no rank-two flat with four or more elements. It is therefore simple, with every line containing at most three points. Any nonbasis triple is then a complete three-point line. Two such triples meet in at most one element.

Conversely, every family \(\mathcal H\) of triples with pairwise intersection at most one defines a rank-three matroid by

\[
\Psi_{\mathcal H}=e_3(x_1,\ldots,x_6)-\sum_{H\in\mathcal H}x_H.
\tag{2}
\]

Here is a direct basis-exchange verification. Given two allowed triples \(B_1,B_2\) and an element \(e\in B_1\setminus B_2\), the candidate exchanges share the two-element set \(B_1\setminus\{e\}\). At most one candidate can be forbidden. If there is only one candidate, it is \(B_2\) itself and is allowed. Thus some exchange always succeeds.

All the resulting classes below converge; the proof is given with their order. Therefore the convergence restriction above is also sufficient in this six-element domain.

## Six classes

A point can lie on at most two forbidden triples: lines through it must use disjoint pairs among the other five points. Hence \(3|\mathcal H|\leq12\), so \(|\mathcal H|\leq4\).

For two forbidden triples, the intersection has size zero or one, giving two classes. A third triple cannot coexist with a disjoint pair, since it would need three elements while meeting each half of the ground set in at most one. Thus three triples meet pairwise. They cannot have a common point, which would require seven elements. Their three pairwise intersections are distinct, and each triple has one further point, giving a unique class.

With four triples, every point has degree two in the line family. Every pair of lines meets in one distinct point, so the six points are the six edges of the complete intersection graph on four lines. This is the unique Pasch configuration. The cases of zero or one triple are immediate.

Representatives are:

| Class | Forbidden triples \(\mathcal H\) | Bases | Labeled realizations |
| --- | --- | ---: | ---: |
| \(0\) | none | 20 | 1 |
| \(1\) | \(123\) | 19 | 20 |
| \(D\) | \(123,456\) | 18 | 10 |
| \(I\) | \(123,145\) | 18 | 90 |
| \(3\) | \(123,145,246\) | 17 | 120 |
| \(4\) | \(123,145,246,356\) | 16 | 30 |

The Pasch representative is the cycle matroid of \(K_4\): label its edges \(1=AB,2=AC,3=BC,4=AD,5=BD,6=CD\). The four forbidden triples are exactly its triangles. Matroid duality replaces a basis polynomial by \((\prod x_e)\Psi(1/x)\), preserving the period by inversion of the projective variables. Thus the ordinary finite \(K_4\) graph period anchors convergence here, whether the chosen polynomial is written in spanning-tree or complementary form.

## Strict period order

Deleting a further positive monomial strictly decreases \(\Psi\), hence strictly increases its convergent reciprocal-square integral. The displayed representatives give

\[
P_0<P_1<P_D,
\qquad
P_1<P_I<P_3<P_4.
\]

The only missing comparison is \(P_D<P_I\), established in full in [the exact order note](rank3-period-order.md). Its short mechanism is as follows. Set \(x=x_1,y=x_6\), and use the four remaining variables to define

\[
A=x_2x_3,\quad B=x_4x_5,\quad
U=(x_2+x_3)(x_4+x_5),\quad
s_1=x_2+x_3+x_4+x_5,\quad s_3=e_3(x_2,x_3,x_4,x_5).
\]

The two polynomials become

\[
\begin{aligned}
\Psi_I&=s_1xy+Ux+(U+A+B)y+s_3,\\
\Psi_D&=s_1xy+(U+B)x+(U+A)y+s_3.
\end{aligned}
\]

After fixing one of the remaining variables projectively, integration over \(x,y>0\) uses

\[
\int_0^\infty\!\int_0^\infty
\frac{dx\,dy}{(axy+bx+cy+d)^2}
=T(ad,bc),
\quad
T(L,K)=\int_0^1\frac{dt}{tL+(1-t)K}.
\]

The value of \(ad=s_1s_3\) is common, while

\[
K_D=(U+A)(U+B)=U(U+A+B)+AB=K_I+AB>K_I.
\]

Since \(T\) strictly decreases in its second argument, the remaining integrands give \(P_D<P_I\). Positivity permits every step by Tonelli. Inclusion bounds \(P_I\) by the finite \(K_4\) period, and the integrated inequality bounds \(P_D\) by \(P_I\), proving convergence without assuming it beforehand for the disjoint class.

Therefore

\[
\boxed{P_0<P_1<P_D<P_I<P_3<P_4.}
\tag{3}
\]

No exact special-value comparison or numerical estimate is needed.

The same order holds for every positive Mellin parameter, not only at the physical point. Indeed, the integrated comparison extends to

\[
\int_0^\infty\!\int_0^\infty
\frac{x^{s-1}y^{s-1}\,dx\,dy}{(axy+bx+cy+d)^{2s}}
=\mathrm B(s,s)\int_0^1
\frac{z^{s-1}(1-z)^{s-1}}{[(1-z)ad+zbc]^s}\,dz,
\qquad s>0.
\]

Its right side strictly decreases with \(bc\), while the retained-variable weights are common and positive. Inclusion also orders the remaining Mellin integrands. All six have the same normalization \(\Gamma(2s)/\Gamma(s)^6>0\), so their normalized \(J\) families inherit this total order on the positive real axis as well.

## Normalized sequence and the two-sum

The [exact script](rank3_matroid_classification.py) enumerates all 271 labeled linear triple families, quotients by all permutations of six elements, and obtains the six classes above. It verifies basis exchange and the strict rank inequalities for each representative. It also computes the first two diagonal coefficients directly by integer polynomial multiplication; the [record](rank3-matroid-classification.json) gives:

| Class | \(M_M(1)\) | \(M_M(2)\) |
| --- | ---: | ---: |
| \(0\) | 10 | 4960 |
| \(1\) | 9 | 3984 |
| \(D\) | 9 | 3600 |
| \(I\) | 8 | 3200 |
| \(3\) | 7 | 2544 |
| \(4\) | 6 | 2016 |

These values distinguish every pair of sequence classes. They are not used to infer any period inequality. All six matroids are self-dual up to isomorphism, so duality supplies no equality between distinct rows.

The disjoint class is precisely the matroid two-sum \(U_{2,4}\oplus_2U_{2,4}\). For the partition \(X=\{1,2,3\}\), \(Y=\{4,5,6\}\),

\[
\Psi_D=e_2(X)e_1(Y)+e_1(X)e_2(Y).
\]

The [two-sum product calculation](weighted-basis-countermodel.md) gives

\[
P_D=P(U_{2,4})^2
=\frac{16}{3}\operatorname{Cl}_2(\pi/3)^2,
\qquad
M_D(r)=M_{U_{2,4}}(r)^2.
\]

In particular \(M_D(1)=3^2\) and \(M_D(2)=60^2\), consistent with the direct computation. This coefficient-one product lies strictly between the one-line and intersecting-two-line classes rather than producing a hidden equality.

## Consequence and scope

Within this complete convergent rank-three, six-element, coefficient-one matroid class, the following are equivalent: equality of periods, equality of the complete normalized sequences, and matroid isomorphism. The strict analytic order proves the period assertion; the exact first-two-term distinction proves the sequence assertion.

Thus the weighted countermodel cannot shed its coefficient weights within this first six-variable matroid class. The result does not classify higher-rank matroids, general coefficient-one multiaffine supports that fail basis exchange, or arbitrary graph period identities. In particular, it is not a claim that coefficient one alone settles the original graph converse.

Reproduce the finite classification and invariant data with:

    uv run research/martin-sequence-completeness/work/rank3_matroid_classification.py
