# Two edge partial diagonal and mutation search

Research date: 2026-11-15. An exact two-edge reduction gives a useful sufficient all-index identity, but it does not identify either exceptional eight-loop pair. Exhausting every decompletion and every two-edge choice finds no matching coefficient-product pair under a common permutation of the remaining edges. The obstruction is already visible in irreducible-factor matroid profiles; no Martin prefix is computed.

## Partial diagonal criterion

Write the graph polynomial in two selected variables as

\[
\Psi=axy+bx+cy+d,
\qquad A=ad,\quad B=bc.
\]

For every integer \(r\geq0\), direct multinomial expansion gives

\[
[x^ry^r]\Psi^{2r}
=(2r)!\sum_{j=0}^{r}
\frac{A^jB^{r-j}}{(j!)^2((r-j)!)^2}.
\tag{1}
\]

Indeed, a monomial contributing to \(x^ry^r\) must use the \(axy\) term and the constant term equally often, say \(j\) times, and each of the \(bx,cy\) terms \(r-j\) times. Equation (1) is symmetric in \(A,B\).

Consequently, if the unordered pairs

\[
\{a_1d_1,b_1c_1\},\qquad\{a_2d_2,b_2c_2\}
\tag{2}
\]

agree under one permutation of the background edge variables, all partial diagonals agree. Taking the remaining diagonal then proves equality of the complete normalized Martin coefficient sequences. Since the exceptional endpoints have equal size, the prescribed raw Martin sequences agree as well.

For this particular pointwise partial-diagonal mechanism, (2) is also necessary. The first two partial diagonals are

\[
2(A+B),\qquad 6(A^2+B^2)+24AB.
\]

Equality of these polynomials determines both \(A+B\) and \(AB\), hence the unordered pair \(\{A,B\}\) over the rational function field. This is a symbolic classification of the two-edge reduction, not an inference from two numerical Martin terms.

## Positive rational map

When the ordered products agree and the four coefficients are positive on the positive background domain, the same criterion has a birational interpretation. Let

\[
k=\frac{a_2}{a_1},\qquad \ell=\frac{b_2}{b_1}.
\]

Use the change of variables

\[
x\longmapsto k\ell x,\qquad
y\longmapsto k\ell^{-1}y,
\]

fixing every background variable. The product identities give \(d_2=d_1/k\) and \(c_2=c_1/\ell\), so

\[
\frac{\Psi_1(k\ell x,k\ell^{-1}y)^2}
{k^2xy\prod z_e}
=\frac{\Psi_2(x,y)^2}{xy\prod z_e}.
\]

The logarithmic Jacobian is one: the two logarithmic coordinates are translated by functions of the fixed background. Thus all positive Mellin integrals agree, wherever they converge. Swapping \(A,B\) is obtained first by inverting one selected coordinate, which also preserves logarithmic volume up to sign.

The special common scaling \(x,y\mapsto hx,hy\) keeps \(b,c\) individually fixed and changes \(a,d\) to \(ah,d/h\). Criterion (2) is stronger than restricting the search to that special case: it also allows compensating changes in \(b,c\).

## Exact matroid representation

For a decompletion \(H\), with selected edges \(e,f\), the coefficient polynomials are

\[
\begin{aligned}
a&=\Psi_{H\setminus e\setminus f},&
b&=\Psi_{H\setminus e/f},\\
c&=\Psi_{H/e\setminus f},&
d&=\Psi_{H/e/f}.
\end{aligned}
\tag{3}
\]

All four minors are nondegenerate in the tested graphs. They have fourteen remaining edges and cycle-space dimensions \(6,7,7,8\), respectively.

The complementary Kirchhoff polynomial factors over the connected components of its cycle matroid. A loop contributes its variable, a bridge contributes the unit, and each other connected component contributes an irreducible polynomial. To see irreducibility, any factorization of a multiaffine polynomial partitions its variables between the factors. Their monomial supports then form a Cartesian product, which would decompose the matroid as a direct sum. A connected component therefore cannot factor further.

It follows that equality of two products in (2) must preserve the multiset of their nonconstant connected-matroid factors under the same ground-set permutation. The computation uses the following necessary profile for each factor:

* Number of support edges.
* Dimension of its cycle space.
* Number of circuits of each cardinality.

The two product profiles are unordered, permitting \(ad\leftrightarrow bc\). The script also records the multiset of per-edge degrees in the two products. All of this is invariant under an arbitrary background edge permutation, not merely a vertex isomorphism.

If a profile match survived, the script would compare a joint incidence graph containing the fourteen edge vertices, two interchangeable product vertices, the irreducible-factor vertices, and their circuit hyperedges. Its isomorphism imposes one shared edge permutation on both products. Unique factorization makes this a complete equality certificate for (2), including repeated factors and loop monomials. No such canonicalization was needed: the necessary profiles were already disjoint.

## Finite structural result

Each completed graph has ten decompletions, each with sixteen edges, giving

\[
10\binom{16}{2}=1200
\]

marked cases. Completed-graph automorphisms reduce this list without discarding any edge permutation in the comparison.

| Graph | Marked cases | Automorphism representatives |
| --- | --- | --- |
| \(P_{8,30}\) | 1200 | 600 |
| \(P_{8,31}\) | 1200 | 417 |
| \(P_{8,35}\) | 1200 | 86 |
| \(P_{8,36}\) | 1200 | 128 |

For both pairs \((30,36)\) and \((31,35)\), the sets of necessary product profiles have empty intersection. Therefore there is no identity (2) for any decompletion pair and any selected edge pair, under a common permutation of the remaining fourteen variables.

The [exact result](two-edge-mutation.json) retains every representative, its automorphism-orbit size, and its factor profile. The [script](two-edge-mutation.py) constructs all four minor cycle spaces by deletion constraints and contraction projection from the original eight-dimensional binary cycle space. Minimal nonzero supports give the circuits; their connected components give the factors. The full calculation completed in about two seconds under a 180-second cap.

Run:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/two-edge-mutation.py

The source edge lists are the same version-locked records used in [the exceptional geometry note](exceptional-geometry.md), and their file hash is recorded in the result.

## Remaining scope

The computation excludes a single two-edge partial-diagonal identity with background edge relabeling, including the positive rational scalings above. It does not exclude a nontrivial rational or monomial transformation of the background variables, a sequence of mutations passing through nongraph Laurent polynomials, an identity only after the remaining diagonal is taken, or a three-edge or larger partial reduction. Those mechanisms require a different certificate. No conclusion about the full period–Martin conjecture follows from this exclusion alone.
