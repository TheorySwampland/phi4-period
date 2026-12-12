# Source and evidence

## Scope and provenance

The mathematical argument is contained in the papers. The version identifiers below distinguish the supplied sources. Access to those sources is unnecessary for reconstructing the proof.

| Record | Version and role |
| --- | --- |
| Theoretical Physics Research Atlas, problem 25, *Completeness of the Martin sequence for equality of φ⁴ periods* | Statement blob `0e0d2a50ac0a59a7bb475f70f9a31cb8a54d1cee`. The target there is an equivalence for ordinary real numbers. This paper treats the direction from sequences, strengthening its conclusion. |
| Theoretical Physics Research Atlas, problem 8, *Coaction closure of primitive φ⁴ motivic periods* | Statement blob `a6b01edc8c4007f8b44813342f75140e6f4dea80`. Its choice of the full realization category and the physical frames specifies the target used here. |
| Earlier analysis of ordinary periods | Revision `2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220`. The earlier `report.md` (lines 11–70 and 112–124), `recovery.md` and `sequence-rigidity.md` treat the positive Mellin family, tails and infinitely many coincidences. The paper uses the leading saddle estimate, proved in §2, and does not require the earlier full asymptotic expansion or Mellin interpolation. |
| Motivic argument originating in work on problem 8 | Revision `98f1a561cd4a6bd5b4601d048f1c333412d23ea3`. The main inputs were `martin.md`, `torus.md` and `comparison.md`. The toric model, fixed part and Kummer construction draw on `toric.md`, `variation.md` and `coefficient.md` at the same revision. The organizing problem for this paper is 25. |

On 12 December 2026 the two statement blobs matched the corresponding files at the Atlas snapshot `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The statements are access-controlled. The checks of the current files and targeted issue searches located no superseding change to the hypotheses used here. The ordinary statement was also compared with its formal specification, including the unordered tree partitions with labelled copies. A specification check supplies no proof of either implication.

The revised independent reading of the motivic notes addressed two earlier reservations concerning the torus functional and the endpoint. It was used as an editorial check. The table below identifies the relevant argument by section and equation number in either paper. It does not appeal to the authority of a review, a numerical experiment or a proof assistant.

## Mathematical dependency

| Location | Evidence and point to check |
| --- | --- |
| Theorem 1.1 and Lemma 2.1 | [Schnetz, §2](https://arxiv.org/pdf/0801.2856v2#page=10) relates primitive graphs to completions. The paper includes the cut proof, including the double edge at one loop and the empty two-loop case. |
| Lemmas 2.2–2.3 | [Brown, §§5–6, especially Theorem 6.7](https://arxiv.org/pdf/1512.06409v3#page=37) supplies the graph blow-up and avoidance of the closed simplex. The proof checks the full character lattice and compares pairs on a common refinement, with degree one on the interior. |
| Equations (1.2), (2.5) | [Brown, Definitions 7.2 and 9.1 and (9.2)](https://arxiv.org/pdf/1512.06409v3#page=50) identifies the canonical integrand. Only the moment with numerator 1 and exponent 1 is the physical form in this notation. |
| Equations (2.8)–(2.10) | [Panzer–Yeats, Corollary 5.20, (5.6)](https://arxiv.org/pdf/2304.05299v2#page=40) gives the factor $(r!)^{2h}/(2r)!$. The logarithmic growth rate $2h-2$ recovers the common loop number before comparing normalized coefficients. |
| Lemma 3.1 | [Brown, §§2–3 and 7](https://arxiv.org/pdf/1512.06410v3#page=39) gives the realization and matrix-coefficient setting. [Saito, Theorem 2 and Corollary 1](https://arxiv.org/pdf/1307.2140v5#page=1) supplies the operations on mixed Hodge modules. The Hodge argument uses local degree zero and the original global monodromy group. Rational de Rham descent uses all coefficients of the normalized Laurent row and [regular singular comparison](https://doi.org/10.1007/BFb0061194). |
| Theorem 2.4 and Lemmas 4.1–4.2 | The coefficient of $t^{-n-1}$ after shifting the resolvent is the negative of the indicated constant term. Only the group with largest minimum is retained. The local Morse disk tests the common nonzero tube multiplier. Odd dimension gives the sign that kills the horizontal term. |
| Lemma 5.1 | The two arrows in (5.3) are checked in both realizations. The quotient of the cones in (5.7) gives a zero restriction in (5.8). The base differential comes first in (5.9). The positive real chain gives both pullbacks in (5.14). [Reich, §§1–2](https://arxiv.org/pdf/1002.1686v4#page=5) explains the nearby-cycle and Jordan block formalism. |
| Section 6 | [Panzer–Yeats, Definition 3.11, Proposition 3.12 and Corollary 5.23](https://arxiv.org/abs/2304.05299v2) gives the combinatorial input for twists and duality. [Brown, Definition 9.6 and Conjecture 2](https://arxiv.org/pdf/1512.06409v3#page=53) asks for a stability statement beyond the result proved here. |

Two expository choices narrow what must be constructed. In §3 the limiting tensor functor is used on mixed Hodge structures, and the entire annihilator is descended over the rational function field. In §5 the inverse image of the image of global curve cohomology is taken inside the fixed graph realization. This proves the needed implication for a zero relation without defining a specialization operation on arbitrary numerical periods.

## Prior work and limits of the search

[Panzer–Yeats, §§1.3 and 1.5](https://arxiv.org/pdf/2304.05299v2#page=8) announced work with Brown on numerical recovery. Panzer’s [McGill abstract](https://www.math.mcgill.ca/bpym/events/2025AGCFI.html) describes a recovery method. His [Mainz slides, PDF page 35](https://indico.mitp.uni-mainz.de/event/413/contributions/5723/attachments/4051/5363/MAMP2025_Panzer.pdf#page=35) label recovery from a normalized sequence as a conjecture. The paper gives its own proof for the canonical frames. No announcement is used as a theorem. No claim of priority follows from the search.

Targeted public formalization checks were made against the following snapshots. These are comparisons of scope. No source from these projects is included.

* The [OpenAI mathematics catalogue](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md), its [formalization index](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml) and the [Anthropic project index](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) yielded no matching result in the inspected entries.
* The [first Symanzik polynomial in PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Combinatorics/Graph/Symanzik.lean#L265-L400) uses complementary spanning-tree monomials. The same library’s [motivic Euler-sum interface](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/MultipleZeta/MotivicDescent.lean#L594-L609) addresses a different algebra.
* The graph-hypersurface [definitions](https://github.com/gnostrich/sqier/blob/bc5dd3efaff77062cb40bd02d88e63d6a2852add/ChallengeKontsevich.lean#L47-L68) and [series and parallel identities](https://github.com/gnostrich/sqier/blob/bc5dd3efaff77062cb40bd02d88e63d6a2852add/SolutionKontsevich.lean#L24-L50) concern graph polynomials and point counts. They do not provide the comparison of the two frames.

The searches were selective. The paper presents a mathematical proof for independent review, without machine certification. No result from a low-weight calculation, a K3 example or an all-loop coaction theorem is required.
