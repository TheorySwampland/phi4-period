# Four dimensional Gram and integration by parts obstruction

Research date: 2026-11-15. This route produces no counterexample to the period–Martin proposition. It gives three concrete restrictions on attempts to obtain one from Gram determinants or elementary position-space integration by parts: no nontrivial two-term distance-monomial identity can hold pointwise; the first conformal Gram relation necessarily retains weighted graphs; and the standard local integration-by-parts generator introduces individually divergent doubled propagators.

The Laplacian supplies a genuinely four-dimensional operation that is not preserved by the uniform dimension scaling used in the [integer dimension criterion](dimensional-lift.md). Its simplest contact term, however, produces a six-valent vertex and leaves the required graph class.

## Pointwise binomial obstruction

Let \(x_1,\ldots,x_N\) be independent vectors in \(\mathbb R^D\), \(D\geq3\), and write

\[
q_{ij}=\sum_{\mu=1}^D(x_i^\mu-x_j^\mu)^2.
\]

**Proposition.** If

\[
\prod_{i<j}q_{ij}^{a_{ij}}
=c\prod_{i<j}q_{ij}^{b_{ij}}
\]

holds for generic positions, with nonnegative integer exponents and nonzero constant \(c\), then \(a=b\) and \(c=1\).

**Proof.** The equality on a real open set is a polynomial identity over \(\mathbb C\). Each \(q_{ij}\) is irreducible: after a linear coordinate change it is a quadratic form of rank \(D\geq3\), whereas a reducible homogeneous quadratic is a product of two linear forms and has rank at most two. Quadrics belonging to different unordered vertex pairs are not associates, as can be seen from the coordinate variables on which they depend. Unique factorization in the coordinate polynomial ring therefore forces equality of all exponents and of the constant. ∎

The same conclusion applies to Laurent monomials after clearing denominators. Thus the kernel of substitution from formal distance variables to squared Euclidean distances contains no nontrivial binomial, even though it contains many Gram-determinant relations.

This excludes a pointwise identity between two different scalar graph integrands in the same coordinates, including any attempt to combine Gram relations until only two distance monomials remain. It does **not** exclude an equality obtained only after integration, a nontrivial change of integration variables, or cancellation between integrated weighted terms.

In a completed-graph period gauge, the edges among \(0,1,\infty\) are constant or removed. This does not create a loophole for distinct four-regular completions with otherwise identical edges: changes \(\delta_{01},\delta_{0\infty},\delta_{1\infty}\) preserving all three degrees obey

\[
\delta_{01}+\delta_{0\infty}
=\delta_{01}+\delta_{1\infty}
=\delta_{0\infty}+\delta_{1\infty}=0,
\]

and hence all vanish.

## Seven point Gram period relation

For seven positions in \(\mathbb R^4\), the matrix \(Q=(q_{ij})_{1\leq i,j\leq7}\), with \(q_{ii}=0\), has rank at most six:

\[
Q=a\mathbf1^T+\mathbf1a^T-2XX^T,
\qquad a_i=|x_i|^2.
\]

Consequently \(\det Q=0\). This is the conformal Gram relation discussed in [Eden–Heslop–Korchemsky–Sokatchev, Appendix B](https://arxiv.org/html/1201.5329v2#A2).

The nonzero determinant terms are permutations without fixed points. Their possible cycle types, signs, and total multiplicities are

| Cycle type | Sign | Number of permutations |
| --- | --- | --- |
| \(7\) | \(+\) | \(720\) |
| \(5+2\) | \(-\) | \(504\) |
| \(4+3\) | \(-\) | \(420\) |
| \(3+2+2\) | \(+\) | \(210\) |

For example, the \(5+2\) count is \(\binom72\,4!=504\); the others follow by the same cycle-count formula. A transposition contributes \(q_{ij}^2\), whereas an edge of a longer cycle contributes one factor of \(q_{ij}\).

Divide the determinant by \(\prod_{i<j}q_{ij}\). A cycle-cover monomial gives a completed weighted graph with edge weight

\[
w_{ij}=1-c_{ij},
\]

where \(c_{ij}\) is its cycle-cover multiplicity. Every vertex has net weighted degree four. Denote the period of the resulting graph of cycle type \(\lambda\) by \(P_\lambda\). All these weighted periods converge: for any cut choose its side of size at most three; since each internal edge weight is at most one,

\[
\sum_{e\in\delta(S)}w_e
=4|S|-2\sum_{e\subset S}w_e
\geq4|S|-|S|(|S|-1)\geq6
\]

for \(2\leq |S|\leq3\). This is the supplied weighted primitive-cut criterion. Negative weights here are numerator factors, and are permitted only in this auxiliary calculation.

The terms in a given cycle type differ only by vertex relabeling. Applying the convergent period functional and dividing the coefficients by six gives the exact relation

\[
120P_7-84P_{5+2}-70P_{4+3}+35P_{3+2+2}=0.
\tag{1}
\]

Only \(P_7\) and \(P_{4+3}\) are periods of positive unit-edge graphs. They are the two seven-vertex graphs already separated in the [small-range proof](counterexample.md):

\[
P_7=\frac{441}{8}\zeta(7),\qquad
P_{4+3}=36\zeta(3)^2.
\]

The \(5+2\) term has one negative edge, joining the transposition pair. Decompleting at one endpoint of that pair removes the numerator and leaves the wheel with five spokes. The known wheel formula gives

\[
P_{5+2}=70\zeta(7).
\]

For the wheel evaluation, see [Borinsky–Schnetz, Section 3.9](https://arxiv.org/abs/2206.10460v2), equation with source label “eq:wheels”, specialized to \(\lambda=1\), \(n=5\).

Equation (1) therefore evaluates the remaining numerator-weighted graph:

\[
P_{3+2+2}=72\zeta(3)^2-21\zeta(7).
\tag{2}
\]

This explicit four-dimensional relation is not an equality between two admissible graph periods. In particular, dropping the two transposition-containing terms would be invalid.

## Eight point Gram span retains numerator terms

[Eden–Heslop–Korchemsky–Sokatchev, equation (5.21)](https://arxiv.org/html/1201.5329v2#S5.SS4) gives three independent \(S_8\)-symmetric Gram relations among the thirty-two numerator-polynomial classes \(P_i^{(4)}\). Let \(a_1,a_2,a_3\) be their coefficient rows in the source ordering. Their restriction to columns \(26,28,29\) is

\[
\begin{pmatrix}
a_{1,26}&a_{1,28}&a_{1,29}\\
a_{2,26}&a_{2,28}&a_{2,29}\\
a_{3,26}&a_{3,28}&a_{3,29}
\end{pmatrix}
=
\begin{pmatrix}
1&0&0\\
0&-2&0\\
0&0&1
\end{pmatrix}.
\tag{3}
\]

All three columns correspond to numerator-containing weighted graphs after division by the complete-graph denominator. Appendix C shows that \(P_{26}^{(4)}\) has a factor \(q_{78}^3\), \(P_{28}^{(4)}\) has factors \(q_{56}^2q_{78}^2\), and \(P_{29}^{(4)}\) has \(q_{12}^2q_{34}^2q_{56}^2q_{78}^2\).

Therefore a combination \(c_1a_1+c_2a_2+c_3a_3\) can eliminate every numerator-containing graph only if its three entries in (3) vanish, which forces \(c_1=c_2=c_3=0\).

Thus the span of these three published eight-point Gram relations contains no nonzero relation supported entirely on the positive unit-edge graph classes. This conclusion concerns algebraic elimination of graph terms in that span. Additional identities between the *integrated* numerator periods could change the conclusion, and have not been assumed.

## First order integration by parts

Let \(v\) be an integrated four-valent vertex, with four distinct neighbors, and let \(f\) be the full unit-propagator integrand. For a fixed vertex \(a\),

\[
\nabla_v\cdot[(x_v-x_a)f]
=(D-4)f-\sum_{b\sim v}
\frac{q_{va}-q_{ab}}{q_{vb}}\,f.
\tag{4}
\]

This follows from \(2(x_v-x_a)\cdot(x_v-x_b)=q_{va}+q_{vb}-q_{ab}\). At \(D=4\) the scalar term cancels. If \(a\) is a neighbor, the term \(b=a\) equals \(-f\), but the remaining terms have a doubled denominator \(q_{vb}^2\).

For \(b\ne a\), the two parts \(f q_{va}/q_{vb}\) and \(f q_{ab}/q_{vb}\) are individually logarithmically divergent as \(x_v\to x_b\) for generic other positions: both have a nonzero numerator and behave like \(|x_v-x_b|^{-4}\). Their difference is locally integrable because \(q_{va}-q_{ab}\) vanishes to first order there. Thus (4), even when its grouped integral is justified, cannot be split into a relation among convergent positive unit-edge periods without a regulator and further cancellation.

There is also a simple obstruction to removing all doubled denominators by a constant combination of these standard generators. Such a combination has vector field \(W=cx_v-B\), where \(B\) is independent of \(x_v\). Avoiding a doubled pole at every incident edge requires

\[
W\cdot(x_v-x_b)
\]

to be divisible by \(q_{vb}\) for every neighbor \(b\). Writing \(x_v=x_b+z\), the expression is \(c|z|^2+(cx_b-B)\cdot z\). Divisibility forces \(B=cx_b\) for every neighbor. Generic distinct neighbor positions force \(c=0\) and \(B=0\). This only excludes the constant-coefficient translation-generator ansatz; more general polynomial or rational integration-by-parts vector fields remain possible.

## A genuinely four dimensional differential mechanism

The distributional identity

\[
\Delta_{\mathbb R^4}|x|^{-2}=-4\pi^2\delta_0
\tag{5}
\]

is a possible source of identities outside the uniform dimension criterion. The normalization follows from the flux of \(\nabla |x|^{-2}\) through a three-sphere.

Under the criterion's scaling to dimension \(D=4k\), the propagator is \(|x|^{-2k}\). Away from zero,

\[
\Delta_{\mathbb R^{4k}}|x|^{-2k}
=4k(1-k)|x|^{-2k-2}.
\tag{6}
\]

For \(k>1\), its small-sphere flux tends to zero and the right-hand side is locally integrable, so there is no analogue of the isolated contact term in (5). This makes harmonic collapse a genuinely special feature of the \(k=1\) theory.

However, contracting an edge between two ordinary four-valent vertices merges them into a vertex of degree \(4+4-2=6\). Hence the simplest contact term again lies outside the admissible four-regular class. A useful remaining target is a combination of differential identities whose extra contractions, doubled edges, or numerator terms cancel and whose two final graphs are both primitive and unweighted. No such combination is supplied here.

## Source and boundary

The Gram source was read from the version-locked archive [arXiv:1201.5329v2](https://arxiv.org/src/1201.5329v2), file EHKS-revised.tex, especially Appendix B, equation (5.21), and Appendix C. The wheel value was read from [arXiv:2206.10460v2](https://arxiv.org/src/2206.10460v2), file periodica.tex, Section 3.9. All binomial-factorization, cycle-count, minor, and local differential calculations are displayed above.

These results narrow the direct Gram and elementary integration-by-parts routes. They do not exclude integrated cancellations through weighted graphs, higher Gram relations with new graph multipliers, or more general differential constructions.
