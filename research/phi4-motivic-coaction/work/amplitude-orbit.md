# Finite canonical amplitude relation

Date: 2026-11-15. Status: exact finite graph calculation, interpreted through the recorded canonical completion, balanced twist and planar-amplitude duality arguments. The new geometric arguments await independent review. The resulting components are not asserted to exhaust all identities of periods.

## Amplitude duality lemma

Let $G$ and $G^\vee$ be planar dual graphs, both satisfying the primitive logarithmic and degree-four conditions. Spanning-tree complementation gives

\[
\Psi_G(\alpha)
=\left(\prod_e\alpha_e\right)\Psi_{G^\vee}(\alpha^{-1}).
\]

Both graphs have the same edge set and $N=2h$. Under reciprocal Cremona inversion,

\[
\frac{\Omega_G}{\Psi_G^2}
\longmapsto
(-1)^{N-1}\frac{\Omega_{G^\vee}}{\Psi_{G^\vee}^2}.
\]

The positive projective chain transforms with the same orientation sign. The map is a rational isomorphism on the coordinate torus. Since both amplitudes have compact pole-avoiding relative models, the common resolved-pair argument of [product-route.md](product-route.md) transports the global form and chain and proves

\[
I_G^{\mathfrak m}=I_{G^\vee}^{\mathfrak m}.
\]

This is a comparison of the two distinguished amplitudes. It does not require the stronger candidate identification of all graph-period spaces in [duality-route.md](duality-route.md), and is unaffected by the separately recorded three-edge banana full-motive discrepancy.

## Move list

The [script](amplitude_orbit.py) reads the existing complete graph census and the [three-vertex product splitting data](completion-reduction.json). For each completed graph it generates:

* Balanced four-port twists, using every four-vertex separator, every nonempty proper union of complementary components as the transformed piece, and every double transposition of the ports. Port-to-port edges remain in the unchanged piece. The two port-incidence equalities are checked, and the resulting graph must match an admissible completion in the census.
* Planar duals of each decompletion, using the planar embedding returned by NetworkX. A dual is retained only when it is a simple target graph with the required degree bound; its completion is matched to the census.

The [completion comparison](position-space-route.md), [balanced twist identity](twist-route.md), and amplitude duality lemma identify the canonical amplitudes at both ends of each retained relation. The planar-embedding routine selects one embedding per decompletion; this calculation does not enumerate all possible planar embeddings of graphs with separators.

Canonical graph6 labels are computed using nauty `labelg`, consistent with the original census. A source and target edge pair in [amplitude-orbit.json](amplitude-orbit.json) includes a concrete move certificate: either the four ports and transformed vertex set, or the vertex deleted before taking a planar dual. Connected components of this finite relation graph give the listed amplitude identifications.

## Result

Run from the repository root with nauty 2.9.3 available:

```sh
uv run --no-project --with networkx==3.7 python research/phi4-motivic-coaction/work/amplitude_orbit.py
```

The command completed successfully and gave:

| Loop | Completion class | Nontrivial recorded relation | Component of the relation graph | Component with no product representative |
| --- | ---: | ---: | ---: | ---: |
| 3 | 1 | 0 | 1 | 1 |
| 4 | 1 | 0 | 1 | 1 |
| 5 | 2 | 0 | 2 | 1 |
| 6 | 5 | 0 | 5 | 4 |
| 7 | 14 | 2 | 12 | 9 |
| 8 | 49 | 13 | 36 | 31 |

At seven loops the two recorded relations are one planar duality and one balanced twist. At eight loops the thirteen relations consist of one planar duality and twelve balanced twists. The eight-loop components have sizes one (24 components), two (11 components), and three (one component).

Five of the 36 eight-loop components contain a completion with a three-vertex product separator. Its recorded factorization expresses the amplitude of the entire component as a product of lower-loop canonical amplitudes. Thus the current canonical identities leave at most 31 additional non-product representatives at eight loops. This recovers, at the level of the recorded canonical comparisons, the finite candidate count used by the numerical period literature; no numerical equality was used to merge components.

The five six-loop completion classes remain separate under this move list. In particular, these operations do not supply the additive relation between $P_{6,4}$, $P_{6,3}$ and the product $P_3P_4$. That relation requires further input, as investigated in [six-loop-relation-route.md](six-loop-relation-route.md).

The completion of the explicit modular graph $G_8$ in [modular-framing.json](modular-framing.json) is a singleton with no product representative in this relation graph. This is only a limitation of the recorded finite transformations. It is not a proof of motivic independence, all-loop nonmembership, or failure of coaction closure.

## Scope

Each retained relation is an equality of canonical physical amplitudes under the recorded geometric proofs. The calculation compresses the finite set to which subsequent coaction calculations must be applied. It does not compute any new coaction, prove independence between different components, enumerate all possible period relations, or impose a loop bound on the full conjecture's conjugates.

If a coaction coefficient is absent from these representatives, amplitudes at higher loop order remain allowed. The original all-loop problem is unchanged.
