# Weighted five-twist on the exceptional initial cores

Research date: 2026-11-15. This is an exact structural census, not a Martin-prefix calculation. In the patch class specified below, every convergent five-twist of \(K_{31,3}(a,b,c)\) or \(K_{35,1}(a,b,c)\) is weighted-isomorphic to its starting core. The result permits an arbitrary open chamber in \(a,b,c>0\), and includes a signed-exterior extension. It does not exclude all weighted Fourier identities or chains through other graphs.

## Convention and face restriction

Put \(r=a+b+c\), \(D=4r\), and \(h=D/2=2r\). The first-transition core is the graph defined in [the exceptional-pair script](exceptional_pair.py): surviving old edges have exponent \(r\), and opposite neighbor matchings receive \(a,b,c\).

For these two particular cores, the only edge forms are

\[
r,\qquad r+a,\qquad a,\qquad b,\qquad c.
\tag{1}
\]

The supplied [five-twist theorem](../input/arxiv-2505.02578v1/source/main.tex), source label thm:main, requires each internal face of length \(N\) to have exponent sum

\[
2r(N-2).
\tag{2}
\]

An identity usable on an open parameter chamber must satisfy (2) as an identity of linear forms. Restricting parameters cannot turn a nonzero linear equality into an identity on an open set.

**Face restriction.** Every balanced internal face of a patch using only the core edges is either:

* A triangle with edge forms \(r+a,b,c\).
* A quadrilateral with four old \(r\)-edges.

**Proof.** Each edge in (1) has coefficient at most one on both \(b\) and \(c\). A length-\(N\) face walk therefore has \(b\)-coefficient at most \(N\), while (2) requires \(2N-4\). Hence \(N\leq4\), counting repeated boundary-walk occurrences as well. A quadrilateral must have \(b=c=1\) on every edge, leaving only \(r\) and \(r+a\). Its \(a\)-coefficient is four only if every edge is \(r\). A triangle must have coefficient vector \((2,2,2)\); among the forms (1), the unique multiset producing this is \(r+a,b,c\). ∎

Consequently no bridge can lie inside a bounded face: it would add at least two occurrences to a cycle of length at least three. Every balanced internal face is a simple triangle or quadrilateral. This justifies screening patches by their balanced simple cycles before enumerating embeddings.

## Patch and boundary condition

Choose a completion vertex \(\infty\) and delete it. Choose four boundary vertices \(B\). The patch interior \(A\) is any nonempty union of components of the remaining graph after deleting \(B\). Include every edge incident to \(A\), initially assigning every boundary-to-boundary edge to the exterior. The opposite side is allowed to have no internal vertex.

The census requires this patch to be connected and its four boundary vertices to be cofacial. For every candidate, it enumerates every cyclic rotation of the incident edges at every vertex. The Euler face count selects the planar rotation systems. It then checks every possible outer face and every choice of its terminal corners, including repeated occurrences in a boundary walk.

For cyclic terminals \(x_0,x_1,x_2,x_3\), define the outer dual degrees

\[
q_i=\sum_{e\in A_i}(2r-\omega_e),
\tag{3}
\]

where \(A_i\) is the outer arc from \(x_i\) to \(x_{i+1}\). The exact diagonal-reflection conditions are

\[
\begin{array}{c|c}
x_0\leftrightarrow x_2&q_0=q_1,\quad q_2=q_3\\
x_1\leftrightarrow x_3&q_0=q_3,\quad q_1=q_2\\
(x_0\,x_2)(x_1\,x_3)&q_0=q_2,\quad q_1=q_3.
\end{array}
\tag{4}
\]

Arc lengths matter in (3). Equal original arc-weight sums alone do not ensure (4).

After reflecting the patch, the completion exponent at every finite vertex \(v\) is set to

\[
\omega'_{\infty v}=4r-\deg_{H'}(v).
\tag{5}
\]

This restores all completed degrees. Its total at \(\infty\) remains \(4r\), since reflection preserves the total exponent of the finite edges. The [boundary derivation](weighted-five-twist-boundary.md) gives the equivalent formula in terms of patch boundary degrees.

## Boundary chord extension

There is a controlled additional allocation. Draw a chord \(x_i x_{i+1}\) outside one old outer arc. Its new bounded face forces the chord exponent to be

\[
\lambda_i=q_i-2r,
\qquad
q_i'=4r-q_i.
\tag{6}
\]

The census permits any subset of these four noncrossing outer chords. It does not assign their weights freely: every chord has the unique form in (6).

The nonnegative version requires \(0<\lambda_i\leq\omega_{x_i x_{i+1}}\), with the remainder of the original boundary bundle staying in the exterior. Its completed result must have nonnegative edge forms on some open positive chamber and satisfy every strict cut inequality.

The signed-exterior version instead permits a numerator in the exterior. It assigns \(\lambda_i\) to the patch and \(\omega_{x_i x_{i+1}}-\lambda_i\) to the exterior, even if the latter is negative. If the original boundary edge is absent, this simply inserts the factor

\[
|x_i-x_{i+1}|^{-2\lambda_i}
\cdot |x_i-x_{i+1}|^{2\lambda_i}=1.
\]

The analytic split therefore changes no original integrand. The implementation keeps the patch chord in the safe Fourier range

\[
0<\lambda_i<2r,
\]

and imposes no edgewise nonnegativity on the final completed graph. It tests the strict completed-cut inequalities instead. Thus negative completion spokes or exterior boundary exponents are not rejected merely for being negative.

In both versions, the available outer dual degrees are only \(q_i\) and \(4r-q_i\). A pair can be balanced by this allocation class only if its original degrees are equal or sum to \(4r\), before the other conditions are imposed.

## Exact result

The [script](weighted_five_patch.py) uses rational polygon clipping on \(a+b+c=1\). A positive-area feasible polygon, with its exact rational interior witness, proves that all required strict inequalities hold on an open positive chamber. This is an exact feasibility test, not parameter sampling.

The complete initial patch census is:

| Quantity | \(K_{31,3}\) | \(K_{35,1}\) |
| --- | --- | --- |
| Component-side patch placements | 900 | 920 |
| Connected patches | 800 | 820 |
| Connected cofacial planar patches | 105 | 154 |
| Patches passing the complete face-cycle bound | 43 | 50 |
| Tree patches among those candidates | 33 | 46 |
| One-face patches | 9 | 0 |
| Two-face patches | 1 | 4 |
| Balanced planar embeddings and terminal-corner choices | 212 | 272 |

Every surviving patch has at most six vertices. Thus the rotation-system enumeration is small and exhaustive for this class; it does not depend on a single embedding returned by a planarity routine.

The reflection counts include labeled embeddings and corner choices:

| Reflection mode | \(K_{31,3}\) | \(K_{35,1}\) |
| --- | --- | --- |
| Nonnegative: symbolically balanced candidates | 456 | 440 |
| Nonnegative: convergent candidates | 452 | 436 |
| Nonnegative: nonisomorphic results | 0 | 0 |
| Signed exterior: symbolically balanced candidates | 494 | 536 |
| Signed exterior: convergent candidates | 478 | 488 |
| Signed exterior: nonisomorphic results | 0 | 0 |

Each version therefore produces exactly one weighted isomorphism class from each core: the class of that same core. No candidate matches the other target core under any permutation of the three parameters. The [nonnegative record](weighted-five-patch.json.gz) and [signed-exterior record](weighted-five-patch-signed.json.gz) retain every convergent labeled move, embedding, boundary arc, allocation, completion, and rational chamber witness.

## A representative obstruction

On \(K_{31,3}\), delete vertex \(4\), take patch interior \(\{1,2\}\), and use cyclic boundary \((5,6,9,7)\). The two internal triangles both have forms \(r+a,b,c\). The outer dual degrees alternate:

\[
(q_0,q_1,q_2,q_3)
=(3r-b,\ 3r-c,\ 3r-b,\ 3r-c).
\]

Either single diagonal reflection would require \(b=c\), which is not an open chamber. The half-turn is allowed but is realized by the internal relabeling \(1\leftrightarrow2\), so it does not change the weighted core. Adjacent-boundary chord allocation cannot fix the mismatch: the two distinct alternating values do not sum to \(4r\), since their sum is \(5r+a\).

This illustrates why the available triangular face balance does not by itself yield a new five-twist identity.

## Scope and continuation

The census covers connected component-side patches of the two **initial** nine-vertex cores, every planar rotation system of those patches, exact face identities in independent \(a,b,c\), and the specified adjacent outer-chord allocations. It permits arbitrary positive chambers and, in the signed version, convergent numerator/completion corrections.

It does not cover disconnected insertions, boundary diagonals embedded inside a patch, general separator-edge allocations that alter several internal faces at once, or weighted five-twists after earlier star operations. Those remain possible extensions. The separate boundary note derives a leaf-compensated reflection with a gamma multiplier; that extension is not part of this strict-balance census and would need its own certificate.

Run:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/weighted_five_patch.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/weighted_five_patch.py --signed-exterior

No Martin sequence term was recomputed. These bounded structural exclusions do not resolve the \(31/35\) identity or the general completeness conjecture.
