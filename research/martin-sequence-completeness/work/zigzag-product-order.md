# Order of zigzag product periods

Research date: 2026-11-15. The deductions below give unconditional period and Martin separation for several infinite classes of admissible triangle-product graphs. They use the established zigzag evaluation and first-Martin formula, with elementary rational estimates. They assume no numerical independence or weight grading of zeta values.

## Grade and evaluation

Let \(\mathcal Z_g=C^{g+3}_{1,2}\) be the completed zigzag of grade

\[
g=|V(\mathcal Z_g)|-3=\ell-1\geq2,
\]

where \(\ell\) is its loop order. Put \(Z(g)=P(\mathcal Z_g)\) and \(m(g)=M(\mathcal Z_g)\).

Theorem 1.1 of [Brown–Schnetz, Proof of the zig-zag conjecture](https://arxiv.org/pdf/1208.1890v2) gives

\[
Z(g)=4C_g F_g,\qquad
C_g=\frac{(2g)!}{g!(g+1)!},
\tag{1}
\]

where

\[
F_g=
\begin{cases}
\zeta(2g-1),&g\text{ odd},\\
(1-2^{2-2g})\zeta(2g-1)=\eta(2g-1),&g\text{ even}.
\end{cases}
\tag{2}
\]

Here \(\eta(s)=\sum_{n\geq1}(-1)^{n-1}n^{-s}\). The change from the paper's loop parameter to \(g=\ell-1\) accounts for the parity convention.

The supplied [Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex), equation Martin(C12), gives

\[
m(g)=\frac{(3g+7)2^g+2(-1)^g}{9}.
\tag{3}
\]

All these graphs have two edge-disjoint triangles. Every finite grade partition \(\lambda=(g_1,\ldots,g_r)\), with \(g_i\geq2\), therefore has admissible triangle-product realizations. For any such realization,

\[
|V|=3+\sum_i g_i,\qquad
P(\lambda)=\prod_i Z(g_i),\qquad
M(\lambda)=\prod_i m(g_i).
\tag{4}
\]

The full Martin sequence also multiplies factorwise. These graph-realization and product facts are recorded in [triangle gluing](product-gluing.md).

## Strict increase under merging

**Theorem.** For all integers \(g,h\geq2\),

\[
Z(g+h)>\kappa\,Z(g)Z(h),\qquad
\kappa=\frac{71442}{69169}>1.
\tag{5}
\]

**Proof.** The Catalan ratios

\[
\frac{C_{j+1}}{C_j}=\frac{2(2j+1)}{j+2}
\]

strictly increase with \(j\). Therefore the quotient \(C_{g+h}/(C_gC_h)\) strictly increases in each argument.

Write \(q_g=F_g/\zeta(2g-1)\). Then \(q_2=3/4\), \(q_g\leq1\), and \(q_j\geq63/64\) for all \(j\geq4\). Also,

\[
\zeta(3)<\frac{263}{216},\qquad
\zeta(5)<\frac{67}{64},
\tag{6}
\]

by the integral-tail bounds used in [the arithmetic note](arithmetic-converse.md).

There are three cases.

* For \(g=h=2\), the exact values \(Z(2)=6\zeta(3)\) and \(Z(4)=441\zeta(7)/8\), together with \(\zeta(7)>1\), give

    \[
    \frac{Z(4)}{Z(2)^2}>
    \frac{441/8}{(263/36)^2}
    =\frac{71442}{69169}=\kappa.
    \]

* For \(g=2\), \(h\geq3\), the Catalan quotient is at least \(C_5/(C_2C_3)=21/5\). The numerator zeta factor exceeds one, while the denominator zeta factors are bounded using (6). Hence

    \[
    \frac{Z(g+h)}{Z(g)Z(h)}
    >
    \frac{21}{20}\,
    \frac{63/64}{3/4}\,
    \frac1{(263/216)(67/64)}
    =\frac{95256}{88105}>\kappa.
    \]

* For \(g,h\geq3\), the Catalan quotient is at least \(C_6/C_3^2=132/25\), and both denominator zeta factors are at most \(\zeta(5)\). Thus

    \[
    \frac{Z(g+h)}{Z(g)Z(h)}
    >
    \frac{33}{25}\,
    \frac{63}{64}\,
    \frac1{(67/64)^2}
    =\frac{133056}{112225}>\kappa.
    \]

The same argument covers \(h=2\) by symmetry. ∎

The corresponding first Martin inequality has the opposite direction:

\[
m(g+h)<m(g)m(h).
\tag{7}
\]

Indeed, \(\mathcal Z_g\#\mathcal Z_h\) is an admissible graph on \(g+h+3\) vertices with a genuine three-vertex cut. The merged zigzag \(\mathcal Z_{g+h}\) has no such cut: deleting three vertices from a squared cycle cannot create two disjoint gaps of length at least two, which would require four deletions. They are therefore nonisomorphic, and the source's strict zigzag Martin-minimum theorem proves (7).

## Refinement comparison

Say a grade partition \(\lambda\) refines \(\mu\) if the parts of \(\lambda\) can be grouped into blocks whose sums are the parts of \(\mu\). All parts are at least two. If \(\lambda\) has \(r\) parts and \(\mu\) has \(s<r\), then repeated application of (5) and (7) gives

\[
P(\mu)>\kappa^{\,r-s}P(\lambda),
\qquad
M(\mu)<M(\lambda).
\tag{8}
\]

Both graph realizations have the same vertex count. If the partitions differ only by order, their periods and all Martin terms agree by factorwise multiplication. Therefore the completeness equivalence holds unconditionally for every pair of zigzag-product graphs whose grade partitions are comparable by refinement.

This is a partial-order statement. Incomparable partitions are not decided by (8), and different choices of triangle gluing with the same factor multiset are permitted.

## Curvature of the two sequences

There is also an exact ordering at fixed factor count.

**Proposition.** The sequence \(Z(g)\), indexed by \(g\geq3\), is strictly log-convex, while \(m(g)\) on the same range is strictly log-concave. In centered form, for all \(g\geq4\),

\[
Z(g-1)Z(g+1)>Z(g)^2,
\qquad
m(g-1)m(g+1)<m(g)^2.
\tag{9}
\]

**Period proof.** The Catalan curvature is

\[
\frac{C_{g-1}C_{g+1}}{C_g^2}
=1+d_g,\qquad
d_g=\frac{3}{(g+2)(2g-1)}.
\]

For even \(g\), equation (2) makes \(F_g<1\) and both neighboring \(F\)'s greater than one. The strict period inequality in (9) follows immediately.

For odd \(g\geq5\), put \(x=2^{3-2g}\leq1/128\). The alternating-series bound and an integral-tail bound give

\[
F_{g-1}>1-x,\qquad F_{g+1}>1-x/16,
\]

and

\[
F_g<
1+\frac{x}{4}\left(1+\frac1{g-1}\right)
<1+\frac x2.
\]

Consequently

\[
\frac{F_{g-1}F_{g+1}}{F_g^2}
>\frac{1-2x}{1+2x}.
\]

For all \(g\geq5\), \(d_g>5x\). Equivalently, \(3\cdot4^g>40(g+2)(2g-1)\): it holds at \(g=5\), and the right-hand quadratic grows by a factor smaller than four at each increment. Since \(1-2x\geq63/64\), we have \(d_g(1-2x)>4x\), so

\[
(1+d_g)\frac{1-2x}{1+2x}>1.
\]

This proves the remaining period case.

**Martin proof.** Expanding (3) gives the exact identity

\[
m(g)^2-m(g-1)m(g+1)
=\frac{2^g}{9}\left(2^g+(-1)^g(3g+8)\right).
\tag{10}
\]

It is positive for even \(g\), and also for odd \(g\geq5\) because \(2^g>3g+8\). ∎

Thus, at fixed total grade and fixed factor count, majorization-comparable partitions with all parts at least three have strictly opposite period and first-Martin order. A more unequal partition has the larger period and the smaller first Martin value. One may prove this directly by moving a unit from a smaller part \(b\geq4\) to a part \(a\geq b\): the ratio \(Z(a+1)/Z(a)\) is larger than \(Z(b)/Z(b-1)\), while the corresponding Martin ratio is smaller. Such transfers generate the usual integer majorization order.

## Products with at most two factors

The small-grade exception can be handled exactly. Put

\[
A=Z(2),\quad B=Z(3),\quad C=Z(4),\quad D=Z(5).
\]

The elementary bounds

\[
A<\frac{263}{36},\quad
B>\frac{165}{8},\quad
C<\frac{441\cdot97}{8\cdot96}
\]

give

\[
B^2-AC>\frac{56761}{3072}>0.
\tag{11}
\]

The bound on \(C\) uses \(\zeta(7)<1+1/128+1/384=97/96\). On the other hand, \(A>251/36\), \(D>168\), and \(B<335/16\) give

\[
AD-BC>
\frac{251}{36}\,168
-\frac{335}{16}\frac{441\cdot97}{8\cdot96}
=\frac{63049}{12288}>0.
\tag{12}
\]

For the consecutive period ratios \(\rho_g=Z(g+1)/Z(g)\), equations (9), (11), and (12) say

\[
\rho_3<\rho_2<\rho_4<\rho_5<\rho_6<\cdots.
\tag{13}
\]

For Martin ratios \(r_g=m(g+1)/m(g)\), equation (10) and the exact initial values give

\[
r_3=\frac{17}{7}>
r_2=\frac73>
r_4=\frac{39}{17}>
r_5>r_6>\cdots.
\tag{14}
\]

Now fix a total grade \(N\). Its unordered two-part partitions are connected by transfers

\[
(a,b)\longmapsto(a+1,b-1),
\qquad a\geq b\geq3.
\]

For \(N\geq7\), every such transfer increases the period and decreases the first Martin value, by (13)–(14). For \(N=6\), the sole comparison \((3,3)\leftrightarrow(4,2)\) has the reversed but still strict order by (11). Smaller totals have at most one two-part partition.

**Theorem.** At each fixed total grade, the completeness equivalence holds unconditionally for all admissible products of at most two zigzag factors. Distinct unordered grade partitions have distinct periods and distinct first Martin values. Equal grade partitions give equal periods and full Martin sequences, regardless of the available triangle-gluing choices.

The one-factor versus two-factor comparison follows from (5) and (7). The two-factor comparisons follow from the preceding transfer argument. Thus this theorem requires no numerical zeta-independence assumption.

## Scope

Refinement, majorization with parts at least three, and the at-most-two-factor theorem provide complementary infinite comparison classes. They do not order all grade partitions. In particular, arbitrary incomparable partitions with three or more factors can still present the arithmetic relations described in [the converse note](arithmetic-converse.md).

These inequalities are deductions within the exploration, not new claims attributed to the source papers. The source inputs are the zigzag period formula, the Martin formula and its minimum theorem, and the established triangle product identities. No numerical product search was used.
