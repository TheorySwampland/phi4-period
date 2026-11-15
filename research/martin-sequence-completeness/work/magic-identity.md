# Four dimensional magic identity and graph admissibility

Research date: 2026-11-15. The targeted new source is He–Jiang–Liu–Zhang, [arXiv:2502.08871v2](https://arxiv.org/abs/2502.08871v2), published as [Phys. Rev. D 112, 076012](https://doi.org/10.1103/gmp7-r9dz). Its first new identity supplies an exact obstruction to the proposed counterexample route: direct period closure leaves a numerator-weighted graph on one side, and the positive unweighted terms on the other side are copies of the same zigzag.

## Source distinction

The new four-loop relation is the five-term identity (58), with \(\mathcal I^{d2}=\mathcal I_5^{(4)}\), \(\mathcal I^{f2}=\mathcal I_6^{(4)}\), and \(\mathcal I^f=\mathcal I_2^{(4)}\) in (59). It is not a two-term equality. The later equalities \(\mathcal I_2^{(5)}=\mathcal I_4^{(5)}\) and \(\mathcal I_{12}^{(5)}=\mathcal I_{18}^{(5)}\) are explained using boxing and a two-loop subdiagram symmetry, respectively. These statements and the numbered integrands are in [Section IV and Appendix A](https://arxiv.org/html/2502.08871v2).

The appendix's prose names interchange two four-loop nicknames relative to (59); the numbered rational integrands are used throughout this note. No all-dimensional extension of the new octagon relation is assumed.

## Exact four-loop closure

Put \(q_{ij}=x_{ij}^2\), and use the normalized Appendix A integrands. Restoring the external normalization and performing the usual period closure multiplies by

$$
K=\frac{1}{q_{12}q_{23}q_{34}q_{14}q_{13}^{\,2}q_{24}^{\,2}}.
$$

The extra diagonal factors account for the normalization suppressed in the paper's period convention. Direct cancellation gives the following denominator edge sets for the terms numbered 5 and 6:

$$
\begin{aligned}
E(G_5)
&=\{15,27,28,37,45,46,56,58,67,68,78\}
\cup\{12,14,23,34,13\},\\
E(G_6)
&=\{17,18,26,27,35,36,45,48,56,58,67,78\}
\cup\{12,14,23,34\}.
\end{aligned}
$$

Here \(ij\) denotes the undirected edge \(\{i,j\}\). Both are simple four-regular graphs. More precisely, each is the square of an eight-cycle: cyclic orders giving their edges at distances one and two are

$$
G_5:\ (1,3,2,7,8,6,5,4),\qquad
G_6:\ (1,7,2,6,3,5,4,8).
$$

Thus both closures are the same primitive completed zigzag \(C^8_{1,2}\). Its period is \(168\zeta(9)\).

In contrast, the numbered integrand \(\mathcal I_2^{(4)}\), after multiplication by \(K\), retains the numerator \(q_{18}q_{37}\). These factors do not cancel any denominator. The denominator degrees at the internal vertices 7 and 8 are both five; the negative edge weights make the *net* conformal degrees four.

The closure functional is invariant under the boundary permutation exchanging the two arguments in (58). Consequently, the relation becomes

$$
3P(C^8_{1,2})=2P(\text{numerator-weighted closure of }\mathcal I_2^{(4)}).
$$

The weighted period is therefore \(252\zeta(9)\), consistently with the paper's period calculation. This is a rational-multiple relation involving a graph outside the specified domain. It is not an equality of periods of two distinct admissible graphs.

## Obstruction to the five-loop candidates

The following numerator factors remain in the reduced numbered Appendix A integrands. Vertices 1 through 4 are boundary vertices; higher labels are internal.

| Integral | Internal-dependent numerator edges | Internal positive denominator degrees above four |
| --- | --- | --- |
| \(\mathcal I_2^{(4)}\) | \(18,37\) | \(d_7=d_8=5\) |
| \(\mathcal I_2^{(5)}\) | \(37,89\) | \(d_7=d_8=d_9=5\) |
| \(\mathcal I_4^{(5)}\) | \(27,39,48\) | \(d_7=d_8=d_9=5\) |
| \(\mathcal I_{12}^{(5)}\) | \(18,39,49\) | \(d_8=5,\ d_9=6\) |
| \(\mathcal I_{18}^{(5)}\) | \(19\) twice, \(38\) | \(d_8=5,\ d_9=6\) |

There are two elementary reasons why a direct positive exterior gluing does not turn these examples into admissible unweighted graphs.

First, an exterior glued along vertices 1 through 4 depends only on those boundary coordinates and its own integration variables. It cannot cancel a numerator factor involving an internal coordinate of the inserted integral. Introducing a denominator involving that internal coordinate would change the integral *before* applying the identity, so it is not authorized by the stated four-point identity.

Second, each displayed numerator set contains two vertex-disjoint edges. Sending any one original vertex to infinity can remove factors incident to that vertex, but at least one numerator edge remains. This obstruction persists under relabeling. The larger positive denominator degrees provide the same warning in graph language: net conformal degree four does not mean ordinary four-regularity.

These arguments exclude direct boundary gluing and one-vertex decompletion for the listed candidates. They do not exclude chains of other integral identities that first remove the numerator factors.

## Research consequence

The first new octagon relation and the most promising explicitly stated five-loop pairs yield no admissible two-graph counterexample by direct closure. Further work on this source would need an explicit mechanism for converting the numerator-weighted terms to positive unit-edge primitive graphs, or a higher relation whose admissible terms genuinely reduce to two different endpoints. A formal linear relation among weighted periods is not sufficient for the equality proposition in the task.

The source was inspected at the version-locked author archive, [2502.08871v2](https://arxiv.org/src/2502.08871v2), specifically the files sec3_magic_id.tex, sec4_periods.tex, and ints.tex. No large Martin computation was warranted after the explicit admissibility obstruction.
