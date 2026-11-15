# An effective dimension bound for a Gamma-domain obstruction

Research date: 2026-11-15. This is a short supplement to [core Gamma domain](core-gamma-domain.md), giving an explicit bound in its first-facet argument. It is a deduction within the same proposed framework, whose independent review remains pending.

## Facet data

Let a finite reduced counter be

\[
F(x)=\prod_L\Gamma(L(x))^{e_L},\qquad
x=(a,b,c),\qquad r(x)=a+b+c.
\]

Assume all surviving forms are positive on a common nonempty chamber, but their common positivity cell is a proper subset of the positive cone. On the slice \(r=1\), choose a point \(y_0\) in the relative interior of an internal facet, avoiding other argument hyperplanes. The active forms are positive proportional multiples of one another. Let \(L_*\) be the largest distinct active form, so every other active form has the form

\[
L=t_L L_*,\qquad 0<t_L<1.
\]

Choose \(v\) satisfying

\[
r(v)=0,\qquad L_*(v)=-1.
\]

Every inactive form has \(L(y_0)>0\). These are exactly the facet data used in the parent domain lemma.

## Explicit bound

Set

\[
B=\max\left(
0,\
\max_i\frac{-v_i}{(y_0)_i},\
\max_{L(y_0)>0}\frac{-L(v)}{L(y_0)}
\right).
\]

For every integer \(k>B\), the point

\[
x_k=k y_0+v
\]

has positive coordinates, satisfies \(r(x_k)=k\), and has all inactive Gamma arguments positive. Meanwhile

\[
L_*(x_k)=-1,\qquad
L(x_k)=-t_L\in(-1,0)
\]

for the smaller active forms. Thus exactly the largest active factor contributes a zero or pole, according to the sign of its nonzero counter exponent. The slice is transverse because \(L_*(v)\ne0\).

With rational input forms, the facet point and tangent vector can be chosen rational, making \(B\) an exact rational bound. It need not identify the first bad dimension, but it proves failure in every integer dimension above that bound.

A fixed standard-core ratio is positive and finite on the real positive simplex in every integer dimension. Such a ratio therefore cannot have these divisors. Complement symmetry bounds every surviving coefficient by \([0,2]\); for integer forms the existing physical-unit rigidity theorem then removes the remaining twelve complementary pairs. See [core Gamma domain](core-gamma-domain.md) for the complete statement and endpoint scope.

The [two-cycle calculation](chamber-gamma-cycle.md) illustrates both sides of this distinction. The integer chamber cycle already has an explicit pole in dimension eight. The rational full-cone cycle passes the domain test but fails a separate even-degree periodic saddle condition. No graph realization is asserted.
