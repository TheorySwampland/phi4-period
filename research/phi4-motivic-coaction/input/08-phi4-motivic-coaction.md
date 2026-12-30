# 8. Coaction closure of primitive φ⁴ motivic periods (full realization version)

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/hep-th-open-problems-significance-2026-09-28.md#problem-8) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/full-current-significance-review-2026-10-08.md#problem-8).

Stable problem ID: 8. Reviewed 2026-09-29. **Well-posedness: Repaired. Precision: A. Open status: Supported open.**

**Specified proposition.** Use Brown's realization-category version of the coaction conjecture: let G range over finite connected massless graphs of type (0,0), with nonempty edge set and vertex degrees at most four, allowing parallel edges, such that \(|E_G|=2h_G\) and \(|E_\gamma|>2h_\gamma\) for every nonempty proper edge subgraph \(\gamma\), where h is the first Betti number. Let \(I_G^{\mathfrak m}\) be Brown's canonical framed relative-cohomology amplitude in the category \(\mathcal H\), with the simplex Betti class and the de Rham class of \(\Omega_G/\Psi_G^2\), as in Definitions 7.2 and 9.1 and equation (9.2). Set \(V=\operatorname{span}_{\mathbb Q}\{I_G^{\mathfrak m}\}\). Prove that V is stable under Brown's constant cosmic Galois group \(C_{0,0}\), defined in §7.3, equation (7.4), as asserted for this amplitude span in Definition 9.6 and Conjecture 2, equivalently \(\Delta_LV\subseteq\mathcal O(C_{0,0})\otimes_{\mathbb Q}V\), where \(\Delta_L\) is the tensor-flipped version of Brown's right coaction.

**Precision A.** The version is now explicit. Brown's category, framed graph periods, acting group and coaction specify the objects and equality relation without assuming injectivity of the numerical period map. V is the Q-linear span, not its generated algebra; the unit already comes from the one-loop two-parallel-edge graph. This is the full realization-category conjecture, and no equivalence with only the Tate-normalized f-alphabet checks is assumed.

**Scope: original conjecture; selected full realization version.** Brown’s realization-category conjecture, with its canonical amplitude span and constant cosmic Galois action, is the version assessed here. Equivalence with Tate-normalized computational variants is not assumed.

**Existing baseline.** As of **2026-10-08**, Brown's construction supplies a larger coaction-stable space with arbitrary relative de Rham classes; closure of the smaller distinguished physical-amplitude span remains the exact gap. Panzer–Schnetz's computations are evidence, with canonical motivic-lift qualifications. Schnetz's related φ³ calculation continues to discuss conjectural coaction structure rather than proving this φ⁴ statement. No exact general resolution was located in the fresh search. [Brown, §§7.2–7.3 and 9.5, Definition 9.6 and Conjecture 2](https://arxiv.org/pdf/1512.06409); [Panzer–Schnetz, Conjecture 1.3 and Remark 4.1](https://arxiv.org/html/1603.04289v2); [Schnetz, §1](https://arxiv.org/html/2505.15485v2).

**Pure theoretical physics: Tier 2, lower.** Establishes arithmetic restrictions selected by this QFT graph class, beyond coaction closure of the already constructed enlarged space. The physically distinguished span carries substantive structural information; closure alone is not an integral-evaluation algorithm.

**Mathematics: Tier 2, upper.** Proves motivic Galois stability for the canonical physical amplitudes of an entire graph class, including the full realization setting beyond the mixed-Tate sector. Stability of a larger graph-period space does not already provide this result.

**Cross-field contribution.** Connects the choice of theory underlying Feynman integrals with period arithmetic.

**Limits.** Does not cover all external-momentum functions or QFTs. It does not require the coaction to lower φ⁴ loop order; that stronger claim faces an obstruction.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 lower–upper, medium.

## Well-posedness and open-status check

**Original audit: REPAIRABLE. Grade after audit: A. Status checked: supported-open, 2026-09-29.**

“Standard motivic periods” should not leave the lift or the acting group implicit in a standalone dossier. The replacement explicitly selects Brown’s realization-category formulation. This is an identified original conjecture, not an invented axiom system: Definition 9.6 specifies the distinguished-amplitude span and Conjecture 2 states its stability. It covers graph objects beyond the mixed-Tate sector. This choice must remain visible because the normalization used in explicit polylogarithmic calculations does not automatically specify the same full group action.

The graph restrictions exclude subdivergences and make the displayed projective integrals convergent. The selected motivic element uses both a distinguished integrand and the positive-simplex integration class. The vector space contains finite rational linear combinations of these elements. It is not defined as an algebra or as the smallest already-stable comodule; either replacement would change the question. The one-loop double-edge graph supplies the unit. The coaction is written with the de Rham factor on the left by explicitly flipping Brown’s convention. These choices make a proof or counterexample recognizable without any transcendence conjecture. [Brown, v3, 1 February 2017, Definitions 7.2/9.1/9.6, equations (7.2)/(7.4)/(9.2), Conjecture 2](https://arxiv.org/pdf/1512.06409).

There are three important false shortcuts. First, Panzer–Schnetz’s computational conventions remove the Tate factor; the dossier must not identify those calculations with a full coaction without explanation. Second, an evaluated integral identity need not already be a proved identity of its canonical motivic lifts; Remark 4.1 records this distinction. Third, multiplicative closure is separately questioned, and the stronger demand that the nontrivial coaction always lower loop order while remaining inside φ⁴ is excluded by their eight-loop data. None of these qualifications makes the fixed conjecture ill-posed. [Panzer–Schnetz, v2, 18 May 2017, §§1.2–1.3, 2.4, Remark 4.1 and Question 5.4](https://arxiv.org/pdf/1603.04289).

The established larger-space coaction allows arbitrary relative de Rham classes of graph objects, including classes not represented by one global integrand. Its stability does not prove that every resulting conjugate lies in the smaller distinguished-amplitude span. This is the exact unresolved gap.

Fresh searches for a proof or counterexample through **29 September 2026** located neither. Schnetz’s **20 June 2025** revision still discusses coaction conjectures and checks related φ³ data, supporting continued open status without settling this φ⁴ assertion. [§1](https://arxiv.org/html/2505.15485v2). The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/c239c9dc470205da00724fa3d3b5600855714993/research/records/full-current-significance-review-2026-10-08.md#problem-8). An affirmative result constrains the arithmetic content of one graph class, but does not evaluate all integrals, prove algebra closure, or establish a Galois symmetry for arbitrary QFT observables.
