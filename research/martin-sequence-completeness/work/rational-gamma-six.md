# Rational Gamma rigidity at denominator six

Research date: 2026-11-15. The complete finite residue/physical-constancy intersection at common coefficient denominator six is zero. In fact, residue direction balance first leaves only integer forms and scalar multiples of \(r\). Physical divisor cancellation removes the integer part, and one residue stratum removes the scalar part. Neither zero size charge nor the value of the physical constant is needed for this algebraic conclusion.

The result is a bounded exact classification. Its graph application shares the proposed transfer and saddle hypotheses used to derive the [all-ray residue condition](rational-gamma-five.md). The subsequent [colored constant-term theorem](multivariate-core-gamma-rigidity.md) removes the denominator bound for actual covered core identities by using additional graph information; this finite formal-counter classification remains a separate exact control. Neither result settles the original single-period converse.

## Theorem

Put \(r=a+b+c\) and let

\[
F(a,b,c)=\prod_L\Gamma(L)^{E_L},\qquad
E_{2r-L}=-E_L,
\]

where the counter is finite, \(E_L\in\mathbb Z\), and the coefficient vector of every \(L\) belongs to \(\{0,1/6,\ldots,2\}^3\). Exclude \(0,2r\); the self-complementary argument \(r\) cancels. Suppose every residue identity holds:

\[
\prod_{L:\,(6L)(\xi)\not\equiv0\pmod6}L^{E_L}=1
\qquad\bigl(\xi\in(\mathbb Z/6\mathbb Z)^3\bigr).
\tag{1}
\]

**Theorem.** If \(F\) is constant on a nonempty open part of \(r=1\), then its entire counter is empty. Thus the physical constant is one and \(F\equiv1\).

### Direction reduction

The [residue-direction lemma](residue-direction-balance.md) makes the factor-degree part of (1) equivalent to zero total exponent on each primitive homogeneous direction, separately at every exact noninteger coefficient denominator. Complementation preserves that denominator.

There are 1097 complementary pairs in the complete support: twelve integer pairs and 1085 noninteger pairs. For an exact denominator \(d\), use primitive argument directions as graph vertices and complementary pairs as oriented edges. A counter satisfying direction balance is a circulation. Exact enumeration gives:

| Exact denominator \(d\) | Edge | Vertex | Component | Circulation dimension |
| --- | ---: | ---: | ---: | ---: |
| 2 | 49 | 91 | 43 | 1 |
| 3 | 158 | 253 | 97 | 2 |
| 6 | 878 | 1723 | 847 | 2 |

In each row, the displayed circulation dimension is \(E-V+C\). Every circulation generator is a loop on the scalar direction \(r\): respectively \(r/2\); \(r/3,2r/3\); and \(r/6,5r/6\), paired with their complements. After deleting these loops, each graph is a forest. There is no variable-dependent noninteger cycle.

Consequently every counter satisfying direction balance has the exact decomposition

\[
F=F_{\mathrm{int}}\,S(r),\qquad
S(r)=\prod_{j=1}^{5}
\left[\frac{\Gamma(jr/6)}{\Gamma((12-j)r/6)}\right]^{e_j}.
\tag{2}
\]

The integer factor uses all twelve allowed complementary integer-form pairs. No mixed integer/noninteger cancellation was discarded in constructing or testing this seventeen-dimensional space. The finite classification is certified by the [general exact implementation](rational_gamma_intersection.py) and its [complete denominator-six record](rational-gamma-intersection-q6.json).

### Physical reduction

The scalar factor \(S(1)\) is finite and positive, so physical constancy of \(F\) implies physical constancy of \(F_{\mathrm{int}}\). The [integer-form theorem](physical-gamma-rigidity.md) already forces its counter to vanish.

The new implementation also obtains this conclusion directly from the complete [physical lattice, center, and growth criterion](physical-divisor-comb.md). The lattice rows leave exactly three integer factors

\[
B_i=
\frac{\Gamma(i)\Gamma(r-i)}
     {\Gamma(r+i)\Gamma(2r-i)},
\qquad i=a,b,c,
\]

together with the five scalar pairs. At \(r=1\), \(B_i=1/[i(1-i)]\). The center rows kill these three remaining variable-dependent factors. The resulting kernel is exactly the five scalar pairs in (2); the growth rows add no further restriction at this stage.

### Scalar reduction

Take a residue class with \(r\equiv1\pmod6\). Every argument in (2) is nonintegral, so (1) gives

\[
11^{-e_1}5^{-e_2}3^{-e_3}2^{-e_4}
\left(\frac57\right)^{e_5}=1.
\tag{3}
\]

The valuation matrix, with rows indexed by \(2,3,5,7,11\), is

\[
\begin{pmatrix}
0&0&0&-1&0\\
0&0&-1&0&0\\
0&-1&0&0&1\\
0&0&0&0&-1\\
-1&0&0&0&0
\end{pmatrix}.
\]

It has determinant one. Equivalently, valuations at \(11,7,5,3,2\) successively force \(e_1,e_5,e_2,e_3,e_4\) to vanish. Thus (2) has no remaining counter, proving the theorem. ∎

## Complete finite intersection

The implementation first constructs an integral fundamental-cycle basis for each exact-denominator direction graph and retains all twelve integer pairs. Every subsequent row is projected to this basis. It includes:

* Every physical lattice atom in one common rational period, grouped by normalized gradient direction.
* Every omitted center location \(L=r\).
* Every global prime-growth row removing the affine exponential remainder.
* Every residue-class prime-valuation row for the rational constant part of (1), including mixed exact denominators.
* The three coefficients of the argument-sum charge \(\sum_LE_LL\).

The exact elimination stages are:

| Stage | New rank | Remaining dimension | Full remaining kernel |
| --- | ---: | ---: | --- |
| Direction balance | 1080 | 17 | Twelve integer pairs and five scalar pairs |
| Physical lattice | 9 | 8 | \(B_a,B_b,B_c\) and five scalar pairs |
| Physical center | 3 | 5 | Five scalar pairs |
| Physical growth | 0 | 5 | Five scalar pairs |
| Residue constant | 5 | 0 | Zero |
| Zero charge | 0 | 0 | Zero |

The JSON contains complete primitive integer representatives of a rational kernel basis after every stage, rather than only rank counts. The final surviving kernel is the empty list. Since it is zero over \(\mathbb Q\), there is no separate integer-lattice or parity survivor.

Run from the research-unit root:

```sh
uv run python work/rational_gamma_intersection.py --q 6
```

This batch ran denominator six only. The code bounds each exact stage by 120 CPU seconds and writes progress after every completed stage; the recorded calculation completed well below that limit. No older denominator-five run, old-cycle recheck, numerical Gamma evaluation, graph search, or Martin-prefix scan was performed.

For a homogeneous identity between equal-size standard cores, the all-ray transfer/saddle argument supplies (1). The theorem therefore rules out a nonempty physical-constant Gamma counter in this denominator class. An isolated physical equality or a factor occurring only inside an unevaluated Barnes integral does not imply (1) and remains outside this conclusion.
