# Activation pruning for one-saturated initial insertions

Research date: 2026-11-15. Under the explicit hypotheses below, it is safe to seed only active one-saturated placements, while including all placements with at least two saturated edges, when seeking a new reduced core or a nontrivial same-size endpoint. This preserves the exact gamma normalization. It does not preserve enumeration of every intermediate graph. The argument is proposed and awaits independent review; no novelty claim is made.

## Hypothesis and convention

Let the initial weighted core \(G\) have \(n\) vertices and regular degree \(D=4r\). Assume:

* Its generic unsigned support is four-vertex-connected.
* Every vertex of support degree four has four equal spoke forms \(r\).
* Its signed compensated-twist orbit, with parameter labels fixed, consists only of its initial weighted isomorphism class.

These are the hypotheses supplied for the initial \(K_{31,3}\) and \(K_{35,1}\) cores. The argument here uses them; it does not recompute their censuses.

Insert one new positive three-star center \(v\) on \(T=\{x,y,z\}\), using selected forms \(\beta_{xy},\beta_{xz},\beta_{yz}>0\) with sum \(2r\). Residual background exponents may be signed. An edge is *saturated* when its selected form equals its old form identically. Support and saturation are generic symbolic notions; extra coincidences on a parameter hyperplane are outside this statement.

For a one-saturated placement, call the placement **active** if either:

1. The inserted graph has a four-vertex separator containing \(v\); or
2. A nonidentity safe four-star reflection is available at an old vertex.

For the second test, retaining every safe reflection with a nonzero shift is conservative; it is unnecessary to prove that its output is a new unmarked isomorphism class.

## Exact separator criterion

Suppose \(xy\) is the unique saturated pair. Both residual pairs \(xz,yz\) are nonzero.

**Lemma.** A four-separator containing \(v\) must be

\[
\{v,z,p,q\},
\]

with \(x,y\) outside the separator. It exists exactly when \(xy\) is a bridge in the unsigned support of

\[
G-\{z,p,q\}.
\tag{1}
\]

**Proof.** Deleting \(v\) and three old vertices \(S\) leaves \(G-S\), with \(xy\) deleted and possibly additional residual edges on \(xz,yz\). The graph \(G-S\) is connected.

If \(x\) or \(y\) belongs to \(S\), removing \(xy\) has no effect, so the result stays connected. Otherwise, if \(z\notin S\), the two nonzero residual edges give the path \(x-z-y\), reconnecting the endpoints even if deleting \(xy\) disconnected \(G-S\). Hence \(z\in S\) is necessary.

When \(S=\{z,p,q\}\), both residual pairs disappear with \(z\). The remaining support is exactly \((G-S)-xy\). It is disconnected precisely when \(xy\) is a bridge of the connected graph \(G-S\). ∎

Thus the separator activation test depends only on the saturated pair and the third triangle vertex, not on the sizes of the two unsaturated selected forms. It can be cached for all beta assignments on that geometric placement.

## Contraction and reflection before activation

A one-saturated insertion creates no immediately contractible old vertex. At \(x\) and \(y\), the lost saturated edge is replaced by the new spoke; a previously absent unsaturated residual pair can only increase support degree further. Vertex \(z\) gains the new spoke without losing an old edge, and all other old vertices are unchanged. Their support degrees are therefore at least four.

A zero-saturated placement is even more restricted. Its old support contains all of \(G\), so deleting \(v\) and three old vertices cannot disconnect it. Its three triangle vertices have support degree at least five, and all remaining support-degree-four vertices retain their equal spokes \(r\). Thus:

* There is no separator containing \(v\).
* No old vertex can be contracted.
* Every old four-star reflection is the identity.

For a one-saturated placement, a nonidentity old-vertex reflection can occur only at \(x\) or \(y\). For example, if \(x\) remains support degree four, then \(x\) originally had degree four and \(xz\) was already an edge. The equal-spoke hypothesis gives

\[
\beta_{xy}=r,\qquad
\beta_{xz}=u,\qquad
\beta_{yz}=r-u,\qquad 0<u<r.
\]

Its new spoke multiset is

\[
\{r,r,r+u,r-u\}.
\]

The neighborhood of \(x\) is then a four-separator containing \(v\): deleting the three old neighbors other than \(y\) leaves \(xy\) as the sole old edge at \(x\). Hence such a reflection already implies the separator criterion (1) under these particular hypotheses. Retaining the reflection test as a separate OR-condition is nevertheless safe and avoids silently applying this simplification to more general lower graphs.

## First-active-placement theorem

Consider finite symbolic paths using signed compensated twists, safe four-star reflections, positive-star contractions, and positive-star insertions, with at most one auxiliary vertex above \(G\). Keep all placements with at least two saturated edges, and retain only active placements among the one-saturated initial insertions.

**Proposition.** This pruning preserves reachability of every reduced-core endpoint outside the weighted isomorphism class of \(G\), provided the same continuation moves are allowed after a retained seed. It preserves the complete signed multiset of gamma argument forms, not merely its numerical value.

**Proof.** Start an excursion with an initially inactive zero- or one-saturated insertion. Before the first active placement, the new center \(v\) is the only contractible vertex. Contracting it simply returns to the initial weighted isomorphism class.

Every nonidentity move that keeps this inactive excursion alive is therefore a twist whose separator omits \(v\). This includes twists at old separators; they are not discarded. By the [star-profile relocation normal form](star-profile-relocation.md), contracting \(v\) descends each such twist to a signed twist of \(G\). The lower graph remains weighted-isomorphic to \(G\), and the selected beta multiset is only relocated and permuted. Saturation can change during this relocation: an initially zero- or one-saturated placement can become a retained placement. Every such twist has gamma multiplier one.

If the path produces a genuinely new reduced core, it cannot remain inactive until contracting \(v\). It must reach a first active placement. A zero-saturated placement cannot be active by the preceding section. Thus this first active placement is either an active one-saturated placement or a placement with at least two saturated edges.

Contracting \(v\) there gives a weighted copy of \(G\). Transport its triangle and selected beta forms through that weighted isomorphism, and insert the star directly on the initial \(G\). This is one of the retained seeds. It is isomorphic to the first active graph, so the rest of the original path can be copied.

The original inactive prefix had multiplier

\[
g_\beta=
\frac{\prod_{i<j}\Gamma(\beta_{ij})}
{\prod_i\Gamma(2r-\beta_{jl})},
\]

followed only by multiplier-one twists. The direct seed has the same beta multiset and hence the identical gamma counter. Copying the tail preserves the final counter exactly. Excursions that contract back to \(G\) before activation can simply be removed. ∎

All moves used here are reversible on their stated positive local-argument domains. A twist is undone by the reverse compensated twist, reflection exchanges its old and complementary spokes, and insertion is reversed by the positive contraction with reciprocal gamma factor. In particular, an inactive excursion ending by its unique possible contraction returns to \(G\) with exactly the inverse insertion counter. Reversing a path or examining the other initial core therefore does not reveal an omitted one-auxiliary escape. The same replacement preserves a Barnes-compatible endpoint condition, because neither the parameter labels nor the gamma counter changes.

The theorem is about reduced-core or endpoint reachability. Entire inactive graph families can disappear from the enumerated state list. It is not a claim that all weighted graph-orbit states remain represented. An inert ten-vertex graph can still be useful as the base of a second star insertion: two auxiliary vertices lie outside this replacement argument.

If a search imposes marked-center exposure rules, the weighted isomorphism must also transport the relevant role markers; unmarked canonicalization alone does not justify dropping them. If a new reduced core is reached, these pruning hypotheses must be established anew before applying the same rule there.

## Finite beta count

For the current full positive cone, selected beta forms have nonnegative integer triples summing coefficientwise to \((2,2,2)\), and no beta form is identically zero.

For each coefficient position there are six ordered ways to distribute 2 among three beta forms. Inclusion-exclusion gives

\[
6^3-3\cdot3^3+3=138
\]

ordered selections.

Under permutation of the three triangle edges, a transposition fixes selections of the form \((p,p,q)\) with \(2p+q=(2,2,2)\). Here \(p\) is a binary triple other than \((0,0,0)\) and \((1,1,1)\), giving six fixed selections. A three-cycle fixes none. Burnside's count is therefore

\[
\frac{138+3\cdot6}{6}=26
\]

unordered profiles.

Relocation preserves one of these profiles. Therefore enumerating all active one-saturated placements of all 138 ordered selections, together with all placements having at least two saturated edges, supplies every first-active seed needed by the proposition. No orbit computation is included in this note.
