# Pause checkpoint

Date: 2026-11-15. Owner ended this batch at its compute budget and requested persistence, commit, push, goal pause, and confirmation that no subagent remains running. This is a deliberate pause, not a research blocker or a completed goal.

On resumption, read [ENTRY.md](../ENTRY.md) in full, then [STATUS.md](../STATUS.md), this checkpoint, and the relevant proof note. Do not read `AGENTS2.md`, modify `AGENTS.md`, or touch another research unit's changes. No further exploration is authorized until Owner resumes the goal.

## Full objective

Determine the authoritative full realization-category coaction conjecture for the rational span of canonical primitive φ⁴ amplitudes. The conjecture is unresolved. None of the finite word calculations, product families, or normalized systems replaces that objective.

The previously established stable algebra remains \(\mathbb Q[\zeta^{\mathfrak m}(3),\zeta^{\mathfrak m}(5)]\subseteq V\), and the canonical amplitude span through four loops remains covered. This checkpoint does not enlarge that stable algebra by assuming the pending zigzag specialization or six-loop graph evaluations.

## Completed work in this batch

* **Finite append chains.** [zigzag-iterated-append.md](zigzag-iterated-append.md) assembles actual fixed-target finite-chain transport, including the new canonical graphical family \(f_{201}\). [zigzag-kernel-chain.md](zigzag-kernel-chain.md) carries the original base cylinder through the entire retained Dirichlet chain. [zigzag-moving-green.md](zigzag-moving-green.md) contracts the moving central circle as an actual relative face and includes the mixed-moment weight \(\Omega_L\). [zigzag-double-infinity.md](zigzag-double-infinity.md) supplies the simultaneous-infinity invariant. The two new symbolic certificates have 21 passed checks. The [assembly input](zigzag-assembly-input.md) matches the formal coefficient families and all needed prefixes.
* **Complete six-loop word evaluation.** [six-loop-square-bulk.md](six-loop-square-bulk.md), with [six-loop-word-relation.json](six-loop-word-relation.json), proves \(M_{\rm word}+16L_{\rm word}=1440\zeta(3)\zeta(5)\). The fourth moment was independently integrated. The moving-letter recursion retains its collision constant, and rational double-pole reduction retains finite endpoint jets. The 335-term square integral becomes 58 admissible MZV words; the 133-term fourth moment becomes 38. All expected divergent outer terms cancel literally, with retained word witnesses. No expected coefficients or numerical fitting were inputs.
* **Moment comparison.** [six-loop-moment-comparison.md](six-loop-moment-comparison.md) records the canonical angular normalization, actual weighted base homotopy, fourth-moment transport, and external-factor transport for the mixed moment. Its ten new algebraic checks passed. The mixed ladder's final composition is explicitly left open.
* **Contour progress.** [six-loop-contour-realization.md](six-loop-contour-realization.md) records an exact local relative Kummer gauge and the canonical circle coefficient. [six-loop-contour-corner.md](six-loop-contour-corner.md) gives exact positive normal factors for the subtracted corner, endpoint, and cutoff-coordinate difference; nine checks passed. The gauge's nonzero angular-cut transition and artificial origin-face slot are retained, not discarded.
* **Arbitrary marked products.** [triangle-product-route.md](triangle-product-route.md) proves canonical completed triangle gluing from the existing completion and two-sum comparisons. It preserves two edge-disjoint triangle marks and establishes \(\mathcal A_Z[J]\subseteq V\) for arbitrary powers of the canonical \(P_{6,3}\) amplitude \(J\). The source graph has triangles \(123,124,578,678\); choose \(123,578\). The explicit \(J^3\) graph has 18 completed vertices and loop order 16. Its 131,053 nontrivial unordered cuts all have size at least six. This removes the previous fixed-decompletion two-copy limitation without assuming any evaluation of \(J\).
* **Modular relative incidence.** [modular-endpoint-incidence.md](modular-endpoint-incidence.md) gives total square forms with their nonzero homotopy traces, the p-sector lift, and the two-by-three Euler-cut incidence. A normalized Kummer row on an explicit joint core face is nonzero; multiplying by the full graph prefactor proves zero physical boundary contribution on that open face, including the homotopy. [modular-seventh-endpoint.md](modular-seventh-endpoint.md) factors the 34 endpoint coefficients into 25 seventh-variable affine factors plus three parameter-only factors; the normalization contributes an additional mixed-sign factor. It is endpoint algebra, not a seventh-edge framing theorem.
* **Henneberg seam.** [henneberg-seam-route.md](henneberg-seam-route.md) supplies an explicit cap, its nonzero extra-boundary class, the zero-area normalized seam, and the moving \(\operatorname{Sym}^2K_\rho\) realization. The selected cap frame is \(\mathbb L^{\mathfrak m}\log^{\mathfrak m}\rho\); the grouped total cap pairing is retained in an enlarged relative pair. Six checks passed. Descent through its extra fiber boundary remains open.
* **Low-weight face maps.** [rose-incidence-route.md](rose-incidence-route.md) gives the higher \(\mathbb Q(-2)\) exterior-lattice incidence rule. The rose-four matrix has size \(3\times14\), rank three; the rose-five complex has dimensions \(150\to90\to6\), ranks \(84,6\), and zero composition. [series-endpoint-route.md](series-endpoint-route.md) proves the abstract derived interval comparison with endpoint, vertical, and collision-face maps. [series-bundle-route.md](series-bundle-route.md) separately records the proposed general graph geometry as a candidate; its global projection/flag lemma and inverse still require scrutiny.

All new geometric arguments retain their exploratory, awaiting-review status. Existing unchanged certificates were not re-reviewed or rerun merely to fill this batch.

## Exact word values and their boundary

The completed word calculation gives

\[
\begin{aligned}
M_{\rm word}&=-\frac{6912}{5}\zeta(5,3)+\frac{16704}{5}\zeta(8)-2592\zeta(3)\zeta(5),\\
L_{\rm word}&=\frac{432}{5}\zeta(5,3)-\frac{1044}{5}\zeta(8)+252\zeta(3)\zeta(5).
\end{aligned}
\]

These have finite iterated-integral/MZV witnesses. Their equality with the canonical graph amplitudes is not asserted at this pause. The required missing work is geometric, not another numerical or symbolic fit.

The candidate full six-loop canonical signed relation remains

\[
I_{6,4}^{\mathfrak m}+16I_{6,3}^{\mathfrak m}
=12I_{K_4}^{\mathfrak m}I_{W_4}^{\mathfrak m}.
\]

The actual graph-to-moment identities and contact product are already available. The new fourth-moment graph-to-word comparison is recorded. The mixed moment still needs the final composition of its weighted moving Green diagram with the external factor comparisons. Both word moments also need the complete global contour realization map, including its gauge transition. These requirements must not be inferred from the now proved word equality.

## Open gap

1. **Zigzag amplitude specialization.** [zigzag-specialization-assembly.md](zigzag-specialization-assembly.md) identifies the exact remaining requirement: one specified family diagram over \(Z=it,S=-it\), carrying all common resolutions, Betti coefficient gluing, homotopies, and the divided numerator \(g/(Z-S)\) with its first normal jet. The coefficient formula and fixed-target chain induction are available. The canonical all-loop amplitude formula is still unclaimed.
2. **Six-loop realization assembly.** Compose the mixed ladder's weighted Green cochain with the moment diagram and finish global contour gauge/cut gluing. The local cubic-log gauge is not globally single-valued; its nonzero jump is required boundary data. The artificial \(x=0\) face introduced by changing cutoff coordinates also has to cancel through the explicit transition.
3. **Modular endpoint and core degeneration.** The 27-state sixth-edge connection and finite-path framing remain established. The new local total maps and open coupled-face calculation do not resolve all higher-codimension forest-block degenerations or the independent normalized word endpoint. Do not delete the inherited graph boundary. Seventh-edge endpoint factorization alone is not closure under full parameter variation. Five ordered reductions still separate the sixth system from \(D_{11}\).
4. **Henneberg descent.** The cap lives in an enlarged pair. Its extra fiber-boundary connecting class must be canceled by the global graph incidence before it can describe a physical coaction coefficient. Neither the half-torus period nor the moving Kummer matrix is a new generator of \(V\) by itself.
5. **All-graph low weight.** The rose incidence rule and abstract series endpoint theorem must still be inserted into an incidence-compatible localization kernel for arbitrary graph skeletons. The candidate graph-bundle theorem is not an accepted substitute for that construction.

## Most promising continuation

First finish the two finite geometric assemblies closest to completion: the six-loop moment/contour map, using the already completed word certificates, and the zigzag family specialization, using the recorded chain induction and first-jet coefficients. Do not recompute the completed HPL/MZV integrations without a specific defect.

If a canonical six-loop evaluation is established, the completed triangle product permits arbitrary powers of that amplitude. The known motivic MZV derivations can then be transferred with their full Tate grading; they must not be transferred before the canonical lift is proved. Likewise, an all-loop zigzag specialization would enlarge the stable family, but is not assumed here.

For the non-Tate route, retain the actual framed endpoint while treating the remaining normalized-core divisors, then carry the grouped connection and its initial periods through the seventh variable. The incidence and cap calculations are explicit benchmarks for those boundary maps.

## Operational state

The prior batch is commit `61b68b0`; the commit containing this checkpoint records the current batch. Other research-unit modifications are independent and must remain untouched.

Every delegated branch has been told to stop. Branches reported all computations terminal and children completed; the final live-agent check is performed after the goal pause. There is no research job to restart from a stale handle. The only possible temporary handle during wrap-up is the ordinary git synchronization command, which is polled to completion before finishing.

The goal is paused at Owner's explicit request after commit and push. Its objective remains the full coaction conjecture; it is neither completed nor marked blocked.
