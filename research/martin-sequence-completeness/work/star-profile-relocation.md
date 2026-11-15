# Star-profile relocation before the second exposure

Research date: 2026-11-15. This note gives a local normal form for the old-center-first branch of the marked two-stage twist search. It is a proposed derivation pending independent review, with no novelty claim. No new computation is used.

## Inserted profile

Write \(D=2k\). Let \(G\) be a signed, cut-convergent completed graph and let \(u\) be its marked old vertex. Insert a new center \(v\) on a triangle \(T\subset V(G)\), selecting positive forms

\[
\beta_{12}+\beta_{13}+\beta_{23}=k.
\]

Denote the inserted graph by \(H=I_v(T,\beta)G\). Its spokes are \(\alpha_i=k-\beta_{jl}\), and

\[
\mathcal P(H)=g_\beta\,\mathcal P(G),\qquad
g_\beta=\frac{\prod_{i<j}\Gamma(\beta_{ij})}{\prod_i\Gamma(\alpha_i)}.
\tag{1}
\]

The unordered multiset of the three selected \(\beta\) forms determines the unordered spoke multiset and the factor \(g_\beta\). It does not determine their placement.

Signed residual exponents are allowed, so the selected \(\beta\) values need not be bounded by the old triangle exponents. The [signed insertion theorem](signed-period-move.md) guarantees convergence for every such positive selection.

## Descent of the first exposure

**Proposition.** Apply a compensated twist \(S\) to \(H\) at a four-vertex separator \(B\) with \(u\in B\) and \(v\notin B\). Then:

1. The new center \(v\) remains a contractible three-star with the same spoke multiset.
2. Contracting \(v\) gives a compensated twist \(S'\) of the lower graph \(G\), possibly trivial or a global relabeling if one interior side disappears.
3. The first-exposure graph has the exact form

    \[
    S(H)=I_v(T',\beta')\,S'(G),
    \tag{2}
    \]

    where \(\beta'\) is a relocation and permutation of the same selected forms.

**Proof.** Realize the compensated twist by a balanced edge partition, allowing signed portions of separator edges. Since \(v\notin B\), it belongs to one interior side. The twist only relabels its boundary neighbors by the separator permutation; its interior neighbors and its three spoke exponents are unchanged. Distinct neighbors remain distinct, so \(v\) still has support degree three.

Contract \(v\) inside the same edge part. The added triangle preserves the contribution to every boundary degree, so that part remains balanced. Relabeling boundary endpoints before or after the contraction gives exactly the same triangle. Thus contraction commutes with the twist, yielding \(S'(G)\). Reinserting the preserved star reconstructs \(S(H)\), giving (2). The gamma factor is unchanged because the argument multisets are unchanged. ∎

The same statement applies to a block of twists whose separators all omit \(v\). It does not require the old marked vertex to remain contractible, nor that the two marked vertices be nonadjacent.

## Fixed gamma slice

Suppose the lower graph has potential \(F_G\), meaning

\[
\mathcal P(G)=F_G\,\mathcal P(G_{\mathrm{initial}}).
\]

The descended move \(S'\) is a twist, so its potential remains \(F_G\). The upper first-exposure graph consequently retains the potential \(g_\beta F_G\).

Thus relocation under new-center-omitting twists stays in the same gamma-potential slice of the known lower component. It does not range over arbitrary lower potentials merely because those graphs belong to the same larger component.

For the selected profile \(\{r,a,b+c\}\) in dimension \(D=4r\), with \(r=a+b+c\), the spoke profile is

\[
\{r,\ 2r-a,\ r+a\},
\]

and the common insertion factor simplifies to

\[
g_\beta=
\frac{\Gamma(a)\Gamma(b+c)}
{\Gamma(2r-a)\Gamma(r+a)}.
\tag{3}
\]

Equation (3) is independent of the placement and of which first exposure is chosen.

## Finite decorated family

Let \(\mathcal C_F\) be a finite lower-graph component slice with potential \(F\), and fix the positive profile \(\{\beta_1,\beta_2,\beta_3\}\). Every graph obtained before exposing \(v\) lies in the finite family described by:

* A lower weighted graph \(G'\in\mathcal C_F\).
* The image of the marked old vertex \(u\) in \(G'\).
* Three distinct vertices of \(G'\) carrying the inserted star's spoke forms.

For a base graph with \(n\) vertices, at most \(n\binom n3\,6\) such marked descriptions occur; repeated profile forms and graph automorphisms reduce this bound. The factor \(n\) keeps the old-center role. It can be omitted only when that role is irrelevant to the continuation rule.

One exact representation is to contract \(v\), then decorate the lower graph's vertices by the old-center marker and by the three spoke forms attached to \(v\). The decorations may overlap when \(u\) is a neighbor of \(v\). They recover the selected triangle, its \(\beta\) assignment, and the upper graph uniquely. Canonicalization of this decorated lower graph is therefore equivalent to canonicalization of the upper graph with both center roles retained.

In particular, an unmarked lower-graph isomorphism is insufficient for a search that distinguishes “expose the old center first” from “expose the new center second.” Its action on the old-center marker and the profile placement must be retained.

## Relocation and saturation

Every placement of the same positive profile on a fixed lower graph is itself a valid signed period graph. Two placements are period-equal because one can contract the first star and reinsert the second:

\[
I_v(T,\beta)G
\ \longrightarrow\ G\
\longrightarrow\ I_v(\widetilde T,\widetilde\beta)G,
\]

with factors \(g_\beta^{-1}\) and \(g_{\widetilde\beta}=g_\beta\). This is a legitimate expanded move class.

However, the finite ambient family of all placements need not coincide with the placements reachable by the prescribed first twist. Enumerating all placements would enlarge that first-exposure class, even though each additional insertion remains a valid period identity.

Nor is saturation preserved. After descending the twist, the new lower edge exponents may differ from the exponents at which the profile was originally inserted. The relocated profile can have two, one, or no saturated edges, and can leave negative residuals. Equation (2) is an unrestricted signed positive-star insertion normal form; it is not a claim that a two-saturated insertion stays two-saturated.

## What can be pruned

Immediately contracting the new center after an old-center-first exposure returns to the known lower gamma slice by (2). That particular branch cannot create a new lower graph outside the descended twist component.

Keeping the inserted star until a later separator contains \(v\) is different. Such a second exposure may change its support or spoke profile, so the contraction commutation no longer applies. Other contraction choices and insertion classes also require their own analysis; the [two-star local relations](two-star-local.md) describe some of those local alternatives.

The relocation normal form therefore explains and compresses the first stage of alternating exposure. It does not collapse the complete two-stage search or prove that the second exposure is redundant.
