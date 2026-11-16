# Rational Gamma rigidity at denominator five

Research date: 2026-11-15. The all-ray residue condition and the physical meromorphic divisor condition together exclude every nonzero equal-size complementary counter whose coefficient denominators divide five. This is a bounded exact theorem, not a proof for arbitrary rational denominators. Its algebraic part uses one finite direction-graph classification. Its application to graph certificates inherits the proposed Gamma-transfer and saddle hypotheses in [the even-degree core obstruction](chamber-gamma-cycle.md).

## The all-ray necessary condition

Put \(x=(a,b,c)\), \(r=a+b+c\), and consider

\[
F(x)=\prod_L\Gamma(L(x))^{E_L},\qquad
E_{2r-L}=-E_L,
\qquad
\sum_LE_LL=0.
\tag{1}
\]

The finite counter has integer exponents and rational linear forms with coefficients in \([0,2]\). The zero forms \(0,2r\) are excluded, and the self-complementary form \(r\) cancels. Thus every surviving argument lies strictly between zero and \(2r\) on the positive cone. Let \(q\) clear the coefficient denominators.

For an actual homogeneous identity between equal-size standard one-transition cores, specialize to an arbitrary positive integer ray \(x=t x_0\). The fixed endpoints have even half-degree \(h=2r(x_0)\). The periodic saddle argument requires its reflection factor \(C_{x_0}(j)\) to be constant in \(j\); that constant is generally \(F_{x_0}(0)\), **not** one.

Compare \(j=1\) with \(j=q\). The integral Gamma slopes contribute the same factor to both values. For a nonintegral complementary pair \(L,2r-L\), the quotient contributes its sign and its positive rational slope quotient. Positivity therefore gives a separate even-parity condition and

\[
\prod_{L(x_0)\notin\mathbb Z}L(x_0)^{E_L}=1.
\]

Fixing \(x_0\bmod q\) makes the selected counter fixed. The positive integer points in that residue class are Zariski dense, so clearing denominators yields the rational-function identities

\[
\prod_{L:\,(qL)(\xi)\not\equiv0\pmod q}L(x)^{E_L}=1
\qquad\bigl(\xi\in(\mathbb Z/q\mathbb Z)^3\bigr).
\tag{2}
\]

Other divisibility strata are included by replacing \(\xi\) with \(j\xi\). The [residue-direction lemma](residue-direction-balance.md) shows that the factor-degree part of (2) is exactly

\[
\sum_{L\parallel V,\ \operatorname{den}(L)=d}E_L=0
\qquad(d>1)
\tag{3}
\]

for every primitive integer direction \(V\). Here \(\operatorname{den}(L)\) is the least common denominator of its coefficients. The rational constant part of (2) is additional. Neither (2) nor (3) alone eliminates variable-dependent counters: the cited note gives an explicit denominator-five example, with zero charge, that fails the physical divisor test.

## Bounded rigidity theorem

**Theorem.** Suppose (1) and (2) hold, and every coefficient of every \(L\) belongs to \(\{0,1/5,\ldots,2\}\). If \(F\) is constant on a nonempty open part of \(r=1\), then every \(E_L\) is zero. In particular the physical constant is one and \(F\equiv1\).

The theorem requires only physical constancy, not a prescribed physical value. The zero-charge hypothesis is used at the final scalar step.

### Direction graph

Write \(L=N/5\), \(N\in\{0,\ldots,10\}^3\). There are 664 complementary pairs after deleting \(0,2r,r\), of which twelve are integer-form pairs. For each of the 652 remaining pairs, draw an oriented edge from the primitive direction of \(N\) to that of \(10\mathbf1-N\). Its edge coefficient is the exponent of the chosen representative. Equation (3) is precisely zero signed incidence at every vertex.

This finite graph has 1033 vertices and 388 connected components. Its incidence kernel therefore has dimension

\[
652-1033+388=7.
\]

Peeling degree-one vertices forces 636 edge coefficients to zero. The sixteen remaining edges consist of four loops on the direction \(r\) and three disjoint four-cycles, one for each coordinate \(i=a,b,c\). There is no residual connecting edge. The [exact enumerator](rational_gamma_five.py) checks this complete classification and records every surviving edge in [the certificate](rational_gamma_five.json).

For a coordinate \(i\), put

\[
V_i=r+3i,\quad W_i=4r-3i,\quad
X_i=2r+i,\quad Y_i=3r-i.
\]

The corresponding cycle is

\[
C_i=
\frac{\Gamma(2V_i/5)\Gamma(3Y_i/5)
      \Gamma(W_i/5)\Gamma(2X_i/5)}
     {\Gamma(2W_i/5)\Gamma(V_i/5)
      \Gamma(3X_i/5)\Gamma(2Y_i/5)}.
\tag{4}
\]

Consequently every counter satisfying (3) has the form

\[
F=F_{\mathrm{int}}\,C_a^{k_a}C_b^{k_b}C_c^{k_c}\,S(r),
\tag{5}
\]

where \(F_{\mathrm{int}}\) is an integer-form complementary counter and

\[
S(r)=\prod_{j=1}^{4}
\left[\frac{\Gamma(jr/5)}{\Gamma((10-j)r/5)}\right]^{e_j}.
\tag{6}
\]

The circulation basis is integral: a four-cycle has one free integer edge coefficient and the loop coefficients are arbitrary integers. Thus (5) loses no integer counters.

### Physical divisor

Set \(r=1\). At the generic point of \(a=-7/6\), the eight Gamma arguments of \(C_a\), in numerator and denominator order, are

\[
(-1,5/2,3/2,1/3),\qquad(3,-1/2,1/2,5/3).
\]

Hence \(C_a\) has a simple pole on this hyperplane. The factors \(C_b,C_c\) depend on different physical gradient directions, so they are regular and nonzero at its generic point. The scalar factor \(S(1)\) is finite and positive.

An integer form can have a pole hyperplane parallel to \(a=\mathrm{constant}\) only if its \(b,c\) coefficients agree. Its specialization then has the form \(u a+v\), with \(u\in\{-2,-1,1,2\}\) and \(v\in\mathbb Z\). Its pole offsets have reduced denominator at most two, so it cannot cancel the pole at \(-7/6\). Physical constancy of (5) forces \(k_a=0\). The same argument gives \(k_b=k_c=0\).

The remaining \(F_{\mathrm{int}}\) is physically constant. The [integer-form rigidity theorem](physical-gamma-rigidity.md) forces its entire counter to vanish. At this stage only (6) remains; no growth estimate for a pole-free exponential is needed.

### Scalar residue and charge

For a ray with \(r(x_0)\not\equiv0\pmod5\), equation (2) reduces to

\[
\prod_{j=1}^{4}\left(\frac{j}{10-j}\right)^{e_j}=1.
\]

The prime valuations at \(2,3,7\) give the matrix

\[
\begin{pmatrix}
0&-2&0&1\\
-2&0&1&-1\\
0&0&-1&0
\end{pmatrix}
\begin{pmatrix}e_1\\e_2\\e_3\\e_4\end{pmatrix}=0.
\]

Its kernel is generated by \((-1,1,0,2)\). This is exactly the scalar cycle \(C_r\) from the residue example. Its argument-sum charge is

\[
\sum_{j=1}^{4}\frac{2j-10}{5}\,e_j r=-\frac25tr
\qquad
\text{when }(e_1,e_2,e_3,e_4)=t(-1,1,0,2).
\]

The zero-charge condition in (1) forces \(t=0\), completing the proof. ∎

## Scope and record

The exact finite step examines one coefficient denominator, five. It does not extrapolate to other denominators, and it does not claim that residue tests alone are sufficient. The nonphysical zero-charge counter \(C_aC_bC_c/C_r\) explicitly demonstrates why the physical divisor condition matters. For actual covered core identities, the subsequent [colored constant-term theorem](multivariate-core-gamma-rigidity.md) removes the denominator bound using additional Lucas congruences from the graph family; this finite classification remains a separate exact control.

For a genuine all-dimensional fixed-coordinate standard-core identity in this class, the theorem makes its Gamma multiplier identically one; the usual Barnes reconstruction can then recover equality of the original full families. A factor present only inside a Barnes integral, an additive identity, or an isolated equality at \(r=1\) does not supply the pointwise homogeneous identity needed to derive (2).

Reproduce the finite certificate from the research-unit root with:

```sh
uv run python work/rational_gamma_five.py
```

The calculation enumerates the exact direction graph, verifies its seven-dimensional circulation basis, checks the three isolated physical poles with rational arithmetic, and records the remaining scalar valuation and charge. It performs no graph search, numerical Gamma evaluation, or Martin-prefix comparison.
