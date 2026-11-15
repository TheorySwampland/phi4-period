# Boundary collision obstruction for two-star identities

Research date: 2026-11-15. This proves a bounded obstruction to combining the surviving even moments into a two-endpoint identity. Two distinct adjacent, unit-weight, four-valent two-vertex insertions with the same boundary-degree profile cannot have kernels differing by a rational function of boundary squared distances. Thus an ambient-independent combination of rationally weighted local moments or Green identities cannot reduce to two such distinct insertions.

The statement is local and kinematic. It does not exclude an equality that appears only after integration against one particular exterior, different boundary-degree profiles, additional internal vertices, or nonrational boundary factors.

## Insertion and boundary profile

Let \(A,B\) be sets of three distinct boundary labels. The two integrated vertices \(x,y\) are joined by one unit edge; \(x\) is joined to the points in \(A\), and \(y\) to those in \(B\). Define

\[
K_{A|B}(a)=\int_{\mathbb R^4\times\mathbb R^4}
\frac{d^4x\,d^4y}{\pi^4}\,
\frac1{|x-y|^2}
\prod_{i\in A}\frac1{|x-a_i|^2}
\prod_{j\in B}\frac1{|y-a_j|^2}.
\tag{1}
\]

The same label may belong to both \(A\) and \(B\), but it cannot occur twice within either set. All distinct boundary labels have distinct generic positions. The kernel is positive and convergent. A shared boundary point has only three singular propagators when \(x,y\) approach it together, in eight integration dimensions; all proper collisions and infinity also satisfy strict power counting.

Interchanging \(x,y\) identifies \(A|B\) and \(B|A\). The boundary-degree profile records \(1_A+1_B\). It therefore fixes the shared set \(S=A\cap B\), of cardinality \(t\), and the private set \(U=(A\cup B)\setminus S\), of cardinality \(6-2t\). The remaining choice is an unordered partition

\[
U=A_0\sqcup B_0,\qquad |A_0|=|B_0|=3-t.
\]

The number of distinct insertions for a fixed profile is ten for \(t=0\), three for \(t=1\), and one for \(t=2\) or \(3\).

## Theorem

Suppose two insertions \(A|B\) and \(C|D\) have the same boundary-degree profile. If

\[
K_{A|B}=R(a)\,K_{C|D}
\tag{2}
\]

on generic Euclidean boundary configurations, where \(R\) is a rational function of their squared distances and is defined generically, then the two partitions agree up to swapping their parts and \(R=1\) as a function on that configuration space.

For \(t=2,3\), the graph statement is immediate because the insertion is unique. The proof for \(t=0,1\) uses a collision that is logarithmic for one kernel and finite for the other.

## Selecting the collision

For distinct unordered partitions of \(U\) into equal blocks of size at least two, there exist two labels \(p,q\) which belong to one block of the first partition and to different blocks of the second. Otherwise every pair in each first block would remain together in the second, forcing equality of the partitions.

Choose such private labels \(p,q\). Move them together according to

\[
a_p=a+\epsilon u,\qquad a_q=a+\epsilon v,
\qquad \epsilon\downarrow0,
\]

where \(u\ne v\), and keep every other point fixed away from \(a\). Choose the fixed data and directions generically so that any proposed nonzero rational factor in (2) is not identically zero or undefined along this path.

## Logarithm in the grouped kernel

Suppose \(p,q\in A\), and let \(c\) be the third label of \(A\). Since the two labels are private, neither belongs to \(B\). Put

\[
\Phi_B(x)=\int_{\mathbb R^4}\frac{d^4y}{\pi^2}
\frac1{|x-y|^2}\prod_{j\in B}|y-a_j|^{-2},
\qquad
H(x)=|x-a_c|^{-2}\Phi_B(x).
\]

The function \(H\) is finite, smooth, and strictly positive near \(a\). The kernel becomes the collision integral

\[
K_{A|B}=\int_{\mathbb R^4}\frac{d^4x}{\pi^2}
\frac{H(x)}{|x-a-\epsilon u|^2|x-a-\epsilon v|^2}.
\]

On an annulus \(C\epsilon<|x-a|<\delta\), its leading term is \(H(a)|x-a|^{-4}\). Since the area of the unit three-sphere is \(2\pi^2\), this gives

\[
K_{A|B}
=2H(a)\log(1/\epsilon)+O(1).
\tag{3}
\]

For completeness, replacing \(H(x)\) by \(H(a)\) contributes a bounded remainder because the difference is \(O(|x-a|)\). Replacing the shifted denominators by \(|x-a|^4\) contributes a bounded annular error of order \(\epsilon\int_{C\epsilon}^{\delta}r^{-2}dr\). Scaling the innermost ball by \(x-a=\epsilon z\) gives a bounded integral, because the separated singularities at \(u,v\) are locally integrable. The region outside the fixed ball is uniformly convergent. Thus the coefficient of the logarithm is nonzero and positive.

## Finite limit in the split kernel

In \(C|D\), the two colliding private labels attach to different integrated vertices. At \(\epsilon=0\), the only new simultaneous singularity has the local form

\[
\frac1{|x-a|^2|y-a|^2|x-y|^2}.
\]

It has three unit propagators in eight dimensions and is locally integrable. A uniform estimate near the collision makes the limit statement explicit. With both integration variables restricted to a ball of radius \(\delta\), the remaining factors are bounded, and the singular contribution is bounded by

\[
C\int
\frac{d^4x\,d^4y}
{|x-a-\epsilon u|^2|y-a-\epsilon v|^2|x-y|^2}.
\]

The truncated bubble estimate from [the contact note](contact-cancellation.md) bounds the \(y\)-integral by a constant times

\[
1+\log_+\!\frac{C\delta}{|x-a-\epsilon v|}.
\]

Its convolution against \(|x-a-\epsilon u|^{-2}\) on the remaining ball is \(O(\delta^2)\), uniformly for sufficiently small \(\epsilon/\delta\). Regions where only one variable approaches \(a\) have an integrable single propagator. Outside these neighborhoods, ordinary dominated convergence applies. Therefore

\[
K_{C|D}\longrightarrow K_{C|D}^{\,0},
\qquad 0<K_{C|D}^{\,0}<\infty.
\tag{4}
\]

The strict positivity follows from positivity of the limiting integrand on a region of nonzero measure.

## Rationality contradiction

Equations (3) and (4) imply

\[
\frac{K_{A|B}}{K_{C|D}}
\sim \frac{2H(a)}{K_{C|D}^{\,0}}\log(1/\epsilon).
\]

Every boundary squared distance is polynomial in \(\epsilon\) along the chosen linear collision path. A nonzero rational function of those distances restricts to a rational function of \(\epsilon\), with leading behavior \(c\epsilon^m\), where \(m\) is an integer and \(c\ne0\). It cannot have a leading logarithm. This contradicts (2) for distinct partitions. For identical partitions, the positive kernels are identical and (2) forces \(R=1\). ∎

The argument accommodates the algebraic Gram relations among many boundary distances: \(R\) is interpreted as an actual rational function on Euclidean configuration space, and the collision is chosen outside any component on which its numerator or denominator vanishes identically.

## Consequence for combined local moments

The even moment from [the local IBP classification](ibp-logarithmic.md) is a rational boundary expression after its Gram denominator is cleared. A controlled combination of such identities, with all boundary and residue terms retained, might cancel many weighted graph terms. If the surviving identity were

\[
R_1(a)K_{A|B}=R_2(a)K_{C|D}
\]

for distinct insertions with the same profile and rational boundary factors, the theorem would rule it out. Therefore the coefficients cannot eliminate every other term while leaving exactly two distinct unit-edge insertions in this support class.

This is stronger than the previous constant-coefficient independence result for the ten disjoint-boundary kernels. It also covers the next case of one shared boundary neighbor and distinguishes pairwise rational proportionality from general rational linear relations with three or more terms.

There is still an important gap to the global period problem. Two different kernels can have the same integral against one particular exterior even though they are not pointwise proportional; in fact their difference changes sign under different boundary collisions. The present theorem excludes an ambient-independent local certificate, not a special integrated cancellation. Different boundary-degree profiles, coefficients depending on an integrated vertex, larger insertion supports, and nonrational boundary kernels remain separate targets.
