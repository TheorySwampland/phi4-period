# Counterexample exploration

Research date: 2026-11-15. This note records a proved small-graph reduction and a finite numerical screen; it does not decide the full proposition.

## Domain reduction

**Proposition.** An admissible graph is either the doubled triangle on three vertices, or a simple 4-regular graph on at least five vertices satisfying the specified connectivity condition.

**Proof.** A self-loop at a vertex decreases the size of its singleton edge cut below four, contrary to 4-edge-connectivity. For distinct vertices $u,v$ joined by $a$ parallel edges, the cut around $\{u,v\}$ has size $8-2a$. If the graph has at least four vertices and $a\geq2$, this cut either has size below four, or has size four with at least two vertices on either side. Both are forbidden. Hence any admissible graph with at least four vertices is simple, which rules out four vertices. On three vertices, the degree equations force the three edge multiplicities to equal two. The doubled triangle satisfies the required condition. $\square$

The exceptional graph has

$$
P=\int_0^\infty\frac{dx}{(1+x)^2}=1,
\qquad M(G^{[r]})=1\quad(r\geq1).
$$

Thus arbitrary parallel-edge examples outside the exceptional graph cannot be used as counterexamples in this task.

## Exact small-graph result

**Proposition.** The specified equivalence holds for every pair of admissible graphs each having at most seven vertices.

This is a small-range consequence of established evaluations, not a claimed new general theorem. The complete list of isomorphism types is:

| Vertex count | Completed graph | Period | $M(G)$ |
| --- | --- | --- | --- |
| 3 | Doubled triangle | $1$ | $1$ |
| 5 | $K_5$ | $6\zeta(3)$ | $6$ |
| 6 | $K_6$ minus a perfect matching | $20\zeta(5)$ | $14$ |
| 7 | $\overline{C_7}$ | $\frac{441}{8}\zeta(7)$ | $34$ |
| 7 | $\overline{C_3\sqcup C_4}$ | $36\zeta(3)^2$ | $36$ |

**Completeness of the list.** The preceding domain reduction handles three and four vertices. A simple 4-regular graph on five vertices is complete. Its complement on six vertices is 1-regular, hence a perfect matching. Its complement on seven vertices is 2-regular, hence either $C_7$ or $C_3\sqcup C_4$. Each listed simple graph satisfies the connectivity hypothesis: for a nonempty proper vertex subset, replace it by its complement to arrange size at most three; a subset of size two or three has edge boundary at least six by simplicity and degree four. The singleton boundary has size four.

**Evaluation.** The three graphs in the rows with $M=6,14,34$ are the completed zigzags $C^n_{1,2}$ for $n=5,6,7$. For $n=7$, the complement of $C^7_{1,2}$ consists of step-three edges and is a seven-cycle. Their Martin values follow from the formula in the supplied Panzer–Yeats source, `thm:zigzag-min` / `eq:Martin(C12)` (lines 2534–2541):

$$
M(C^n_{1,2})=\frac{(3n-2)2^{n-3}-2(-1)^n}{9}.
$$

Their periods are established zigzag evaluations; see [Brown–Schnetz](https://arxiv.org/abs/1208.1890), or Theorem 1.1 of [Panzer–Schnetz](https://arxiv.org/abs/1603.04289v2). These three explicit values are also present in the downloaded ancillary data at labels `Period[3,1]`, `Period[4,1]`, and `Period[5,1]`.

For $\overline{C_3\sqcup C_4}$, the three vertices of the complementary triangle form an independent three-vertex cut. The other four vertices induce two disjoint edges, and each is adjacent to all three cut vertices. Completing either side by a triangle gives $K_5$. The established three-vertex-cut identities therefore give $P=(6\zeta(3))^2$ and $M=6^2$ (supplied Panzer–Yeats source, `prop:3vertex-cut`, and the period identity cited there).

**Strict period separation.** No unproved independence of zeta values is needed. The integral test gives

$$
1<\zeta(3)<1+\frac18+\frac1{27}+\int_3^\infty x^{-3}\,dx=\frac{263}{216},
\qquad 1<\zeta(5)<\frac54.
$$

Consequently,

$$
1<6\zeta(3)<\frac{263}{36}<20<20\zeta(5)<25<36<36\zeta(3)^2
<\frac{69169}{1296}<\frac{441}{8}<\frac{441}{8}\zeta(7).
$$

Every two nonisomorphic listed graphs have different periods and already different first Martin terms. Isomorphic graphs have equal periods and equal entire Martin sequences. This proves the proposition in the stated range. $\square$

## Product constraint

For a three-vertex-cut decomposition into completed factors $G_1,G_2$, edge duplication commutes with the completion operation, so the established product identity gives

$$
M(G^{[r]})=M(G_1^{[r]})M(G_2^{[r]}),\qquad
P(G)=P(G_1)P(G_2).
$$

Vertex count satisfies $n=n_1+n_2-3$. If $\ell=n-2$ is the loop number of a decompletion, then $\ell-1=(\ell_1-1)+(\ell_2-1)$. The doubled triangle has $\ell-1=0$, so its period-one factor cannot create an equality between different vertex counts by this operation.

Together with the raw-sequence growth argument developed in the main exploration, a period equality between different vertex counts would immediately refute the specified proposition. Product identities themselves do not provide such an equality: the grading $n-3$ is additive. A new multiplicative relation among period values could still be relevant, subject to realizing the factors by admissible three-vertex-cut gluings. Arbitrary pairs of factors need not admit such a gluing; the numerical screen below deliberately covers a larger candidate set.

## Numerical product screen

The version-locked primary ancillary file [Periods](https://arxiv.org/src/1603.04289v2/anc/Periods) from Panzer–Schnetz was downloaded to [source/periods-1603.04289v2.txt](source/periods-1603.04289v2.txt). It contains completed graph edge lists and known period expressions/numerical values. This is an additional reference source, not a replacement for the task input. Source byte count and SHA-256 are recorded in [period-product-screen.json](period-product-screen.json).

The reproducible command is:

```sh
uv run research/martin-sequence-completeness/work/screen_period_product.py
```

The [script](screen_period_product.py) reads the seven-field Maple record structure using bracket depth. It finds 10,119 graph records, of which 852 have numerical period values; these form 299 groups at 40 significant decimal digits. The result is:

* No numerical group contains graphs with different loop numbers.
* The 44,850 unordered products with repetition of the 299 representative values give no nontrivial collision at 40 significant digits. The period-one graph is included, so this also screens a single value against a product of two values.
* No ratio of two different representative values lies within $10^{-70}$ of the rational returned by bounded-denominator approximation with denominator at most $10^6$; 44,551 ratios were screened.

These are finite negative candidate screens using published numerical data. They do not prove period inequalities, exact equality classes, absence of relations outside the denominator bound, absence of higher-factor relations, or the full conjecture. The data is incomplete above seven loops and restricted to eleven loops. Exact identities implied by old graph moves are represented only once in the product screen.

## Identity boundary

The supplied five-twist paper proves new equalities of periods beyond its older graph moves, but does not prove a full Martin-sequence classification. The [2026-02-24 revision, v2](https://arxiv.org/html/2505.02578v2), states immediately after equation (23) that all its direct four-regular-to-four-regular five-twist identities through eleven loops are ordinary-twist consequences. Independent examples lead outside the four-regular class.

The displayed equations $P_{11,271}=P_{10,339}$ and $P_{11,1117}=P_{10,1121}$ persist in v2, despite the loop-preserving description and ordinary-twist statement. The downloaded graph records for the literal ten-loop labels have twelve vertices, whereas the two eleven-loop labels have thirteen. Thus the printed indices conflict with the claimed transformations. They cannot supply a proof of cross-loop equality; the likely intended eleven-loop indices are not silently substituted here.

The literature route also examined [Schnetz, arXiv:2602.21057v2](https://arxiv.org/html/2602.21057v2). The apparent new eleven-loop pairs in equation (50) are explained immediately afterward by ordinary-twist chains in that revision; the literature agent reported this correction before any unnecessary Martin computation was started.

The strongest unresolved counterexample routes remain an exact period equality crossing the vertex-count grading, an exact new multiplicative relation realizable by primitive graph products, or a period identity at higher loop number whose action on raw Martin sequences fails. None has been established here.

A precise obstruction to a naive local combinatorial five-twist proof is recorded separately in [five-twist.md](five-twist.md).
