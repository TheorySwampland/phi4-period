# Kernel and polarization of the transition transform

Research date: 2026-11-15. The outer factorial reconstruction is noninjective even on genuine same-size core families with nonnegative Laurent coefficients, strictly positive values at every nonnegative index, and positive unit corners. Different choices of the removed vertex in one fixed graph supply exact counterexamples. For \(P_{8,31}\), the stored corner data and multivariate Lucas independence identify an exact six-dimensional kernel on a natural seven-dimensional space. Its symmetric counterpart has equal unit-corner values as well, although its members are finite sums of pure CT families. An explicit polarization recovers all lost parameters; an exact prime-carry formula explains why unpolarized leading-digit reduction does not perform that recovery.

No new graph invariant or sequence prefix is evaluated here. The graph input is the saved [unit-corner table and its marginal signatures](double-transition-corner-martin.md); the rest is an all-index deduction. This does not decide the remaining pure-family identity between \(K_{31,3}\) and \(K_{35,1}\), whose corner signatures already agree.

## Transform and genuine graph fiber

For a pure integer Laurent constant-term family

\[
A(a,b,c)=\operatorname{CT}Z_1^aZ_2^bZ_3^c
\]

and a fixed integer \(d\geq0\), define

\[
\mathcal T_d[A](r)
=\sum_{\substack{a,b,c\geq0\\a+b+c=r}}
(a!b!c!)^d A(a,b,c).
\tag{1}
\]

Let \(G\) be a nonunit primitive completed four-regular graph, and remove a vertex \(v\). If its standard first-transition core has \(n\) vertices, put \(m=2n-4\) and \(d=m-2=2n-6\). The [colored tree-polynomial construction](multivariate-lucas-independence.md#one-transition-martin-consequence) gives a pure CT family \(A_v\) satisfying, for \(r=a+b+c>0\),

\[
M(K_{G,v}(a,b,c))
=\frac{(a!b!c!)^m}{(2r)!}A_v(a,b,c).
\tag{2}
\]

Combining (2) with the exact [first-transition reconstruction](exceptional-pair.md#exact-first-transition-formula) yields

\[
\mathcal T_d[A_v](r)
=R_G(r):=\frac{(2r)!}{(r!)^4}M(G^{[r]}),
\qquad r>0.
\tag{3}
\]

All these transforms agree also at zero, where \(A_v(0)=\mathcal T_d[A_v](0)=1\); set \(R_G(0)=1\). This identity is exact for every choice of \(v\).

Each \(Z_{v,j}\) is a monomial denominator times the square of a spanning-tree polynomial, so all its Laurent coefficients are nonnegative. Each corner has a positive tree-partition coefficient. Consequently

\[
A_v(a,b,c)\geq A_v(e_1)^aA_v(e_2)^bA_v(e_3)^c>0.
\tag{4}
\]

Thus (3) is a source of noninjectivity within actual graph cores, not merely within unrestricted arrays or families supported on a proper parameter subspace.

**Graph-fiber proposition.** Choose \(k\) vertices of one graph whose full CT core families are distinct. On their span \(V\), the transform has rank one and

\[
\dim V=k,\qquad
\ker(\mathcal T_d|_V)
=\left\{\sum_{i=1}^k c_iA_{v_i}:\sum_{i=1}^k c_i=0\right\},
\qquad \dim\ker(\mathcal T_d|_V)=k-1.
\tag{5}
\]

Indeed, [multivariate Lucas independence](multivariate-lucas-independence.md#constant-coefficient-theorem), together with (4), makes the distinct full arrays linearly independent. Equation (3) sends every basis member to the same nonzero sequence \(R_G\), proving (5).

## Exact seven-dimensional example

Take \(G=P_{8,31}\). The core has \(n=9\), hence \(m=14\) and \(d=12\). The saved unit-corner calculation gives the following sorted Martin signatures. No values are recomputed here.

| Removed vertex \(v\) | Sorted triple \(\{M(K_{G,v}(e_j))\}_{j=1}^3\) |
| --- | --- |
| \(1\) | \((184,184,256)\) |
| \(3\) | \((144,240,240)\) |
| \(4\) | \((112,256,256)\) |
| \(5\) | \((204,210,210)\) |
| \(6\) | \((202,202,220)\) |
| \(8\) | \((184,220,220)\) |
| \(10\) | \((168,228,228)\) |

These seven signatures are pairwise distinct, so the seven full families occupy disjoint \(S_3\)-orbits. At a unit corner, (2) says \(A_v(e_j)=2M(K_{G,v}(e_j))\). In particular, the two pure families \(A_3,A_6\) have sorted CT corner triples

\[
(288,480,480),\qquad(404,404,440).
\tag{6}
\]

No fixed parameter permutation identifies them, yet

\[
\mathcal T_{12}[A_3](r)=\mathcal T_{12}[A_6](r)=R_G(r)
\quad\text{for every }r\geq0.
\tag{7}
\]

All positivity properties in (4) hold. This disproves a general implication from equality of full outer reconstructions, even with nonnegative Laurent coefficients and positive unit corners, to a fixed-frame core identity.

More precisely, for

\[
V=\operatorname{span}_{\mathbb Q}\{A_1,A_3,A_4,A_5,A_6,A_8,A_{10}\},
\]

formula (5) describes the exact six-dimensional kernel. For example, the six differences against \(A_1\) form a basis. This is a nullspace characterization on this specified graph-derived space, not a classification of the kernel on every pure CT family.

## Symmetric fiber with equal unit corners

Define the full orbit sums

\[
S_v(x)=\sum_{\sigma\in S_3}A_v(\sigma x).
\tag{8}
\]

Each is a strictly positive \(S_3\)-symmetric integer array. The seven \(S_v\) are linearly independent: expand a proposed relation into pure CT orbit members and group identical full families. The seven orbits are disjoint by their corner signatures, and Lucas independence forces every coefficient to vanish. Stabilizers only repeat a member within its own orbit.

The symmetric factorial weight in (1) gives

\[
\mathcal T_{12}[S_v]=6R_G.
\tag{9}
\]

Moreover every Martin signature in the table sums to \(624\), so for every \(v\) and \(j\),

\[
S_v(e_j)=2\sum_{k=1}^3 A_v(e_k)=4\cdot624=2496.
\tag{10}
\]

All arrays also share \(S_v(0)=6\). Therefore positivity, full \(S_3\) symmetry, equal unit-corner values, and equality of the complete reconstruction still permit a six-dimensional ambiguity on

\[
W=\operatorname{span}_{\mathbb Q}\{S_1,S_3,S_4,S_5,S_6,S_8,S_{10}\},
\]

with the exact kernel again given by coefficient sum zero. In particular, its kernel consists of symmetric arrays vanishing at every unit corner and at zero. Dividing all \(S_v\) by six normalizes their value at zero to one and their unit values to \(416\), without changing the conclusion over \(\mathbb Q\).

The qualification is essential: \(S_v\) is a finite sum of pure CT families, not asserted to be one pure CT family or the invariant of one standard graph core. The example therefore does not disprove injectivity on the narrower class of pure graph core families with a prescribed unit-corner signature. That stronger hypothesis is precisely relevant to the surviving \(31/35\) first-core candidate.

## Leading prime digit and the carry kernel

There is an exact digit reduction for (1), but it is different from the fixed-offset Lucas identity used to distinguish the full core arrays. Write

\[
B_x(z)=\prod_{j=1}^3Z_j(z)^{x_j},
\qquad
P_k(z)=\sum_{|h|=k}\left(\prod_jh_j!\right)^d B_h(z).
\]

Let \(\mathcal C_p\) be the Laurent Cartier operator

\[
\mathcal C_p\left(\sum_\alpha c_\alpha z^\alpha\right)
=\sum_\alpha c_{p\alpha}z^\alpha.
\]

For fixed \(\ell\geq2\), \(u\geq0\), \(d\geq1\), and primes \(p>\max(\ell,u+3)\), put

\[
K_{p,u}(z)=
\sum_{\substack{0\leq v_j<p\\|v|=2p+u}}
\left(\prod_jv_j!\right)^d\mathcal C_p B_v(z).
\tag{11}
\]

**Carry identity.** Every summand of \(\mathcal T_d[A](\ell p+u)\) is divisible by \(p^{d(\ell-2)}\), and

\[
p^{-d(\ell-2)}\mathcal T_d[A](\ell p+u)
\equiv(-1)^{d(\ell-2)}
\operatorname{CT}\bigl(P_{\ell-2}K_{p,u}\bigr)\pmod p.
\tag{12}
\]

For a graph core, \(d\) is even, so the sign is one.

**Proof.** Write each composition coordinate as \(x_j=ph_j+v_j\), with \(0\leq v_j<p\). Its carry \(c\) satisfies

\[
|h|=\ell-c,\qquad |v|=u+cp,\qquad c\in\{0,1,2\}.
\]

The assumed prime bound ensures \(x_j<p^2\), so \(v_p(x_j!)=h_j\). The factorial product thus has valuation \(d(\ell-c)\). After division by \(p^{d(\ell-2)}\), only the \(c=2\) strip can survive modulo \(p\). Wilson's theorem gives

\[
\frac{(ph_j+v_j)!}{p^{h_j}}
\equiv(-1)^{h_j}h_j!v_j!\pmod p.
\]

Frobenius gives \(B_{ph+v}(z)\equiv B_h(z^p)B_v(z)\pmod p\), and constant-term extraction satisfies

\[
\operatorname{CT}\bigl(B_h(z^p)B_v(z)\bigr)
=\operatorname{CT}\bigl(B_h(z)\mathcal C_pB_v(z)\bigr).
\]

Summing the surviving strip proves (12). ∎

Thus the lowest factorial valuation selects the maximal-carry strip, not the fixed small-digit strip. Its auxiliary polynomial \(K_{p,u}\) contains indices of size \(p\) and changes with the prime. One cannot replace it by fixed coefficients \(A(u)\) and invoke multivariate Lucas independence. Formula (12) does not rule out every more refined prime-adic inversion; it identifies the extra information that a proposed leading-digit proof must control. Equations (5)–(7) already rule out an unrestricted inversion regardless of method.

## Constructive polarization

The information lost by (1) can be restored with independent matching weights. Define

\[
H_r[A](y_1,y_2,y_3)
=\sum_{a+b+c=r}(a!b!c!)^d A(a,b,c)y_1^ay_2^by_3^c.
\tag{13}
\]

The unpolarized reconstruction is the single value \(H_r[A](1,1,1)\). In contrast,

\[
A(a,b,c)=\frac{[y_1^ay_2^by_3^c]H_r[A]}{(a!b!c!)^d}
\tag{14}
\]

recovers the full family.

There is an exact finite positive evaluation scheme. At a fixed \(r\), the polynomial \(H_r[A](y_1,y_2,1)\) has total degree at most \(r\). Its values on

\[
(y_1,y_2,y_3)=(i+1,j+1,1),
\qquad i,j\geq0,\quad i+j\leq r
\tag{15}
\]

determine it uniquely. For example, the Newton basis

\[
\binom{y_1-1}{i}\binom{y_2-1}{j},\qquad i+j\leq r,
\]

has a triangular evaluation matrix on (15), with diagonal entries one when indices are ordered by total degree. There are \(\binom{r+2}{2}\) evaluations, the dimension of the arbitrary coefficient array on \(a+b+c=r\); fewer linear evaluations cannot recover every such array.

Equivalently, equality of polarized transforms on any fixed Zariski-dense set of positive rational pairs \((y_1,y_2)\), for every \(r\), forces full core equality. For integer weights, polarization remains inside the abstract pure CT class: replace \(Z_j\) by \(y_jZ_j\).

Realizing these independent matching weights requires additional graph structure. The ordinary primitive unit-edge completion class that leaves the exterior unchanged is too small, as the following obstruction shows. More general constructions must supply parameter-separating data rather than repeated copies of the same unpolarized parent sequence.

## Obstruction to a fixed-exterior closure gadget

Let \(E=G\setminus u\) be the unchanged exterior of a vertex with four distinct neighbors in a nonunit primitive completed four-regular graph. Its four boundary vertices have degree three; every other exterior vertex has degree four. Consider a loopless unit-edge four-regular completion obtained only by adding edges and vertices, without deleting, splitting, or rewiring any part of \(E\). Require the completed graph to be primitive.

There are exactly four available boundary ports, one at each boundary vertex. No added edge can meet any other exterior vertex. If a connected component \(C\) of the subgraph induced by added vertices has at least two vertices, its cut to the rest of the completed graph contains at most these four ports. Both sides contain at least two vertices, so this is a nontrivial cut of size at most four, contradicting primitive \(\phi^4\) connectivity. Consequently every added component must be a singleton.

A singleton added component has no loop or internal neighbor. Four-regularity requires four edges to the exterior, consuming every boundary port. Because each boundary vertex has capacity one, these edges join it once to each of the four distinct boundary vertices. There is no room for any other addition: the completion is exactly the original four-star, up to the name of its central vertex.

If there are no added vertices, the four ports must instead be paired by two edges. Thus the only possibilities are the three perfect matchings of the boundary vertices; a matching closure need not itself be primitive. These possibilities exhaust the class. Allowing parallel edges does not create another case, because each boundary vertex has only one available degree.

Hence arbitrary matching polarizations cannot be implemented by a richer primitive unit-edge four-terminal gadget while retaining this exterior. The only closures in this class are the original star and whichever of the three matching closures are primitive. This is an obstruction to that specific completion route, not to polarization itself. Constructions that split or rewire the exterior, relax primitiveness, or use weighted or numerator families remain outside its scope; no realization of the required independent weights in those larger classes is established here.
