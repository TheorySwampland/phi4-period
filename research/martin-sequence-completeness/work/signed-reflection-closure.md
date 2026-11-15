# Safe reflection closure of the signed period component

Research date: 2026-11-15. Adding every four-star reflection valid throughout the full positive parameter cone produces no new state from the completed 2,604-state signed two-saturated component. This strengthens that particular bounded exclusion. It does not exclude reflections valid only on a smaller chamber or other insertion classes.

## Period move

Set \(r=a+b+c\), \(D=4r\), and \(k=D/2=2r\). At a four-neighbor vertex with spoke exponents \(w_1,w_2,w_3,w_4\), require

\[
\sum_iw_i=2k,\qquad 0<w_i<k.
\]

For the partition \(12|34\), put \(\delta=k-w_1-w_2\). The reflected spokes are

\[
(k-w_2,\ k-w_1,\ k-w_4,\ k-w_3),
\]

and the background shifts are \(e_{12}\mapsto e_{12}-\delta\), \(e_{34}\mapsto e_{34}+\delta\). The background exponents may be negative. The period multiplier is

\[
F=\frac{\prod_i\Gamma(w_i)}{\prod_i\Gamma(k-w_i)}.
\]

For \(\delta>0\), this follows by inserting the positive selected triangle \((w_1,w_2,\delta)\), then contracting the old vertex. For \(\delta<0\), use the complementary pair \(34\). The common gamma arguments cancel, leaving \(F\). At \(\delta=0\), the graph operation is the identity. The [signed period move theorem](signed-period-move.md) supplies strict cut preservation at both stages. Hence the reflection is valid even when its intermediate realization has a signed residual background edge.

The search tests all three pair partitions. Both old and reflected spoke forms must be nonzero and coefficientwise nonnegative in \(a,b,c\), making them strictly positive throughout \(a,b,c>0\). Since each reflected spoke is \(k-w_i\) up to permutation, this is precisely the full-cone condition \(0<w_i<k\). No coefficientwise sign condition is imposed on the changed background edges.

## Calculation

The seed is the completed [signed two-saturated component](signed-star-period-two_saturated-10.json.gz) from the previous [signed-period search](signed-period-search.md). Its 2,604 graphs are already closed under signed compensated twists, the specified two-saturated insertions up to ten vertices, and positive-star contractions.

The [new script](signed_reflection_closure.py) scans only the new reflection operations on those old states. If any new state appears, it is queued for closure under signed twists, safe reflections, and cancellation-safe star contractions. It reuses the tagged signed canonicalizer and the signed contraction; it does not use the old positive-edge contraction helper.

| Quantity | Exact result |
| --- | --- |
| Seed states scanned | 2,604 |
| Nontrivial safe reflections generated | 5,336 |
| New weighted graphs | 0 |
| Conflicting gamma potentials | 0 |
| Remaining queue | 0 |
| Target hit | None |
| Runtime | 1.05 seconds |

Every reflected weighted graph is isomorphic, with identical parameter forms and gamma potential, to an existing seed state. The [result archive](signed-reflection-period.json.gz) records the source digest and exact counts. Therefore adding these full-cone reflections leaves the same 2,604-state component closed under the augmented move set.

In particular, the only nine-vertex state remains the initial \(K_{31,3}\); the fixed target \(K_{35,1}\) is absent. This compressed reflection can in principle replace a temporary extra star, but it does not change the reduced core in this component.

No star or cut-convergence audit of unchanged seed paths was repeated. The new reflection formula and the existing cut-preservation theorem justify its domain; runtime checks preserve the exact regular degree and gamma bookkeeping. No target certificate appeared.

## Remaining extension

A spoke with mixed coefficients can be positive on a smaller open parameter chamber even when it is not positive on the full cone. Such a reflection was not included in this calculation. Exact polygon feasibility, with the resulting chamber retained along the path, would provide a distinct next mechanism and could interact with the Barnes target reparameterization criterion.

The result is an analytic period calculation. It does not define Martin invariants for signed intermediate graphs, and it does not resolve the original \(31/35\) identity or the general completeness conjecture.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/signed_reflection_closure.py --limit 30000 --seconds 180
