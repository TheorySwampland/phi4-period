# Mass balance for a weighted relative Fourier split

Research date: 2026-11-15. These elementary identities simplify the relative planar dual replacement of a three-terminal patch. They are necessary eligibility conditions and do not by themselves prove a new Fourier identity or exceptional-core relation.

## Forced allocation total

Let the completed graph have exponent degree \(2h=D\) at every vertex. For the transition cores, \(h=2r\). Choose four separator vertices \(a,b,c,d\), let \(U\) be a nonempty component-side interior, and decomplete at \(a\).

Retain every edge incident to \(U\), initially assigning every edge among \(b,c,d\) to the exterior. Write

\[
u=|U|,\qquad
X=\sum_{e\subset U}\omega_e,\qquad
A=\sum_{v\in U}\omega_{av},\qquad
B=\sum_{\substack{v\in U\\i\in\{b,c,d\}}}\omega_{vi}.
\]

Summing the completed degrees at \(U\) gives

\[
2X+A+B=2hu.
\tag{1}
\]

The natural three-terminal patch \(H\), after deleting \(a\), has total edge exponent \(X+B\). Its mass parameter is therefore

\[
N_H=\sum_{e\in H}\omega_e-hu
=\frac{B-A}{2}.
\tag{2}
\]

If exponents are allocated to the three boundary edges \(bc,bd,cd\), their total must be

\[
T=h-N_H
=h+\frac{A-B}{2}
=X+A-h(u-1)
\tag{3}
\]

to meet the Fourier-split requirement \(N_H+T=h\). In particular, for integer coefficient forms and integer coefficient \(h\), this total is again an integer coefficient form; the apparent half in (3) introduces no new denominator.

Let \(\partial S\) denote the completed cut with \(S=U\cup\{a\}\). Since

\[
\omega(\partial S)=B+(2h-A),
\]

equation (3) becomes

\[
\boxed{T=2h-\frac{\omega(\partial(U\cup\{a\}))}{2}.}
\tag{4}
\]

Both sides of this cut have at least two vertices. Strict completed convergence gives

\[
\omega(\partial(U\cup\{a\}))>2h,
\qquad T<h.
\tag{5}
\]

Positive patch allocations require \(T\geq0\), so they are possible only when the cut exponent is at most \(4h\). If \(T=0\), every nonnegative allocation must be zero. If \(T>0\), its being less than \(h\) automatically bounds each positive summand by \(h\), as required for a safe Fourier edge.

For a singleton \(U=\{v\}\), one has \(X=0\), so (3) simplifies to

\[
T=A=\omega_{av}.
\tag{6}
\]

## Complementary side and capacity

Let \(V\) contain all vertices outside \(U\cup\{a,b,c,d\}\), and define \(A_V,B_V\) analogously. Set

\[
E=\omega_{bc}+\omega_{bd}+\omega_{cd}.
\]

The degree equations at \(a\) and at \(b,c,d\) imply

\[
\boxed{T_U+T_V=E.}
\tag{7}
\]

One can also see this directly after decompletion: the two patches share three boundary vertices, their interior counts add, and the completed graph's total mass divides into \(2h\). Requiring the first patch mass to be \(h\) makes the second mass \(h\) as well.

Thus allocating only from the existing boundary edges while keeping a nonnegative exterior requires

\[
0\leq T_U\leq E,
\]

equivalently \(T_U,T_V\geq0\). Allowing a signed exterior removes the upper-capacity requirement; it does not remove the requirement \(T_U\geq0\) if the allocated patch edges themselves must be positive.

This is a total-mass condition. A chosen allocation still needs a planar embedding, appropriate edge ranges, and convergence of the completed replacement. If homogeneous rational allocations on an arbitrary small chamber are allowed, a strict scalar capacity inequality at a rational point can be realized locally by choosing rational shares of \(T\). A finite integer-coefficient allocation search is a more restrictive class.

## Cofacial component obstruction

Suppose the completed support is four-vertex-connected. Every component of the graph after deleting \(a,b,c,d\) must touch all four separator vertices: otherwise its neighborhood would give a separator of at most three vertices.

A cofacial planar three-terminal patch after deleting \(a\) can contain at most one of these components. If it contained two connected components \(C_1,C_2\), each would touch all of \(b,c,d\). Add an apex adjacent to \(b,c,d\) in their common outer face, and contract each \(C_i\) to one vertex. The resulting graph contains \(K_{3,3}\), with parts

\[
\{C_1,C_2,\text{apex}\},
\qquad
\{b,c,d\},
\]

contradicting planarity.

Therefore, in this support class, a union-of-components enumeration can be reduced to single components before any weight or Gamma calculation. Adding boundary edges cannot cure this obstruction.

## Consequence for the initial target core

The existing [support census](weighted-core-cut.md) shows that the initial \(K_{35,1}\) support has no three-vertex separator and no planar decompletion. Every proper four-vertex separator has exactly two complementary components, one a singleton whose incident exponents are all \(r\).

The cofacial patch cannot be the large component. If it were, the opposite singleton could be inserted as an outer apex joined to \(b,c,d\), and the original boundary edges could be drawn along the boundary triangle. This would give a planar full decompletion, contradicting the census.

Likewise, choosing all remaining vertices as \(U\), with no opposite interior, cannot give a cofacial patch: adding the original boundary triangle edges would again reconstruct a planar decompletion.

Consequently every eligible natural relative Fourier patch on this initial target is a uniform singleton star. Its three finite spokes have exponent \(r\), its deleted spoke has exponent \(r\), and (6) forces the allocated boundary total to be exactly \(r\). This conclusion uses the existing support result; it is not a new census.

## Relative dual size

For a connected planar three-terminal patch with \(u\) internal vertices and \(e\) support edges, Euler's formula gives \(e-u-2\) internal faces. The relative dual, with the outer face split into three external vertices, therefore has

\[
u^*=e-u-2
\]

internal vertices. If its edge exponents are \(h-\omega_e\), its total exponent is \(he-\sum_e\omega_e\). Its mass satisfies

\[
N_{H^*}=2h-N_H.
\tag{8}
\]

Thus \(N_H=h\) is exactly the self-dual mass condition. It also ensures that gluing a mass-\(h\) dual patch to a mass-\(h\) exterior preserves the total exponent required for a degree-\(2h\) completion, even if the vertex count changes.

For a singleton natural patch, let \(m\) of its three allocated boundary edges be nonzero. Then \(e=3+m\) and \(u^*=m\). On \(K_{35,1}\), the allocation total \(r>0\) forces \(m\geq1\). A one-step replacement retaining the original nine-vertex count must therefore put the entire \(r\) on one boundary edge. Two or three nonzero allocated edges add one or two internal vertices, respectively. The precise boundary labeling and Gamma normalization remain part of the Fourier replacement certificate.
