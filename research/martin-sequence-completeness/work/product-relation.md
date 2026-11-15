# Multiplicative relation in recorded shuffle expressions

Research date: 2026-11-15. This calculation searches for exact product identities in the supplied symbolic period expressions, including products of arbitrarily many factors. It does not assume that equality of numerical periods is detected by those expressions.

The expanded author table has 404 nonunit ordinary-MZV expressions after identifying identical expressions. Every one is irreducible in its polynomial shuffle-algebra representation, and no two are associates. Therefore these recorded expressions have no nontrivial multiplicative relation, even up to a rational factor, at any product length. This is stronger than a finite numerical pair-product screen, but its conclusion remains formal: it cannot exclude a numerical identity lying in the kernel of the period map. The earlier version-locked table gives the same result for its 289 nonunit ordinary expressions.

## Algebra and convention

The second field of the table is expressed in the \(f\)-alphabet. Its words multiply by shuffle, not by concatenation. The convention and its polynomial presentation by Lyndon words are given in [Panzer–Schnetz, Section 2.4](https://arxiv.org/html/1603.04289v2). Their Remark 4.1 also distinguishes symbolic motivic expressions from a proved identification with canonical motivic graph periods. No such identification is used here.

For the ordinary-MZV sector, work in

\[
\mathcal R=\mathbb Q[p,L_w:w\text{ a Lyndon word in }3,5,7,\ldots],
\qquad p=\pi^2.
\]

Here \(L_w\) represents the shuffle-algebra generator associated with the word \(w\). For example,

\[
f[5,3]\longmapsto L_3L_5-L_{3,5},
\qquad
f[3,3,3]\longmapsto\frac{L_3^3}{6}.
\]

The conversion uses the nonincreasing Chen–Fox–Lyndon factorization of each word. The shuffle product of its factors has that word as its lexicographically largest term with a nonzero integer coefficient. Subtracting all smaller terms and dividing by the leading coefficient recursively expresses the word as a polynomial. This finite triangular procedure implements the polynomial presentation; it does not treat depth-two or higher MZVs as independent ordinary variables.

The [script](product_relation.py) parses only integer arithmetic and the explicitly recognized \(f\)-word and \(\pi\) atoms. It then factors every resulting polynomial over \(\mathbb Q\), normalizes factors to monic form, and forms the matrix of their multiplicities in the expressions. The saved output includes the original expression, its full Lyndon polynomial, and its rational coefficient and irreducible factorization.

## Ordinary sector result

The [version-locked source](source/periods-1603.04289v2.txt) has 852 graph records with symbolic expressions. Of these, 835 records use only ordinary \(f\)-words and even powers of \(\pi\). They give 290 distinct expressions, one of which is the unit period. The [expanded author table](source/periods-hyperlog08.txt.gz), with [release provenance](hyperlog-reference.json), has 1,220 symbolic entries, of which 1,164 give 405 distinct ordinary expressions.

The exact calculations are recorded separately for the [version-locked table](product-relation.json) and the [expanded table](product-relation-v08.json):

| Quantity | 2017 table | Expanded author table |
| --- | --- | --- |
| Nonunit expressions | 289 | 404 |
| Distinct monic irreducible factors | 289 | 404 |
| Reducible expressions | 0 | 0 |
| Shared irreducible factors between distinct expressions | 0 | 0 |
| Factor-incidence rank | 289 | 404 |
| Factor-incidence kernel dimension | 0 | 0 |

The expanded calculation reused 164 unchanged exact expression factorizations; all other expressions were converted and factored anew. Numeric entries whose symbolic field is unavailable were excluded, even though the expanded table also supplies Monte Carlo estimates for such graphs.

Let \(q_1,\ldots,q_{404}\) denote the nonunit expressions in the expanded table. If a formal relation

\[
\prod_i q_i^{a_i}=c\prod_i q_i^{b_i},
\qquad a_i,b_i\in\mathbb Z_{\geq0},\quad c\in\mathbb Q^\times
\]

held in \(\mathcal R\), unique factorization would force \(a_i=b_i\) for every \(i\), followed by \(c=1\). Thus there is no untested higher-product length within this ordinary formal sector.

Weight drop does not by itself create a multiplicative relation. For example, the recorded polynomial for \(P_{6,2}\) is

\[
\frac{1063}{9}L_9+8L_3^3,
\]

which is irreducible because it is linear in \(L_9\) with a nonzero constant coefficient. The products occurring as additive terms must not be mistaken for a factorization of the period.

## Ramified sector

In the 2017 table, eleven alternating-MZV records give five distinct additional expressions. Their coefficients of Lyndon generators containing the letter \(1\) are independent of the ordinary-MZV part. Each expression is linear with a nonzero rational coefficient in at least one such generator. The five ramified projections are pairwise nonproportional; see [the alternating certificate](product-relation-alternating.json).

Theorem 3.7 of the same source places the ordinary-MZV subalgebra inside the odd-letter-at-least-three subalgebra of the alternating alphabet. Thus ordinary expressions do not involve the extra generators containing \(1\). A polynomial \(cL+R\), where \(c\in\mathbb Q^\times\) and \(R\) is independent of \(L\), is irreducible and cannot divide a nonzero polynomial in the unramified subalgebra. The certificate consequently extends the formal multiplicative exclusion jointly to all 294 nonunit ordinary and alternating expressions, covering 846 graph records including the unit.

There is an analogous *separate* certificate for the six sixth-root records, which yield four distinct expressions. Over the algebraic coefficient field, every expression has a generator containing an even letter with a nonzero constant coefficient, and their ramified projections are pairwise nonproportional. The [sixth-root certificate](product-relation-sixth-root.json) therefore excludes a product relation among these four and the ordinary-MZV expressions in that alphabet. The central polynomial variable can be taken to be \(i\pi\); the ordinary subalgebra uses its even powers.

The expanded table has seventeen distinct alternating expressions and twelve distinct sixth-root expressions, covering thirty-two and twenty-four graph records respectively. Every one still has a ramified Lyndon generator with a nonzero constant coefficient and is therefore irreducible. Two pairs have proportional ramified projections and require their unramified parts to be compared:

| Pair | Ratio cancelling the ramified part | A nonzero coefficient in the remaining ordinary polynomial |
| --- | --- | --- |
| \(P_{10,359},P_{10,364}\) | \(1\) | \(-3806974617223732937/14636160000\) on \(L_{17}\) |
| \(P_{10,449},P_{11,1326}\) | \(-2/3\) | \(4315027719949839131/7318080000\) on \(L_{17}\) |

The complete differences are stored in the [expanded alternating certificate](product-relation-v08-alternating.json) and [expanded sixth-root certificate](product-relation-v08-sixth-root.json). Thus the formal product exclusion extends jointly to ordinary plus alternating expressions, giving 421 nonunit generators, and separately to ordinary plus sixth-root expressions, giving 416. The cross-loop pair in the second row does not have proportional full expressions.

These two computations do not assert a compatible joint presentation mixing the alternating and sixth-root alphabets. A subsequent [ramification argument](mixed-alphabet.md) avoids such a presentation and proposes a proof that the two formal fraction fields intersect in the ordinary-MZV field after common Tate and algebraic extensions. Combined with the certificates above, it excludes products mixing both ramified sectors as well. That additional argument is pending independent review. None of these formal exclusions is an unconditional numerical independence statement.

## Equality-class counterexample check

All 1,220 analytic records in the expanded table have exact rational Hepp bounds. Canonicalizing the linear \(f\)-word expressions gives 434 classes. No such class mixes loop orders, and no class contains different exact Hepp bounds; the [class certificate](product-relation-v08-hepp.json) retains all labels and bounds.

Either discrepancy would have been a sharp counterexample candidate: graph-size recovery separates raw sequences across loop orders, and the proposed recovery theorem makes the Hepp bound a sequence invariant. Their absence does not prove equality of the full Martin sequences inside any expression class. The formal product result only reduces a putative visible product identity to its factor expression classes; the original converse can still fail inside one of those classes.

## Graph realization

Even an exact numerical product relation would need admissible graph realizations. The [triangle-gluing note](product-gluing.md) fixes this requirement. For a list of \(q\geq2\) specified simple admissible factors, let \(t_i\) be the maximum number of pairwise edge-disjoint triangles in factor \(i\). Iterated triangle gluing using those factors exists exactly when

\[
t_i\geq1\quad\text{for every }i,\qquad
\sum_i\min(t_i,q-1)\geq2(q-1).
\]

This is equivalent to a tree on the factors with degree at vertex \(i\) at most \(t_i\). Under such gluings, both the period and every Martin term multiply, while the grading \(n-3=\ell-1\) adds. A numerical product relation with unequal total grading would therefore refute the specified conjecture, provided both sides meet the realization criterion.

## Reproduction and limit

The full version-locked calculation is reproducible by

    uv run --with sympy research/martin-sequence-completeness/work/product_relation.py

For the expanded ordinary table, reusing the earlier factorization cache:

    uv run --with sympy research/martin-sequence-completeness/work/product_relation.py --source research/martin-sequence-completeness/work/source/periods-hyperlog08.txt.gz --source-url https://github.com/oliverschnetz/HyperlogProcedures/releases/tag/V0.8small --output-prefix product-relation-v08 --cache research/martin-sequence-completeness/work/product-relation.json --ordinary-only

Use the same source and output-prefix arguments with the modes \(\texttt{--alternating-only}\), \(\texttt{--sixth-root-only}\), and \(\texttt{--hepp-only}\) for the corresponding smaller certificates.

The source hash is retained in every result. The ordinary conversion was calculated exactly, without numerical zeta values or a conjectural weight-independence assumption. Together with the proposed mixed-alphabet descent, its proper conclusion is that product identities visible in the supplied motivic expressions do not produce a counterexample. Period-map injectivity, unknown period evaluations, and equality of Martin sequences within an expression class remain outside this exclusion.
