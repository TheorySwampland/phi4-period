# Structure of a leaf-compensated reflection

Research date: 2026-11-15. This note classifies the patch shapes occurring in the initial-core leaf-reflection test. It uses the [boundary derivation](weighted-five-twist-boundary.md) and the face classification in [the weighted patch census](weighted-five-patch.md). It does not classify all weighted Fourier identities. The deductions await independent review.

## Activation quantity

Put \(h=D/2\). For cyclic boundary terminals \(x_0,x_1,x_2,x_3\), let \(q_i\) be the exponent degree of the dual outer arc from \(x_i\) to \(x_{i+1}\). A leaf-compensated reflection exchanging \(x_0,x_2\) requires both terminals to be leaves and

\[
Q:=q_0-q_1+q_2-q_3=0.
\tag{1}
\]

If their leaf exponents are \(L_0,L_2\), define \(\delta=q_0-q_1\). After reflecting the patch, the new leaf exponents at \(x_0,x_2\) are

\[
L'_0=L_2-\delta,\qquad L'_2=L_0+\delta.
\tag{2}
\]

The period multiplier is

\[
\frac{\kappa(L'_0)\kappa(L'_2)}
{\kappa(L_0)\kappa(L_2)},
\qquad
\kappa(w)=\frac{\Gamma(h-w)}{\Gamma(w)}.
\tag{3}
\]

The other diagonal follows by cyclic relabeling. These equations must be combined with the Fourier range, completed-cut convergence, and completion correction already specified in the boundary note.

## Outer chord obstruction

The initial patch class assigns every boundary-to-boundary edge to the exterior. Any nonzero chord between adjacent boundary terminals touches exactly one vertex of each opposite pair \(\{x_0,x_2\}\), \(\{x_1,x_3\}\). It adds a second neighbor at that terminal.

Consequently a leaf-compensated diagonal reflection in this class cannot use any of the adjacent outer-chord allocations: at least one of its two reflected terminals would cease to be a leaf. This support obstruction is unaffected by allowing a negative exterior remainder or a signed completion spoke. A zero assigned chord is absent and has no effect.

## Tree channel obstruction

Consider a component-side planar tree patch with no boundary-to-boundary patch edges, retaining every finite edge incident to its interior, and set \(\beta_e=h-\omega_e\). Assume all tree leaves are marked boundary terminals and the four terminal corners are chosen on its outer walk. An edge splitting the marked terminals \(1|3\) is traversed in two adjacent outer arcs, so its contributions to \(Q\) cancel. An edge splitting them \(2|2\) is traversed in two outer arcs of the same parity and contributes \(+2\beta_e\) or \(-2\beta_e\).

Every \(2|2\) split in a tree induces the same partition of the four marked terminals. The corresponding edges form the central path of the reduced quartet, so all their contributions have the same sign. Therefore

\[
Q=\pm2\sum_{e\in\text{central path}}(h-\omega_e).
\tag{4}
\]

In a convergent completed graph with degree \(2h\) at every vertex and at least four vertices, the cut separating the endpoints of one edge from the remaining vertices gives

\[
4h-2\omega_e>2h,\qquad\text{hence }\omega_e<h.
\]

Here an edge means its full combined exponent between that vertex pair. Thus a nonempty central path makes (4) nonzero. Signed exterior or completion exponents do not change this conclusion.

The no-unmarked-leaf assumption holds naturally for component-side tree patches of a convergent completion. An unmarked leaf has only one finite edge and its completion edge; both would have exponent less than \(h\), while their sum must be \(2h\), a contradiction. Degree-two subdivisions can be reduced by the usual two-point convolution or completed three-star elimination; no such reduction is needed for the initial six-vertex patches below.

For the binary tree with two trivalent interiors and central-edge exponent \(z\), formula (4) is \(Q=\pm2(h-z)\). The required equality \(z=h\) would itself give a nontrivial cut of exponent exactly \(D\). Hence a binary tree cannot activate the move in a convergent completion.

A plain four-star has an empty central path. Its arcs satisfy \(q_i=2h-L_i-L_{i+1}\), so \(\delta=L_2-L_0\). Equation (2) restores the original exponents at each boundary vertex. Since every spoke ends at the same center, the resulting patch is literally unchanged and (3) equals one.

## One quadrilateral

Use two interior vertices \(u,v\). Attach leaf \(x_0\) to \(u\) with exponent \(L_0\), and leaf \(x_2\) to \(v\) with exponent \(L_2\). The other two terminals have arm exponents

\[
\omega_{u1}=p,\quad \omega_{v1}=q,\qquad
\omega_{u3}=t,\quad \omega_{v3}=s.
\]

There is no edge \(uv\). The single internal quadrilateral requires

\[
p+q+s+t=2h.
\]

The outer dual degrees are

\[
(q_0,q_1,q_2,q_3)
=(2h-L_0-p,\ 2h-q-L_2,\ 2h-L_2-s,\ 2h-t-L_0).
\tag{5}
\]

Hence the exact leaf-activation condition is

\[
q+t=p+s=h.
\tag{6}
\]

When it holds, \(\delta=L_2-L_0+q-p\), and

\[
L'_0=L_0+p-q,\qquad L'_2=L_2+q-p.
\tag{7}
\]

This weighted-square pattern can be nontrivial when \(p\ne q\), subject to the remaining analytic conditions. If \(p=q\), (6) gives \(s=t\); swapping \(u,v\) then identifies the reflected patch with the original one, and the multiplier is one.

For the initial exceptional cores, the face restriction forces all four cycle edges to have exponent \(r\), with \(h=2r\). Each tail and its completion spoke must sum to \(2r\). Among the available forms

\[
\mathscr S_0=\{0,a,b,c,r,r+a\},\qquad r=a+b+c,
\tag{8}
\]

the only such pair is \(r+r\): attaining both the \(b\)- and \(c\)-coefficients two forces both summands to be \(r\) or \(r+a\), and the \(a\)-coefficient excludes \(r+a\). Thus both tails and both interior completion spokes are \(r\). This is the trivial \(p=q=s=t=r\) case. The interior relabeling also preserves its connections to \(\infty\), so the entire completed core is isomorphic to itself.

## Two triangular faces

Retain the labeling above, but add a central edge \(uv\) of exponent \(z\). The two triangle equations are

\[
p+q+z=t+s+z=h.
\tag{9}
\]

The outer degrees remain (5), and now

\[
Q=q-p-s+t=2(t-p).
\]

The leaf move therefore activates exactly when

\[
p=t,\qquad q=s.
\tag{10}
\]

The two arm columns must agree. Its leaf update is again (7). Unlike the plain star, a generic patch satisfying (10) need not be invariant under an interior relabeling when \(p\ne q\).

For the initial cores, each face has the distinct symbolic multiset \(\{r+a,b,c\}\). Conditions (10) cannot hold in a valid initial patch. To see this, an interior with repeated arm exponent \(p\) would need its tail and completion spoke to satisfy

\[
L+\omega_\infty=h+q-p,
\tag{11}
\]

with both summands in (8). The possibilities for distinct \(p,q\) among \(r+a,b,c\) are all impossible:

* If \(p,q\) are \(b,c\), the right side has coefficient three on \(q\), whereas two members of (8) have coefficient at most two.
* If \(q=r+a\) and \(p\) is \(b\) or \(c\), the sum of the right side's coefficients is nine, exceeding the maximum eight for two members of (8).
* If \(p=r+a\) and \(q\) is \(b\) or \(c\), the right side has zero \(a\)-coefficient and total coefficient sum three. The available zero-\(a\) forms are \(0,b,c\), and two of them have total coefficient sum at most two.

Thus the initial two-triangle patches necessarily have oppositely oriented arm columns, rather than (10). Their alternating imbalance is a nonzero linear form. It cannot vanish on any open positive chamber, even if a special lower-dimensional equality such as \(b=c\) is possible.

## Compressed realization

The nontrivial weighted-square and equal-column two-triangle moves above have a useful factorization into already available operations. They do not introduce a new algebraic generator on a common domain where those operations are defined.

For the square, its interior completion spokes are

\[
U=h-L_0-p+q=h-L'_0,\qquad
V=h-L_2-q+p=h-L'_2.
\]

Apply the [four-star reflection](four-star-reflection.md) at \(u\) with opposite neighbor pairs \((x_0,\infty)\mid(x_1,x_3)\), then at \(v\) with pairs \((x_2,\infty)\mid(x_1,x_3)\). The two reflection shifts are \(p-q\) and \(q-p\), respectively, so their changes to edge \(x_1x_3\) cancel. Finally interchange the labels \(u,v\). The result is exactly the leaf-compensated square with leaf exponents (7) and the completion corrections required by its new degrees. The two gamma multipliers multiply to (3).

For the equal-column two-triangle patch, first replace the triangle \((u,v,x_1)\), with exponents \(z,p,q\) summing to \(h\), by a star of center \(w\). Its spokes to \(u,v,x_1\) have exponents

\[
z+p,\qquad z+q,\qquad p+q.
\]

The remaining square \(u-w-v-x_3-u\) has exponents \(z+p,z+q,q,p\), whose opposite sums are both \(h\). Apply the square move and contract \(w\) again. Its three incident exponents are unchanged, so the insertion and contraction factors cancel. This gives exactly the theta leaf move above.

There is also a direct domain statement. If the square arms are positive and \(0<L_0,L_2,L'_0,L'_2<h\), then \(U=h-L'_0\) and \(V=h-L'_2\) are positive and less than \(h\). Every spoke argument in the two four-star reflections is in the convergent range. Each is a pointwise identity between finite positive kernels with a finite positive gamma factor. Integrating against the remaining positive real distance factors shows that original global convergence implies intermediate global convergence, even if an exterior edge acquires a signed exponent. For the two-triangle realization, positive \(z,p,q\) similarly gives a convergent temporary star.

Accordingly this is a compression, not additional analytic power over a search already admitting these four-star reflections and signed exterior edges. It can bypass a temporary-vertex cap or a rule requiring every intermediate edge exponent to be nonnegative.

## Future activation pattern

Equations (6) and (10) are useful predicates after other weighted graph operations have changed the available edge forms. They are exact local boundary conditions, not guarantees that the completed result is convergent or nonisomorphic.

One convenient factor cancellation occurs when

\[
L_0+L_2=h.
\]

The update (7) preserves this sum, and \(\kappa(w)\kappa(h-w)=1\). Therefore the multiplier (3) is exactly one, even when \(p\ne q\). In particular, the equal tails \(L_0=L_2=h/2\) are compatible with a nontrivial update \(h/2\pm(p-q)\) in a suitably weighted square or equal-column two-triangle patch.

For the qualified initial-core shapes, the classification is complete: the plain star is trivial, the binary tree is excluded by its central path, the all-\(r\) quadrilateral is an interior relabeling, and the two-triangle patch fails the alternating equality. The extension can become useful only after leaving these initial weight patterns or patch shapes.
