# Explicit period route

Status: substantive conditional calculation; no proof or counterexample to the authoritative full realization-category proposition. Prepared 2026-11-15.

## Main finding

The first known mixed-weight primitive period, the eight-loop ladder $P_{8,16}$, does not supply an immediate obstruction to the full Tate action. Its weight-11 component can be isolated using rational combinations of the tabulated lower-loop MZV periods and products:

$$
A_{11}:=\operatorname{pr}_{11}P_{8,16}
=-\frac{3206384}{9207}P_{7,1}
+\frac{2704}{5}P_{7,2}
-\frac{20}{3}P_3P_{6,3}
-\frac{688}{45}P_3^2P_4.
$$

Consequently $B_{10}:=P_{8,16}-A_{11}$ is homogeneous of weight 10. These are equalities in the motivic MZV model used for the table in Panzer–Schnetz, subject to accepting its stated analytic evaluations as the chosen motivic MZV lifts. They are not established identities for Brown's canonical graph amplitudes. In particular, replacing a product by an actual primitive graph amplitude requires a motivic product identity if one wants a conclusion in the target $V$.

This calculation resolves a specific possible concern: the known eight-loop failure of loop-lowering is compatible with homogeneous splitting and with full mixed-Tate coaction closure in the tabulated model. It does not supply a general mechanism for arbitrary graph amplitudes.

## Source boundary

The authoritative target is [the problem statement](../input/08-phi4-motivic-coaction.md), interpreted through [the input record](../input/README.md). The local Panzer–Schnetz source is [coaction.tex](../input/arxiv-1603.04289v2/source/coaction.tex), version [1603.04289v2](https://arxiv.org/abs/1603.04289v2).

Relevant source locations are:

* `remark:hom`, lines 525–533: all periods the authors computed span a weight-homogeneous subspace, while global weight homogeneity remains an additional expectation. Reductive stability is explicitly distinguished from the unipotent calculation.
* `rem:period-conjecture`, lines 1219–1240: analytic evaluations have not generally been proved for canonical motivic graph lifts.
* `sec:falphabet` and the following derivation section, lines 798–914: standard MZV words, shuffle product, deconcatenation and first-letter derivations $\delta_m$.
* `tab:periods`, lines 1578–1679: infinitesimal coactions used below.
* `sec:c20`, lines 1384–1410: $P_{8,16}$ has weights 10 and 11; the weight-10 generator is absent at seven loops in the tabulated model.
* `sec:L10`, lines 1508–1528: the historical $Q_{12,5}$ candidate and the uncomputed ladder $L_{10}$.
* `sec:non-MPL`, lines 1531–1545: the non-mixed-Tate frontier and the limitation of these methods.

The online search in this route located the author's [HyperlogProcedures page](https://www.math.fau.de/oliver-schnetz/), advertising version 0.8 dated April 2, 2025 with a 280 MB reduced data package. It was not downloaded in this batch. The historical claim that $L_{10}$ was uncomputed is therefore attributed to the 2017 source, not asserted as a verified current fact.

## Derivation

Use MZV weights, half the Hodge-theoretic weights. In the standard motivic MZV $f$-alphabet, the simultaneous kernel of all first-letter derivations is $\mathbb Q[(\mathbb L^{\mathfrak m})^2]$. In odd weight it is zero. Therefore a weight-11 MZV is uniquely determined by all its $\delta_m$ values; no injectivity of the numerical period map is used at this step.

The table gives

$$
\begin{aligned}
\delta_3P_{8,16}&=\frac{3200}{49}P_5-40P_{6,3}+48P_3P_4,\\
\delta_5P_{8,16}&=-864P_4-256P_3^2,\\
\delta_7P_{8,16}&=2856P_3,\\
\delta_{11}P_{8,16}&=-\frac{3670083}{5}.
\end{aligned}
$$

All other first-letter derivatives vanish. The weight-11 part thus has derivatives $-40P_{6,3}+48P_3P_4$, $-256P_3^2$, $0$, $-3670083/5$ for $m=3,5,7,11$ respectively.

Write

$$
A_{11}=bP_{7,1}+cP_{7,2}+dP_3P_{6,3}+eP_3^2P_4.
$$

The relevant table entries and the shuffle derivation rule give the exact system

$$
\begin{aligned}
6d&=-40,\\
\frac7{12}c+\frac{63}{5}d+12e&=48,\\
-\frac5{18}c-30d+20e&=-256,\\
\frac{33759}{64}b-\frac{195379}{192}c&=-\frac{3670083}{5}.
\end{aligned}
$$

Its solution is precisely the four coefficients above. Since both sides are homogeneous of odd weight 11 and all derivatives agree, their difference is zero in the motivic MZV algebra. The source's statement that the ladder has only weights 10 and 11 then gives $B_{10}$.

The remaining derivatives are especially simple:

$$
\delta_3 B_{10}=\frac{3200}{49}P_5,
\qquad
\delta_5 B_{10}=-864P_4,
\qquad
\delta_7 B_{10}=2856P_3.
$$

The rational reconstruction and its cancellation in the $P_{8,17}$ row are implemented in [period-weight-split.py](period-weight-split.py). Run `uv run python research/phi4-motivic-coaction/work/period-weight-split.py`. Its output is retained in [period-weight-split.json](period-weight-split.json). This is an exact rational computation, not numerical evidence about unknown periods.

## Loop-lowering obstruction isolated

Substitution in the table's $P_{8,17}$ row gives

$$
\delta_3P_{8,17}
=-\frac1{16}B_{10}
-\frac{21}{20}P_4^2
+\frac{758}{441}P_3P_5.
$$

The weight-11 terms cancel exactly. Thus the coaction requires a new weight-10 direction supplied by an eight-loop amplitude; it does not require a nonhomogeneous mixture on the motivic factor.

One can check directly that $B_{10}$ is not in $\operatorname{span}\{P_3P_5,P_4^2\}$ in this model. If $B_{10}=aP_3P_5+bP_4^2$, the $\delta_3$ equation forces $a=1600/147$, whereas $\delta_7$ would then yield $600P_3$ instead of $2856P_3$. This proves independence without evaluating the possible pure Tate term in $B_{10}$.

## A finite full mixed-Tate certificate

In the tabulated motivic MZV model, consider the following 16-dimensional space $S$:

| Weight | Spanning element |
| --- | --- |
| 0 | $1$ |
| 3 | $P_3$ |
| 5 | $P_4$ |
| 6 | $P_3^2$ |
| 7 | $P_5$ |
| 8 | $P_{6,3},\ P_3P_4$ |
| 9 | $P_{6,1},\ P_3^3$ |
| 10 | $B_{10},\ P_3P_5,\ P_4^2$ |
| 11 | $P_{7,1},\ P_{7,2},\ P_3P_{6,3},\ P_3^2P_4$ |

All entries are homogeneous. The displayed derivative formulas, the table's formulas for $P_3,P_4,P_5,P_{6,1},P_{6,3},P_{7,1},P_{7,2}$, and the product rule show $\delta_m S\subseteq S$ for every odd $m\geq3$. Every coefficient of the deconcatenation coaction is an iteration of these first-letter maps, so $S$ is stable under the unipotent coaction. Homogeneity supplies stability under $\mathbb G_m$. Hence $S$ is a subcomodule for the full mixed-Tate-over-$\mathbb Z$ action, including the Tate grading.

Its asserted dimension can also be read from the derivatives. At weight 8 the derivative vectors of $P_{6,3}$ and $P_3P_4$ are independent. At weight 9, $\delta_9$ separates $P_{6,1}$ from $P_3^3$. The weight-10 independence was shown above. At weight 11, the coefficient of $P_{6,3}$ in $\delta_3$ separates $P_3P_{6,3}$; the remaining $P_{7,2}$ and $P_3^2P_4$ derivative matrix has determinant $15$; finally $\delta_{11}P_{7,1}=33759/64\ne0$. Different weights are independent by the motivic weight grading.

This certificate is stronger than unipotent-only closure for this finite MZV model, but does not prove that $S$ is contained in the target canonical amplitude span. The required transfer conditions are:

* Prove the tabulated lift equals the canonical framed graph amplitude for each graph used. The $P_3$ and $P_4$ cases are supplied by the finite [tetrahedron](tetrahedron-route.md) and [wheel](wheel-four-route.md) certificates, awaiting review. Their monomials transfer eight of the displayed directions; the other required generator evaluations remain open here.
* Represent each product by canonical primitive amplitudes. This step has subsequently been supplied for explicit selected graph representatives by [the canonical two-sum identity](product-route.md) and [its marked-family application](marked-product-route.md), including $P_3P_{6,3}$. It does not remove the preceding canonical MZV-evaluation requirement.
* Preserve the full realization action in the transfer. In the MZV sector this is the mixed-Tate action just described. Cyclotomic periods may additionally require Artin descent data, so the $P_{7,11}$ formula has deliberately not been appended to this full-action certificate.

No statement is made that these 16 elements exhaust the canonical weight-$\leq11$ space, or that every period of any fixed loop order has a canonical MZV lift.

## Next direction

The subsequent product route has supplied a canonical two-sum identity and has covered every product type in this finite certificate for chosen graph representatives. The next mixed-Tate target is therefore a canonical motivic evaluation of those representatives, rather than an additional analytic product identity. A separate target is to compute the orbit of a non-mixed-Tate canonical graph framing such as the eight-loop modular example and compare its same-weight conjugates with available canonical amplitudes. A failure of membership in a finite computed list would be insufficient: the proposition permits amplitudes at every loop order, so a counterexample needs an all-loop nonmembership invariant or theorem.
