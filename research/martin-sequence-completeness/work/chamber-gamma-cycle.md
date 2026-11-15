# Physical-unit Gamma cycles and core endpoint obstruction

Research date: 2026-11-15. Two formal move counters become one in four dimensions and are nontrivial in dimension eight. Both satisfy the local complementary-argument and vertex-charge restrictions. Neither supplies a graph counterexample: the integer-form cycle is excluded by the endpoint convergence domain, and the rational-form cycle is excluded by an even-degree extension of the periodic saddle obstruction.

The second exclusion uses the proposed Gamma-weighted transfer, Mellin-pole, and graph-saddle arguments, so it shares their pending-review status. No claim of an original Martin discrepancy is inferred solely from a nontrivial core multiplier.

## Local counter

Put \(r=a+b+c\), \(D=4r\), and use the convention

\[
\kappa_r(L)=\frac{\Gamma(L)}{\Gamma(2r-L)},\qquad
B_r(f)=\kappa_r(f)\kappa_r(r-f).
\tag{1}
\]

This \(\kappa\) is the reciprocal of the Fourier-leaf convention used in the earlier leaf note.

The factor \(B_r(f)\) is exactly the period multiplier of inserting a star into the selected triangle

\[
\beta=(f,r-f,r).
\]

Its three new spokes have the multiset

\[
\alpha=(r,r+f,2r-f),
\]

and therefore

\[
B_r(f)=
\frac{\Gamma(f)\Gamma(r-f)}
{\Gamma(r+f)\Gamma(2r-f)}.
\tag{2}
\]

All local arguments lie in the convergent range when \(0<f<r\). The gamma counter is antisymmetric under \(L\mapsto2r-L\), has equal numerator and denominator counts, and has argument-sum charge \(-2r\), corresponding to one added vertex. The inverse factor is a contraction counter.

Each quotient \(Q_r\) below uses two insertions and two contractions formally. The ratio \(F_r(a,b)=Q_r(a)/Q_r(b)\) therefore has a formal word with four insertions and four contractions, zero net vertex charge, and zero total argument-sum charge. This is a statement about the local counter lattice. It does not specify compatible attachment sites or make the required contraction stars available in a common graph.

For a positive integer \(N\), Gamma recurrence gives the exact meromorphic identity

\[
B_N(f)=
\frac1{(f)_N(N-f)_N},
\qquad
(z)_N=z(z+1)\cdots(z+N-1).
\tag{3}
\]

In particular,

\[
B_1(f)=\frac1{f(1-f)},\qquad
B_2(f)=\frac1{f(f+1)(2-f)(3-f)}.
\tag{4}
\]

## Integer chamber cycle

Define

\[
Q_r^{\mathrm{int}}(a)=
\frac{B_r(2a)B_r(12a-3r)}
{B_r(3a)B_r(4a-r)},
\qquad
F_r^{\mathrm{int}}(a,b)
=\frac{Q_r^{\mathrm{int}}(a)}{Q_r^{\mathrm{int}}(b)}.
\tag{5}
\]

On the nonempty open homogeneous chamber

\[
\frac r4<a<\frac r3,\qquad
\frac r4<b<\frac r3,
\]

every selected triangle and star argument is positive and less than \(2r\), and \(c=r-a-b>r/3>0\). Thus (5) respects the local positivity and complement conditions, unlike a Gamma specialization with arbitrary unmatched arguments.

At \(r=1\), affine factor cancellation gives

\[
Q_1^{\mathrm{int}}(a)=\frac14,\qquad
F_1^{\mathrm{int}}(a,b)=1.
\]

At \(r=2\),

\[
Q_2^{\mathrm{int}}(a)=
\frac{(a-1)(3a+1)(4a-5)(4a-1)}
{4(2a-3)(2a+1)(4a-3)(12a-5)}.
\tag{6}
\]

For example,

\[
F_2^{\mathrm{int}}\!\left(\frac35,\frac58\right)
=\frac{71344}{75141}\ne1,
\qquad c=\frac{31}{40}.
\]

This point is still inside the valid chamber.

### Endpoint-domain obstruction

Equation (6) has an uncancelled pole at \(a=5/12\), with residue \(105/9152\). Fixing \(b=3/5\) gives

\[
(a,b,c)=
\left(\frac5{12},\frac35,\frac{59}{60}\right),
\qquad a+b+c=2,
\]

which lies inside the positive transition simplex. At this point,

\[
\operatorname*{Res}_{a=5/12}
F_2^{\mathrm{int}}(a,3/5)
=\frac{4455}{75712}\ne0.
\tag{7}
\]

Suppose a homogeneous graph chain realized

\[
\mathcal C_2^{(N)}(a,b,c)
=F_N^{\mathrm{int}}(a,b)\,
\mathcal C_1^{(N)}(a,b,c)
\tag{8}
\]

between two standard first-transition cores, initially only on the chamber. At \(N=2\), both endpoint core periods are holomorphic on the full positive-real-part tube and strictly positive at every real positive triple. Multiplying (8) by a denominator of the rational function (6), then applying the identity theorem, extends that equality throughout the endpoint tube. At the point in (7), the multiplier's nonzero numerator times \(\mathcal C_1\) cannot vanish, whereas the denominator times \(\mathcal C_2\) does. This is a contradiction.

Thus the formal integer cycle cannot be realized between such fixed-coordinate core endpoints, including a parameter permutation. Local chamber validity cannot conceal an interior divisor of the endpoint ratio. The general version is developed in [core Gamma domain](core-gamma-domain.md).

## Rational full-cone cycle

The next quotient avoids that particular obstruction:

\[
Q_r^{\mathrm{rat}}(a)=
\frac{B_r(a)B_r((a+r)/3)}
{B_r(a/2)B_r((a+r)/2)},
\qquad
F_r^{\mathrm{rat}}(a,b)
=\frac{Q_r^{\mathrm{rat}}(a)}{Q_r^{\mathrm{rat}}(b)}.
\tag{9}
\]

Every selected \(f\) in (9) satisfies \(0<f<r\) throughout \(a,b,c>0\). All surviving Gamma forms have rational coefficients in \([0,2]\), and their denominators divide six. Hence the multiplier is holomorphic and nonzero on every positive-real-part core tube. There is no positive-simplex divisor obstruction.

At \(r=1\),

\[
Q_1^{\mathrm{rat}}(a)=\frac9{16},\qquad
F_1^{\mathrm{rat}}(a,b)=1.
\]

At \(r=2\),

\[
Q_2^{\mathrm{rat}}(a)=
\frac{81(a-6)(a-4)(a+2)(a+4)}
{256(a-7)(a-3)(a+1)(a+5)}.
\tag{10}
\]

For instance,

\[
F_2^{\mathrm{rat}}\!\left(\frac12,1\right)
=\frac{336}{325}\ne1,
\qquad c=\frac12.
\]

The nontriviality in dimension eight still does not establish a difference between the original Martin sequences. A graph realization would first be needed, and a multiplier inside the later Barnes integral need not survive that integration.

## Periodic obstruction for even-regular core endpoints

The rational cycle fails a stronger endpoint condition. The following is an extension of [the scalar saddle obstruction](gamma-asymptotic-obstruction.md); the periodic factor must be constant here, but it need not equal one.

Let \(Q_1,Q_2\) be fixed primitive \(2h\)-regular multigraphs of equal size, with \(h\) an even integer. Keep parallel edges distinct. Suppose their uniformly scaled periods satisfy

\[
\mathcal J_2(t)=\Phi(t)\mathcal J_1(t)
\qquad(t=1,2,\ldots),
\]

with a balanced rational complementary multiplier

\[
\Phi(t)=
\prod_{\lambda\in\Lambda}
\left[\frac{\Gamma(\lambda t)}
{\Gamma((h-\lambda)t)}\right]^{e_\lambda},
\qquad 0<\lambda<h/2,\quad e_\lambda\in\mathbb Z.
\tag{11}
\]

The equal argument count and argument-sum charges are the hypotheses of the [Gamma-weighted transfer theorem](gamma-period-transfer.md). Its rational version gives the meromorphic identity and

\[
R_j:=
\frac{M(Q_2^{[j]})}{M(Q_1^{[j]})}
=\frac{\Phi(-j)}{\Phi(0)},
\qquad
\Phi(0)=\prod_{\lambda}
\left(\frac{h-\lambda}{\lambda}\right)^{e_\lambda}.
\tag{12}
\]

The interpolation signs cancel because the endpoints have the same degree and size. Gamma reflection, including the slopes at simultaneous integer poles, yields

\[
R_j\Phi(j)=C(j),
\]

\[
C(j)=
(-1)^{\sum_{\lambda j\notin\mathbb Z}e_\lambda}
\prod_{\lambda j\in\mathbb Z}
\left(\frac{h-\lambda}{\lambda}\right)^{e_\lambda}.
\tag{13}
\]

Since \(h\) is even, every nonpole sine quotient contributes \(-1\), while a pole quotient contributes its positive slope ratio. The right side is periodic in \(j\), with period dividing the common denominator of the rational \(\lambda\)'s.

For completeness, the saddle normalization extends directly to these even-regular endpoints. Write \(m=h(n-2)\), \(d=m-1\), and

\[
\mathcal F_Q(x)=
\frac{\Psi_{Q\setminus v}(x,1)^h}
{\prod x_e^{h-1}},\qquad
a_{Q,j}=\operatorname{CT}\mathcal F_Q^j.
\]

The strict completed-cut condition rules out a two-vertex separator: singleton components would force an incident bundle of exponent at least \(h\), violating a nontrivial two-vertex cut, while two larger components would each require more than \(2h\) edges from the separator, exceeding its total degree. Thus the decompletion is biconnected, and its graphic matroid is connected. Basis-exchange differences generate the full edge hyperplane lattice. Taking the \(h\)-th power retains those differences, and the projective gauge identifies this lattice with \(\mathbb Z^{m-1}\). This supplies the unique dominant torus saddle, not merely convergence of the Mellin integral.

If \(H_Q\) is the Hessian of \(\log\mathcal F_Q(e^y)\) at its positive minimum, the leading coefficient and positive Laplace estimates give

\[
a_{Q,j}\mathcal I_Q(j)
\sim\frac{j^{-d}}{\det H_Q}.
\]

Using

\[
M(Q^{[j]})=\frac{(j!)^m}{(hj)!}a_{Q,j},
\qquad
\mathcal J_Q(j)=\frac{\Gamma(hj)}{\Gamma(j)^m}\mathcal I_Q(j)
\]

therefore gives

\[
M(Q^{[j]})\mathcal J_Q(j)
=\frac{j^{m-1}}h\,a_{Q,j}\mathcal I_Q(j)
\longrightarrow\frac1{h\det H_Q}.
\tag{14}
\]

Consequently \(R_j\Phi(j)\) has a positive limit. Its periodic expression (13) must be constant. At indices divisible by all Gamma denominators, every argument is an integer pole and \(C(j)=\Phi(0)\). Thus the necessary condition is

\[
C(j)=\Phi(0)\qquad\text{for every }j\geq1.
\tag{15}
\]

For higher-degree endpoints, integer slopes may contribute at every index. There is no general reason for this constant to be one. Imposing \(\Phi(0)=1\) here would be an unjustified use of the stronger uniform four-regular endpoint conclusion.

## A single integer ray excludes the rational cycle

Assume the multiplier (9) were realized between two standard fixed-coordinate transition cores in every integer dimension, possibly first on a smaller chamber. Because (9) has no divisor in the full positive endpoint tube, analytic continuation extends the identity there.

Specialize

\[
(a,b,c)=(1,2,1)t,\qquad r=4t.
\tag{16}
\]

The fixed cores \(K_{G,u}(1,2,1)\) are primitive \(16\)-regular multigraphs: \(h=8\). Scaling every parallel edge exponent by \(t\) gives exactly the periods in dimension \(16t\). Thus the even-degree transfer and saddle argument applies to

\[
\Phi(t)=F_{4t}^{\mathrm{rat}}(t,2t).
\]

Its lower complementary counter in (11) is

\[
\begin{array}{c|rrrrrrrrr}
\lambda&1/2&1&3/2&5/3&2&7/3&5/2&3&7/2\\
\hline
e_\lambda&-1&3&-1&1&-4&1&-1&3&-1.
\end{array}
\tag{17}
\]

The period in (13) divides six. Exact evaluation gives

| \(j\bmod6\) | \(C(j)\) |
| --- | --- |
| 1 or 5 | \(42875/2187\) |
| 2 or 4 | \(300125/2814669\) |
| 3 | \(395675/2187\) |
| 0 | \(2769725/2814669\) |

In particular,

\[
\frac{C(6)}{C(1)}=\frac{323}{6435}\ne1.
\tag{18}
\]

This violates periodic constancy, and therefore excludes the rational cycle as a homogeneous multiplier between the specified fixed standard cores. The same specialization works when the target parameters are merely permuted.

The obstruction is not a proposed first-Martin inequality and is not a claim about the later Barnes integral. It contradicts the existence of the assumed pointwise core certificate before that integral is formed. More general target families, or a factor occurring only inside an unevaluated integral identity, need their own endpoint analysis.

## Record and conclusion

The [exact script](chamber_gamma_cycle.py) constructs both complementary counters and their eight local star factors, checks their zero net charge, performs the integer-dimension Gamma recurrence, and records the pole and periodic-factor arithmetic. The [JSON record](chamber-gamma-cycle.json) contains the full rational argument forms and formal move words.

Run:

    uv run --with sympy research/martin-sequence-completeness/work/chamber_gamma_cycle.py

No graph search or Martin prefix was computed. These examples demonstrate why local counter realizability and a four-dimensional specialization are insufficient: a fixed core ratio must also respect the entire endpoint convergence domain and the even-degree periodic saddle condition. The original completeness conjecture remains unresolved.
