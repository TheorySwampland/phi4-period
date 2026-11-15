# Local reduction of two contractible stars

Research date: 2026-11-15. This note gives local commutation and elimination relations for two positive three-neighbor stars in a signed, cut-convergent period graph. They provide search reductions, but not a global normal-form or completeness theorem. The derivations are proposed results pending independent review; novelty has not been established.

## Convention

Write \(D=2k\). Every vertex has incident exponent sum \(2k\), and every nontrivial completed cut has weight greater than \(2k\). Background edge exponents may be signed. Assume the ambient graph has at least six vertices, as in the current core searches.

A three-neighbor center \(u\) has spokes \(\alpha_1,\alpha_2,\alpha_3\) with

\[
\alpha_1+\alpha_2+\alpha_3=2k,\qquad 0<\alpha_i<k.
\]

Its contraction \(C_u\) adds triangle exponents \(\beta_{ij}=k-\alpha_l>0\). In the convention used by the [signed period search](signed-period-search.md),

\[
\mathcal P(C_uG)=H_u\,\mathcal P(G),\qquad
H_u=\frac{\prod_i\Gamma(\alpha_i)}{\prod_{i<j}\Gamma(\beta_{ij})}.
\tag{1}
\]

The positivity and convergence statements follow from [signed period move](signed-period-move.md). All graph equalities below include addition to existing signed edge exponents and removal of edges whose resulting exponent is zero.

## Nonadjacent centers

**Lemma.** If two contractible centers \(u,v\) are nonadjacent, then

\[
C_uC_vG=C_vC_uG
\]

with the same total gamma multiplier.

**Proof.** Contracting \(u\) changes only edges among \(N(u)\). Since \(v\notin N(u)\), it changes none of the three spokes at \(v\). The analogous statement holds with \(u,v\) reversed. The two added triangle exponent arrays therefore add in either order, and the two factors in (1) are unchanged. Shared exterior neighbors cause no exception. ∎

There is an insertion version. Let \(I_v(T,\beta)\) insert a new positive star on a triangle \(T\) not containing \(u\). Then

\[
C_u I_v(T,\beta)G=I_v(T,\beta)C_uG,
\tag{2}
\]

again with the same gamma multiplier. The selected \(\beta\) forms, rather than the old edge capacities, define the insertion; signed residual edges are allowed.

**Restricted-class caveat.** Equation (2) preserves an unrestricted positive-star insertion. It need not preserve the property “two selected edges equal their old edge exponents.” Contracting \(u\) can increase one or both of those old edge exponents. The equivalent insertion on the reduced graph may then have only one saturated edge, or none. Thus nonadjacent two-star branches cannot automatically be discarded merely because a two-saturated one-star component has been exhausted.

## Adjacent centers with four exterior vertices

Let

\[
N(u)=\{v,a,b\},\qquad N(v)=\{u,c,d\},
\]

where \(a,b,c,d\) are distinct. Put

\[
\omega_{uv}=h,\quad
\omega_{ua}=p,\quad\omega_{ub}=q,\quad
\omega_{vc}=s,\quad\omega_{vd}=t.
\]

Then

\[
p+q=s+t=2k-h,\qquad
0<h,p,q,s,t<k.
\]

Contracting \(u\) leaves \(v\) as a four-neighbor vertex. Its spokes at \(a,b,c,d\) become

\[
(k-q,\ k-p,\ s,\ t),
\]

and the background edge \(ab\) gains \(\delta=k-h\).

Contracting \(v\) instead leaves \(u\) with spokes

\[
(p,\ q,\ k-t,\ k-s),
\]

and the background edge \(cd\) gains the same \(\delta\).

These two reduced graphs are related by the [four-star reflection](four-star-reflection.md) for the partition \(ab|cd\), after relabeling the remaining center. The reflection subtracts \(\delta\) from \(ab\), adds it to \(cd\), and has multiplier

\[
\frac{\Gamma(k-q)\Gamma(k-p)\Gamma(s)\Gamma(t)}
{\Gamma(p)\Gamma(q)\Gamma(k-t)\Gamma(k-s)}.
\tag{3}
\]

The contraction factors are

\[
H_u=
\frac{\Gamma(h)\Gamma(p)\Gamma(q)}
{\Gamma(k-q)\Gamma(k-p)\Gamma(k-h)},\qquad
H_v=
\frac{\Gamma(h)\Gamma(s)\Gamma(t)}
{\Gamma(k-t)\Gamma(k-s)\Gamma(k-h)}.
\]

Their ratio \(H_v/H_u\) is exactly (3). All old and reflected spokes lie in \((0,k)\), so this is a safe reflection in the signed period class.

Consequently, if the lower-vertex search is closed under safe four-star reflections, it need not branch merely over which of these two adjacent centers is contracted first.

## Adjacent centers with one shared exterior neighbor

Now let

\[
N(u)=\{v,a,b\},\qquad N(v)=\{u,a,c\},
\]

with distinct \(a,b,c\). Use the same symbols for the joining edge \(h\), the spokes \(p,q\) from \(u\), and \(s,t\) from \(v\):

\[
\omega_{ua}=p,\quad\omega_{ub}=q,\quad
\omega_{va}=s,\quad\omega_{vc}=t,\qquad
p+q=s+t=2k-h.
\]

The cut around \(\{u,v,a\}\) is nontrivial. Its strict inequality gives

\[
h+p+s<2k,
\qquad
d:=q-s=t-p>0.
\tag{4}
\]

After contracting \(u\), the remaining \(v\) has spokes

\[
k-d,\quad k-p,\quad t
\]

at \(a,b,c\), respectively. It is still a positive three-neighbor star and can be contracted immediately. The total additions to the exterior triangle are

\[
\Delta\omega_{ab}=s,\qquad
\Delta\omega_{ac}=p,\qquad
\Delta\omega_{bc}=d.
\tag{5}
\]

Contracting \(v\) first gives exactly the same final triangle. The total contraction multiplier in either order is

\[
\frac{\Gamma(h)\Gamma(q)\Gamma(t)\Gamma(k-d)}
{\Gamma(k-q)\Gamma(k-t)\Gamma(k-h)\Gamma(d)}.
\tag{6}
\]

For example, in the order \(u\) then \(v\), the first contraction adds \(k-h\) to \(ab\), and the second adds \(k-t\). Their sum is \(2k-h-t=s\), giving the first entry of (5). The remaining entries and the cancellation in (6) follow in the same way from (4).

Thus both centers can be eliminated as one local three-boundary reduction, without branching over their order.

They cannot share both other neighbors in the ambient graphs considered here. Such a configuration would separate \(\{u,v\}\) from the remaining interior by two vertices. More generally, a signed \(D\)-regular graph with a two-vertex separator \(\{a,b\}\) and nonempty interior sides \(A,C\) satisfies

\[
c(A\cup\{a\})+c(A\cup\{b\})=2D.
\]

Both cuts are nontrivial, contradicting strict convergence. This uses regularity and absence of edges between \(A\) and \(C\), not nonnegativity of edge exponents.

## Whole second insertion

**Proposition.** Suppose \(u\) is a contractible center in a cut-convergent graph with at least six vertices. A valid insertion selecting three whole positive triangle bundles of total \(k\) cannot use \(u\) as a triangle vertex, and its triangle cannot equal \(N(u)\). After commuting \(C_u\) before the insertion, the selected triangle is either still whole or is exactly two-saturated.

**Proof.** Any two spokes at \(u\) sum to \(2k-\alpha_l>k\). A positive whole triangle containing \(u\) would already exceed \(k\) on those two edges, so it cannot be selected.

If the selected triangle were \(N(u)\), the internal exponent sum on \(\{u\}\cup N(u)\) would be \(2k+k=3k\). Its cut weight would be

\[
4(2k)-2(3k)=2k=D,
\]

contradicting strict convergence; its complement has at least two vertices.

Therefore the triangle avoids \(u\) and meets \(N(u)\) in at most two vertices. Equation (2) moves the contraction first. If there is at most one shared vertex, none of the selected triangle edges changes, so the insertion remains whole. If there are exactly two shared vertices, the contraction increases exactly one selected edge by a positive amount. The other two selected edges remain equal to their old exponents; the insertion is exactly two-saturated. ∎

This gives a useful restricted reduction: a second whole-triangle insertion followed by immediate contraction of an old star introduces no one-star insertion class beyond whole and two-saturated selections. It explains why immediate double contractions of whole-star frontier states often return to an already explored lower component.

The analogous claim for a second two-saturated insertion is false without enlargement of the lower insertion class. In particular, its triangle may equal \(N(u)\); contraction then changes all three background edge exponents, including both originally saturated ones. The commuted insertion can have zero or one saturated edge.

## Search consequence and limit

The proved relations justify:

* Avoiding duplicate elimination orders for nonadjacent stars.
* Replacing the alternative contraction order of an adjacent four-boundary pair by one safe four-star reflection.
* Collapsing an adjacent shared-neighbor pair directly using (5)–(6).
* Mapping a whole second insertion followed by old-star contraction into an already available whole/two-saturated lower insertion class.

They do not justify greedily removing every contractible center before all other operations. A contraction commutes with a compensated twist only when the separator omits that center. A twist whose separator contains both current centers blocks both immediate contraction commutations and is a useful focused interaction class.

However, simultaneous exposure is not a global necessity: one twist may expose the first center, changing its support so it is no longer contractible, while a later twist exposes the second center. Such alternating exposure is outside a search restricted to a single separator containing both centers.

These are local reduction rules and explicit limits on pruning. They neither prove a unique normal form for the complete signed move calculus nor exclude a two-auxiliary certificate for the exceptional pair.
