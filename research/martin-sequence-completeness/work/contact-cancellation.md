# Contact cancellation at a six-valent core

Research date: 2026-11-15. Status: a complete local obstruction argument and an exact finite graph witness, pending any separately assigned review. No equality between different admissible periods is established.

Contracting the joining edge of two four-valent vertices gives a six-valent core. Equality of this contact core is insufficient to recover the original period: the mixed-gradient terms in Green's identity depend on the splitting. For six distinct external points, the ten possible \(3|3\) expansion kernels are linearly independent over constants. A concrete primitive core has two expansion types with different exact periods and different first Martin terms.

## Local expansion

Use the four-dimensional propagator and normalized measure

\[
g(x)=|x|^{-2},\qquad d\mu(x)=\frac{d^4x}{\pi^2}.
\]

Fix six distinct points \(a_1,\ldots,a_6\). For an unordered partition \(A|B\) of their labels into two triples, set

\[
U_A(x)=\prod_{i\in A}g(x-a_i),\qquad
K_{A|B}=\int d\mu(x)d\mu(y)\,
U_A(x)g(x-y)U_B(y).
\tag{1}
\]

Each integrated vertex has four unit propagators, counting the joining edge. The integral converges for generic distinct external points: local individual collisions are integrable, simultaneous \(x,y\) collisions have positive convergence degree, and the decay at infinity is sufficient. Interchanging \(x,y\) identifies \(A|B\) with \(B|A\), leaving ten kernels.

Collapsing the joining propagator by

\[
\Delta_xg(x-y)=-4\pi^2\delta(x-y)
\]

gives the same six-star function for every splitting:

\[
C_6(a_1,\ldots,a_6)
=\int d\mu(z)\prod_{i=1}^6g(z-a_i).
\tag{2}
\]

The right side is finite for distinct external points. Its internal vertex has degree six, so it is not itself a conformal four-valent insertion.

## Exact Green identity

Let \(q_i(x)=|x-a_i|^2\) and \(q_{ij}=|a_i-a_j|^2\). For \(A=\{i,j,k\}\), define the grouped mixed-gradient function

\[
W_A(x)=
\sum_{\{i,j\}\subset A}
\frac{q_i(x)+q_j(x)-q_{ij}}
{q_i(x)^2q_j(x)^2q_k(x)},
\qquad \{k\}=A\setminus\{i,j\}.
\tag{3}
\]

The distributional product rule gives

\[
\Delta U_A(x)=
-4\pi^2\sum_{i\in A}
\delta(x-a_i)\prod_{j\in A\setminus\{i\}}g(a_i-a_j)
+4W_A(x).
\tag{4}
\]

The grouped expression \(W_A\) is locally integrable. Near \(a_i\), the numerator \(q_i+q_j-q_{ij}\) vanishes to first order, softening the nominal fourth-order denominator to an integrable third-order singularity. Splitting this numerator into separate summands would lose that cancellation.

Write

\[
\Phi_B(x)=\int d\mu(y)\,g(x-y)U_B(y),
\]

and

\[
D_i(A,B)=
\left[\prod_{j\in A\setminus\{i\}}g(a_i-a_j)\right]\Phi_B(a_i).
\]

Since \(\Delta\Phi_B=-4U_B\), Green's identity, or distributional convolution followed by Fubini, yields

\[
\int d\mu(x)d\mu(y)\,
(\Delta U_A(x))g(x-y)U_B(y)
=-4C_6.
\]

Substituting (4) proves

\[
\boxed{\;
C_6=\sum_{i\in A}D_i(A,B)
-\int d\mu(x)d\mu(y)\,W_A(x)g(x-y)U_B(y).
\;}
\tag{5}
\]

All terms displayed in (5) converge with their grouped numerators. One can justify the integration by parts on punctured balls, retaining the boundary fluxes at the three \(a_i\); those fluxes are precisely the three contact terms in (4). Infinity contributes zero by decay.

Applying the same formula on the \(B\) side gives the antisymmetric Green relation

\[
\int W_A(x)g(x-y)U_B(y)\,d\mu(x)d\mu(y)
-\int U_A(x)g(x-y)W_B(y)\,d\mu(x)d\mu(y)
=\sum_{i\in A}D_i(A,B)-\sum_{j\in B}D_j(B,A).
\tag{6}
\]

The common six-star contact term cancels. What remains is an additive relation involving mixed-gradient numerators and boundary-collapse terms; it is not an equality between the unmodified kernels \(K_{A|B}\).

## Independence of the ten expansion kernels

**Proposition.** The ten functions \(K_{A|B}\), on generic configurations of six labeled points in \(\mathbb R^4\), are linearly independent over \(\mathbb R\).

**Proof.** Fix one splitting \(A|B\). Move the three points indexed by \(A\) into a small cluster,

\[
a_i=a+\epsilon\alpha_i\quad(i\in A),\qquad \epsilon\downarrow0,
\]

where the \(\alpha_i\) are fixed and distinct. Keep the other three points fixed away from \(a\). The box function \(\Phi_B\) is finite, positive, and continuous near \(a\). After scaling \(x=a+\epsilon u\), dominated convergence in a fixed neighborhood of \(a\) gives

\[
\epsilon^2K_{A|B}\longrightarrow
\left[\int_{\mathbb R^4}d\mu(u)
\prod_{i\in A}|u-\alpha_i|^{-2}\right]\Phi_B(a)>0.
\tag{7}
\]

The triangle integral in brackets converges: its isolated singularities are integrable, and its integrand decays as \(|u|^{-6}\). Outside the fixed neighborhood of \(a\), the original integral remains bounded, so that region disappears after multiplication by \(\epsilon^2\).

Every different unordered splitting \(C|C^c\) divides the clustered triple into two points on one integrated vertex and one on the other. Its potentially singular local part is bounded by a constant multiple of

\[
\int_{|x|,|y|<R}
\frac{d^4x\,d^4y}
{|x-\epsilon\alpha|^2|x-\epsilon\beta|^2
 |y-\epsilon\gamma|^2|x-y|^2},
\tag{8}
\]

with distinct fixed \(\alpha,\beta,\gamma\). The nonclustered propagators have bounded factors there.

The elementary truncated-bubble estimate is

\[
\int_{|y|<R}\frac{d^4y}{|y-u|^2|y-v|^2}
\leq C\left(1+\log_+\frac{R'}{|u-v|}\right)
\tag{9}
\]

for \(u,v\) in a fixed bounded region. To derive it, integrate separately near the two centers, where the contribution is bounded, and over annuli larger than their separation, where the radial integral is \(\int dr/r\).

Applying (9) to the \(y\)-integral in (8) leaves

\[
C\int_{|x|<R}
\frac{1+\log_+(R'/|x-\epsilon\gamma|)}
{|x-\epsilon\alpha|^2|x-\epsilon\beta|^2}\,d^4x.
\]

On \(|x|\geq C_0\epsilon\), an annular estimate bounds this by \(O(1+|\log\epsilon|^2)\). On \(|x|\leq C_0\epsilon\), scaling \(x=\epsilon u\) gives \(O(1+|\log\epsilon|)\), because the remaining singularities and the additional logarithm are integrable on a fixed bounded domain. Regions where only one integration variable is near the cluster contribute at most one logarithm; the remaining regions are uniformly bounded. Therefore

\[
K_{C|C^c}=O(1+|\log\epsilon|^2)
\qquad\text{if }C|C^c\ne A|B.
\tag{10}
\]

In any constant-coefficient relation among the ten kernels, multiply by \(\epsilon^2\) and use (7)–(10). Only the coefficient of \(K_{A|B}\) survives, and it must be zero. Repeating this for each splitting proves the proposition. ∎

Consequently no finite constant linear combination of the single-contact Green identities can cancel all extra terms and leave a nonzero relation supported only on these ten unit-edge kernels. Multiplication of all kernels by a common nonzero exterior factor does not change this conclusion.

The proposition has a deliberate boundary: it does not cover different rational boundary multipliers for different splittings, coincident boundary labels, or cancellation only after integration against one particular exterior graph. In fact, \(K_{A|B}-K_{C|C^c}\) takes both signs, by clustering \(A\) or \(C\), so positivity alone cannot exclude a special integrated cancellation.

## Primitive graph witness with a common core

Take

\[
G_1=K_{4,4},\qquad
V_L=\{0,1,2,3\},\quad V_R=\{4,5,6,7\},
\]

and define

\[
G_2=G_1-\{05,14\}+\{01,45\}.
\tag{11}
\]

Both graphs are simple and four-regular. They are cyclically six-edge-connected. For a nontrivial cut, take its smaller side, of size two, three, or four. The first two sizes have boundary at least six by simplicity; the size-four case has boundary at least six because neither graph has a \(K_4\). For \(G_2\), a \(K_4\) would have to use both same-side edges \(01,45\), but the cross edges \(05,14\) are missing.

Contract the shared edge \(04\), replacing its endpoints by one vertex. Both graphs give exactly the same core: a six-valent apex joined to all vertices of \(K_{3,3}\) on parts \(\{1,2,3\}\) and \(\{5,6,7\}\). Its ten \(3|3\) expansions fall into two isomorphism classes under the core automorphism group: the unmixed split gives \(G_1\), while all nine mixed splits give \(G_2\).

Exact enumeration of ordered complementary spanning-tree pairs after deleting vertex \(7\) gives

\[
2M(G_1)=216,\qquad2M(G_2)=184,
\]

so

\[
M(G_1)=108,\qquad M(G_2)=92.
\]

Explicit maps to the [version-locked census](source/periods-1603.04289v2.txt), listed by source vertices \(0,\ldots,7\), are

\[
G_1\longrightarrow P_{6,4}:\ (1,4,5,6,2,3,7,8),
\qquad
G_2\longrightarrow P_{6,3}:\ (1,2,5,6,7,8,3,4).
\]

Their periods are also provably different, without invoking the Martin conjecture. The exact census evaluations give

\[
\begin{aligned}
P(G_2)-P(G_1)
&=\frac{7344}{5}\zeta(5,3)
-\frac{986}{2625}\pi^8
+2844\zeta(3)\zeta(5),\\
\zeta(5,3)&=\sum_{n>m\geq1}n^{-5}m^{-3}.
\end{aligned}
\]

For \(N=20\), use the finite sums \(L_p=\sum_{n=1}^Nn^{-p}\) and bounds

\[
L_p<\zeta(p)<L_p+\frac1{(p-1)N^{p-1}},
\]

together with the corresponding outer-truncated sum \(L_{5,3}\) and

\[
L_{5,3}<\zeta(5,3)
<L_{5,3}+
\frac{L_3+1/(2N^2)}{4N^4}.
\]

Combining these with \(3.14159<\pi<3.14160\) gives, by exact rational arithmetic,

\[
\boxed{32<P(G_2)-P(G_1)<37.}
\tag{12}
\]

The [script](contact_cancellation.py) checks the graph maps, nontrivial cuts, common contraction, tree-pair counts, and rational inequalities; its [record](contact-cancellation.json) preserves the result and dataset hash. This witness disproves only the auxiliary claim that a shared six-valent contact core forces equal periods.

    uv run research/martin-sequence-completeness/work/contact_cancellation.py

## Remaining route

The six-star argument above does not cover every contact pattern. In particular, contracting an edge between two *trivalent* vertices gives a four-valent vertex. This suggests starting from a pregraph with several trivalent defects and contracting them in different pairings. The following two observations delimit the smallest cases.

## Four trivalent vertices cannot give a nontrivial admissible pair

Suppose a pregraph has exactly four trivalent vertices, with all other vertices four-valent. Consider two different ways to contract two disjoint edges, each pairing all four trivalent vertices, so that every merged vertex has degree four.

Two distinct perfect matchings on the same four vertices have union a four-cycle. After contracting either matching, the two edges of the other matching become parallel edges between the two newly merged vertices. Additional edges among the four defects can only increase that multiplicity.

Consequently the endpoint contains at least two parallel edges. If its vertex count is at least four, the cut around their two endpoints has size at most four, with at least two vertices on either side. This violates the problem's connectivity condition. At three vertices, the only admissible endpoint is the doubled triangle, so both outputs are isomorphic. The two-vertex case is excluded by the problem.

This proves that the bare four-defect, two-contact pairing scheme cannot produce two different admissible endpoints, independently of any Green identity. It assumes ordinary contractions of two disjoint edges. It does not justify discarding self-loops or singular propagators created by other contraction patterns.

## Six trivalent vertices survive graphically but not automatically analytically

The next pattern is a six-cycle of trivalent vertices, each with one exterior spoke. The two alternating perfect matchings contract to a triangle. Its three vertices each carry a pair of the six exterior spokes. No parallel edge is forced, so the four-defect obstruction does not apply.

Nevertheless, the different pairings do not automatically preserve the period. A minimal explicit witness uses four exterior vertices \(A,B,C,D\), with exterior graph \(K_4-AB\), and cyclic spoke labels

\[
(A,B,A,B,C,D).
\]

Each exterior vertex has total degree four: \(A,B\) each receive two spokes, and \(C,D\) each receive one. Number the rim positions \(0,\ldots,5\). The two contact matchings are

\[
\{01,23,45\},\qquad \{12,34,50\}.
\]

Both contractions produce simple four-regular graphs on seven vertices, hence admissible graphs by the small-range cut argument. For the first matching, the triangle's three exterior neighbor pairs are

\[
AB,\quad AB,\quad CD;
\]

for the second they are

\[
AB,\quad BC,\quad DA.
\]

Their complements are, respectively,

\[
C_3\sqcup C_4,\qquad C_7.
\]

For a direct labeled certificate, number \(A,B,C,D\) by \(0,1,2,3\), and the new triangle vertices by \(4,5,6\). The first complement has components \(\{0,1,6\}\) and \(\{2,3,4,5\}\). The second complement is the cycle

\[
0-1-6-2-4-3-5-0.
\]

The established evaluations therefore give

\[
\begin{array}{c|c|c}
\text{matching}&P&M\\
\hline
\{01,23,45\}&36\zeta(3)^2&36\\
\{12,34,50\}&\dfrac{441}{8}\zeta(7)&34.
\end{array}
\]

These two periods are strictly unequal by the elementary bounds already recorded in [the small-range result](counterexample.md#exact-small-graph-result). The script and result file include this six-defect witness as well. Thus the hexagon is a viable *support* for contact manipulation, but its mixed-gradient terms cannot simply be discarded: doing so would assert a false period equality on this explicit background.

A successful additive contact construction must therefore use more than the equality of a collapsed core or the existence of two regularizing pairings. Possible mechanisms still outside these obstructions include background-dependent boundary factors, several contact supports with nontrivial additive cancellation, and rigorously controlled regularized terms. Such a construction must explicitly dispose of the mixed-gradient and boundary-collapse terms before claiming an equality of two primitive unit-edge graph periods.
