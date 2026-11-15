# Literature reconnaissance

Research date: 2026-11-15. Scope: primary public sources relevant to the full equivalence in the [fixed problem](../input/25-martin-sequence-completeness.md). This search did not locate a public general proof or counterexample. That is a search result, not a proof that none exists.

## Status

The strongest defensible baseline remains the supplied one: full equivalence is conjectural, and period recovery has been announced but no general argument was found in the consulted public material. The search did find two relevant 2026 developments absent from the pinned input bibliography. Neither settles the problem.

| Source | Evidence and consequence |
| --- | --- |
| [Panzer–Yeats, arXiv:2304.05299v2](https://arxiv.org/abs/2304.05299v2), 2024-08-19; local source lines 456–478 | Conjecture 1.10 is the full equivalence. The introduction announces future Brown work, while the conclusion explicitly identifies period recovery as work in progress. These statements do not supply its proof. |
| [Panzer, MPI visit report](https://archive.mpim-bonn.mpg.de/5118/1/Panzer%2C%20Erik_finrep.pdf), dated 2024-09-02 | Describes study with Brown of extracting the integral from a recurrence and a ratio of two solutions. No universal construction or proof is included. |
| [Panzer, McGill workshop abstract](https://www.math.mcgill.ca/bpym/events/2025AGCFI.html), 2025-08-18 | Announces determination by the sequence and an Apéry-limit route, while identifying the Brown collaboration as ongoing work. An abstract is insufficient to close the proof gap. |
| [Panzer, Mainz slides](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf), 2025-09-26 | PDF p.35 labels recovery and the Apéry-limit formulation as separate conjectures. Backup p.40–43 presents a useful resolvent/Mellin connection described below. |
| [Schnetz, five-twist v2](https://arxiv.org/html/2505.02578v2), 2026-02-24 | The input preserves v1; v2 still describes recovery as demonstrated in examples. Its Section 5 still lists the exceptional eight-loop equalities as conjectural. Immediately after equation (23), v2 states that all direct five-twist identities inside the four-regular class through eleven loops are ordinary-twist consequences. Independent examples lead outside that class. |
| [Schnetz, self-duality v2](https://arxiv.org/html/2602.21057v2), 2026-04-27; [JHEP publication](https://doi.org/10.1007/JHEP06%282026%29127), 2026-06-11 | Gives another graph transformation and three explicit eleven-loop period equalities. Crucially, the paragraph immediately after equation (50) shows each follows from a chain of ordinary twists. The transformation therefore yields no additional equality inside the primitive four-regular class through eleven loops. |
| [Sato, Durham abstract](https://www.maths.dur.ac.uk/seminars/pastseminars.html), 2026-08-20; [Tasaka, Hirosaki abstract](https://www.st.hirosaki-u.ac.jp/~mathsci/mathphys/danwakai.html), 2026-07-13 | Joint Sato–Tasaka work studies a multivariable extension for the complete graph $K_5$, with interpolation special values and Apéry limits. The abstracts concern this example family, and supply no general completeness claim. No associated public preprint was located. |

## Normalization

For a four-regular graph with $V$ vertices, write $m=2V-4$ for the number of edges in a decompletion, and

$$
D_r=[x_1^r\cdots x_m^r]\Psi^{2r}.
$$

The local Panzer–Yeats source, Corollary 5.20, lines 1604–1609, gives

$$
M(G^{[r]})=\frac{(r!)^{2V-4}}{(2r)!}D_r,
\qquad
A_r=\frac{M(G^{[r]})}{(r!)^{2V-6}}
=\frac{D_r}{\binom{2r}{r}}.
$$

Here the equality of Kirchhoff and dual-Kirchhoff diagonal coefficients uses the self-complementary exponent pattern for degree four, as explained in the same source at lines 1274–1278. The $A_r$ used in the talks are therefore not the raw sequence specified in the problem. Any argument comparing different graph sizes must retain this dependence on $V$.

## Analytic lead

The Mainz backup slides consider

$$
I_G(s)=\left.\int_{\mathbb R_{>0}^{m-1}}\frac{\prod_{e\ne e_0}x_e^{s-1}\,dx_e}{\Psi_G^{2s}}\right|_{x_{e_0}=1},
\qquad I_G(1)=P(G).
$$

For the rational differential form with denominator $\prod_e x_e-t\Psi_G^2$, integration over a torus gives the diagonal generating series near $t=0$, while integration over the positive orthant gives a series of $I_G(s)t^{-s}$ near infinity. The slides assert a relationship between recurrences of the two sequences, but do not supply cycle identification or solution selection. Consequently, merely identifying a differential equation does not yet identify the physical period. This is an actionable research gap rather than a recovered theorem. The recovery branch has been alerted to it.

## Further direction

* For a counterexample search, the 2026 self-duality equation (50) is redundant: Martin equality already follows from the stated twist chains. Its transformations through graphs outside the four-regular class, or above eleven loops, remain potential new tests.
* The same redundancy applies to the direct four-regular five-twist pairs through eleven loops, by v2 immediately after equation (23). Two apparent cross-loop labels in that display persist from v1 and conflict with its ordinary-twist description; the literal graph records have different vertex counts. They cannot be used as proved cross-loop counterexamples. See [the counterexample note](counterexample.md).
* The unresolved pairs $P_{8,30},P_{8,36}$ and $P_{8,31},P_{8,35}$ remain useful cases for proving all-index sequence identities; known finite prefixes do not provide such proofs.
* The recent Sato–Tasaka work may offer interpolation mechanisms beyond the single-variable $K_5$ example, but the accessible abstracts do not expose those mechanisms.

## Search boundary

The [updated-reference note](reference-update.md) records HyperlogProcedures v0.8 and the later primary review [Graphical Functions by Examples, arXiv:2604.25739v2](https://arxiv.org/html/2604.25739v2). Section 8.7 of that review still treats the exceptional eight-loop pairs as conjectural. The package adds 368 symbolic graph evaluations relative to the older ancillary table, while retaining Monte Carlo values separately for unevaluated graphs. Those additions support the expanded formal product calculation, not a general resolution.

The later targeted [magic-identity exploration](magic-identity.md) examined [He, Jiang, Liu and Zhang, arXiv:2502.08871v2](https://arxiv.org/html/2502.08871v2). Its new four-dimensional identities motivate a possible counterexample route because they need not follow solely from dimension-uniform turning symmetries. The explicit low-loop closures investigated here retain numerator-weighted graphs or give the same admissible zigzag on both positive sides, so they do not refute the stated proposition.

Queries combined the exact phrase “Martin sequence” with Feynman, Brown, Panzer, recovery, proof, Apéry, 2026, and five-twist; further searches followed self-duality and the Sato–Tasaka title. Primary source pages, both Schnetz revisions, Panzer's personal/institutional pages, workshop abstracts, and the Mainz slides were inspected. Secondary summaries were used only as discovery aids. No email or other contact was sent to researchers. The pinned input was left unchanged.
