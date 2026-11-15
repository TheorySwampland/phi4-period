# Direct one-saturated witness for a new lower state

Research date: 2026-11-15. The first of the 255 new ten-vertex states reported by alternating exposure has an explicit positive-star contraction to the initial \(K_{31,3}(a,b,c)\). Its inverse is a one-saturated insertion, giving a direct entry point into an insertion class omitted by the earlier two-saturated search. This is a local symbolic witness; no orbit search or review of earlier paths was performed.

## Identified state

Use the supplied index convention

\[
\text{base.state}
\ +\ \text{targeted.new\_state}
\ +\ \text{alternating.new\_state}.
\]

The base and targeted arrays together have 5,750 states. The witness is alternating lower-state index **13627**, or local index 7877 in the alternating array.

In that state, vertex 7 has neighbors \((3,6,11)\), with spoke forms

\[
(2r-b,\ 2b+c,\ r+a),\qquad r=a+b+c.
\]

Their contraction adds triangle forms \((b+c,2a+c,b)\). The contracted graph is weighted-isomorphic to the initial \(K_{31,3}\) under

\[
\begin{array}{c|rrrrrrrrr}
\text{contracted label}&1&2&3&5&6&8&9&10&11\\
\hline
\text{initial-core label}&6&1&4&9&2&8&5&10&7.
\end{array}
\]

The exact gamma potential becomes empty after this contraction.

## Inverse insertion on the initial core

On the initial \(K_{31,3}\), use the vertex set \(\{2,4,7\}\) and select

\[
\beta_{24}=b+c,\qquad
\beta_{27}=b,\qquad
\beta_{47}=2a+c.
\tag{1}
\]

These forms are positive and sum to \(2r\).

| Initial pair | Old exponent | Selected exponent | Residual exponent | Saturated |
| --- | --- | --- | --- | --- |
| \(24\) | \(r\) | \(b+c\) | \(a\) | No |
| \(27\) | \(b\) | \(b\) | \(0\) | Yes |
| \(47\) | \(0\) | \(2a+c\) | \(-2a-c\) | No |

Thus exactly one edge is saturated. The third pair was absent and becomes a numerator edge.

Insert a fresh center with label 3, which is absent from the initial core. Its spokes are

\[
\omega_{32}=2b+c,\qquad
\omega_{34}=2r-b,\qquad
\omega_{37}=r+a.
\tag{2}
\]

All lie strictly between zero and \(2r\) for \(a,b,c>0\). The [signed insertion theorem](signed-period-move.md) therefore gives

\[
\mathcal P(H)=
\frac{\Gamma(b)\Gamma(b+c)\Gamma(2a+c)}
{\Gamma(2b+c)\Gamma(r+a)\Gamma(2r-b)}
\mathcal P(K_{31,3}).
\tag{3}
\]

This is exactly the gamma profile reported for the new lower states. Extending the displayed contracted-graph isomorphism by \(7\mapsto3\) identifies state 13627 with the graph constructed in (1)–(2), edge by edge.

## Evidence and scope

The [compact witness](new-lower-insertion-witness.json) includes the source archive digests, the full weighted isomorphism, the contraction data, saturation tests, and the reconstructed graph. The [extraction script](new_lower_insertion.py) uses the signed canonicalizer and cancellation-safe contraction.

It examined **one new state and one positive contraction**, then stopped at the one-saturated witness. It checked the contracted weighted isomorphism, exact gamma cancellation, and exact reconstructed-edge equality. It did not inspect other new lower states or replay their source paths.

Consequently this proves an explicit one-saturated entry point, not that all 255 new lower states have direct contraction witnesses or that they form a single orbit under a chosen restricted move class. It gives a concise seed for further exploration without requiring the two-auxiliary history to reproduce this particular graph.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/new_lower_insertion.py
