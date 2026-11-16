# Rational profile at the first support wall

Research date: 2026-11-15. The active one-auxiliary profile can be studied without choosing a rational slope in advance: retain \(f\) independently on \(a,b,c>0\), \(0<f<r=a+b+c\), and insert \(\{r,f,r-f\}\). For paths valid on this entire prism, the ten-vertex cut bound gives a finite integer coefficient state space. Any first specialization that deletes a nonzero support edge has reduced denominator at most 13. First reflection-positivity regions also have a finite description, with profile-coefficient endpoints only at \(0,1/3,1/2,2/3,1\).

The single short-word experiment below finds no new rational event: its 558 generic states have only the six old integer support walls, no specialization-enabled contraction, and no chamber-only reflection window. These are precise reductions and a bounded negative result for the first departure from full-prism validity. They do not exclude rational profiles whose useful continuation occurs later or on a smaller chamber. The distinction is essential: the earlier [integer-profile one-auxiliary closure](one-saturated-closure.md) does not establish the rational-profile case. The structural arguments here are proposed derivations pending independent review.

## Independent profile and coefficient lattice

Use \(D=4r\), \(h=2r\), and the open homogeneous prism

\[
\mathcal P=\{a,b,c>0,\quad0<f<r=a+b+c\}.
\]

Every edge form is represented as

\[
w=u_1a+u_2b+u_3c+vf,
\qquad (u_1,u_2,u_3,v)\in\mathbb Z^4.
\tag{1}
\]

The initial core forms and the inserted selected forms \(r,f,r-f\) have integer coefficients. Reflections and contractions preserve this lattice directly. So do compensated twists, despite their half-sum formula. If an interior shore has boundary charges \(d_1,\ldots,d_4\), then

\[
\sum_i d_i=4r|U|-2w(E(U)),
\]

and a shift such as \((d_1-d_2+d_3-d_4)/2\) is an integer form. No denominator is introduced by a generic move.

The insertion multiplier is

\[
B_r(f)=\frac{\Gamma(f)\Gamma(r-f)}{\Gamma(2r-f)\Gamma(r+f)}.
\tag{2}
\]

The [relative Fourier factorization](relative-fourier-factorization.md#direct-two-allocation-word) gives a concrete equivalent local use of this profile. It does not dispose of all ways the auxiliary vertex can interact with the rest of the core.

The initial placement reduction is also exact for genuinely new rational profiles. An initial first-transition edge has form \(0,a,b,c,r,r+a,r+b,r+c\). On \(a,b,c>0\), a specialization with \(0<f<r\) can introduce additional initial saturation only at

\[
f\in\{a,b,c,r-a,r-b,r-c\}.
\]

Outside these old profiles, the generic support is unchanged. The [first-active-placement argument](one-saturated-pruning.md) then applies with the profile kept independent: before activation, contraction of the inserted center descends every continuing twist to the singleton initial-core twist class, and only relocates the same profile. Every first active one-saturated entry can therefore be seeded directly by saturating an old \(r\)-edge and applying the geometric bridge criterion. This reduces entry placements; it does not restrict the rational or chamber-dependent continuation after activation.

## Finite full-prism state space

For a cut-convergent \(4r\)-regular graph on \(n\geq4\) vertices, the cut isolating an edge's endpoints gives \(w<2r\). Summing this upper bound over the other \(n-2\) pairs incident to an endpoint gives

\[
(8-2n)r<w<2r.
\tag{3}
\]

For \(n\leq10\), the uniform weaker bound is \(-12r<w<2r\). Normalize \(r=1\). The closure of \(\mathcal P\) is \(\Delta_2\times[0,1]\), whose six vertices evaluate (1) to

\[
u_i,\quad u_i+v\qquad(i=1,2,3).
\]

If (3) holds throughout the open prism, continuity gives

\[
-12\leq u_i,u_i+v\leq2,
\qquad |v|\leq14.
\tag{4}
\]

There are at most

\[
\sum_{v=-14}^{14}(15-|v|)^3=25425
\]

integer edge forms satisfying (4), including the zero form. Consequently the labeled graph space at ten vertices is contained in a finite set of size \(25425^{45}\). This crude bound is a finiteness proof, not a practical search bound or a claim that those graphs are reachable.

The local positivity test is exact: an integer form is positive on the entire open prism precisely when its six endpoint values are all nonnegative and not all zero. For a safe local Gamma argument \(L\), both \(L\) and \(2r-L\) must be positive. Its endpoints lie in \([0,2]\), so there are only

\[
27+2\cdot8+2\cdot1=45
\]

integer argument forms, before removing \(0,2r\). The middle form \(r\) is self-complementary and has zero complementary counter, leaving 21 complementary pairs.

Graph finiteness is not spoiled by multiple Gamma paths from the same initial core. If two valid full-prism paths from that core reach the same graph with different counters, choose an integer direction \((a,b,c,f)=(A,B,C,F)t\) inside the prism that gives distinct positive integer values to all distinct argument forms. The equal positive periods force a Gamma quotient to be one for every positive integer \(t\). Taking the ratio at consecutive integers produces a rational identity; the root \(-1/n\) belonging to the largest remaining integer argument \(n\) eliminates its exponent, and descending eliminates every counter. Thus the counter is unique for each reachable graph and fixed source in this class. This is the usual integer-direction Gamma argument, applied to four independent coordinates.

The result is a finite decision problem for fixed full-prism move rules and \(n\leq10\). No exhaustive enumeration of this potentially large state space is asserted here.

## First support-cancellation profile

Suppose a specialization \(f=L(a,b,c)\) makes a generically nonzero edge disappear identically on an open base-parameter set. Its coefficient \(v\) in (1) must be nonzero, and

\[
L=-\frac{u_1a+u_2b+u_3c}{v}.
\tag{5}
\]

Several edges disappear on the same open specialization exactly when their four-coefficient forms define the same hyperplane, equivalently when the corresponding forms are proportional. This gives a direct test for a new three-neighbor center: a support-degree-\(d\) vertex must lose exactly \(d-3\) incident edges on that common profile.

The apparent denominator bound \(|v|\leq14\) improves to a reduced common denominator of at most **13**. If \(v=14\), (4) forces \(u_1=u_2=u_3=-12\), so \(L=6r/7\). If \(v=-14\), it forces \(u_1=u_2=u_3=2\), so \(L=r/7\). All other cases already have \(|v|\leq13\). This bounds possible first support walls; it does not claim that a denominator-13 wall is reachable.

Writing \(L=\alpha_1a+\alpha_2b+\alpha_3c\), the specialization lies inside the prism for every \(a,b,c>0\) exactly when

\[
0\leq\alpha_i\leq1,
\qquad \alpha\ne(0,0,0),(1,1,1).
\tag{6}
\]

It lies inside the prism on some open positive base chamber exactly when

\[
\max_i\alpha_i>0,\qquad \min_i\alpha_i<1.
\tag{7}
\]

The exact chamber is \(a,b,c,L,r-L>0\). A profile satisfying (7) but not (6) must not be labeled full-cone-valid.

All cuts remain strict at such an interior specialization, because the unspecialized path was convergent throughout \(\mathcal P\). A resulting three-neighbor center is automatically a safe star: each spoke is below \(2r\) by a two-vertex cut, and each is positive because the other two sum to less than \(4r\). Thus the contraction is a genuine convergent integral move, even when exterior powers are signed.

After specializing to a profile of common denominator \(d\), all later twists, reflections, and contractions preserve the \((1/d)\mathbb Z^3\) coefficient lattice. If the continuation is valid on the full base cone, the cut bound again makes that fixed-denominator graph space finite. This does not justify changing \(d\) or selecting new rational profiles without a bound.

A generic three-star contraction can also produce a nine-vertex family still depending on \(f\). Matching it to a standard initial core gives another finite algebraic test: choose one nonzero \(f\)-dependent edge and equate its form to zero or to an edge form of the target. Every possible vertex isomorphism assigns that edge one of these finitely many values. The resulting profile is then checked against all edges and the Gamma counter; solving one edge alone is not a certificate.

## First reflection-positivity region

A specialization can enable a reflection without causing any edge cancellation. At a generic four-neighbor center, full-prism cut convergence gives the sharper bound

\[
-2r<w_j<2r
\]

for every spoke: the other three are below \(2r\), and their sum with \(w_j\) is \(4r\). Hence its prism endpoint coefficients lie in \([-2,2]\), and its \(f\)-coefficient has absolute value at most four.

For \(f=L=\sum_i\alpha_i a_i\), the old and complementary spokes are positive on the full base cone if their substituted coefficients are nonnegative and no argument is identically zero. The coefficient inequalities are

\[
0\leq u_{ji}+v_j\alpha_i\leq2,
\qquad 0\leq\alpha_i\leq1.
\tag{8}
\]

They separate into three closed intervals for \(\alpha_1,\alpha_2,\alpha_3\), followed by exclusions for identically zero arguments. These boxes are exact descriptions of full-base-cone reflection domains. Their interval endpoints can only be

\[
0,\quad\frac13,\quad\frac12,\quad\frac23,\quad1.
\tag{9}
\]

Indeed, \(|v_j|=4\) forces endpoint coefficients \((-2,2)\), so its interior zero is at \(1/2\); \(|v_j|=3\) permits only \(1/3,2/3\); smaller integer slopes give no other interior fraction. The upper bound in (8) already holds throughout the prism and introduces no additional interior endpoint. Midpoints of nonempty intervals give rational profile witnesses with common denominator dividing 12, provided none of the substituted arguments vanishes identically.

Such a witness certifies availability of the next reflection. It does **not** stand in for every profile in the box when testing a later endpoint identity. In particular, a box containing no nontrivial binary coefficient vector would represent a reflection window missed by the six integer profiles \(a,b,c,a+b,a+c,b+c\).

## Scope of the remaining chamber problem

The first-wall bound applies only when the prefix is valid on the **entire** independent prism. It is not enough that every graph converges at the intended specialized profile. For example, a form such as \(r+m(f-r/2)\) remains bounded on a sufficiently narrow chamber around \(f=r/2\), while its integer \(f\)-coefficient grows with \(m\). This illustrates why a small validity chamber alone cannot imply (4); it is not a claim that these forms are generated by the moves.

Reflection availability can change on a proper part of the prism before any support edge vanishes. Subsequent chamber-only moves may have coefficients outside the full-prism bounds, and repeated chamber refinements are not controlled by the first-window description (9). Therefore neither the denominator-13 wall bound nor the finite first-reflection boxes prove completeness for every rational-profile one-auxiliary path.

For any actual endpoint match between the standard equal-size \(K_{31,3}\) and \(K_{35,1}\) cores, the proposed [first-core Gamma normal form](first-core-gamma-normal-form.md), under its analytic premises, forces the endpoint multiplier to be one. A nonconstant multiplier cannot repair a weighted graph match. A constructive certificate should retain and cancel its Gamma counter explicitly; matching graph supports alone is insufficient.

## Targeted algebraic experiment

The new computation is deliberately static: enumerate active generic \(\{r,f,r-f\}\) insertions on the two initial cores, then apply at most one full-prism-safe compensated twist or four-star reflection. On these generic states, test the exact profiles that enable a three-neighbor contraction, and test possible standard endpoints after generic contractions. Record first reflection-positivity boxes, but do not execute their chamber-only reflections. Specialized outputs and new generic states are not expanded.

The [script](rational_profile_wall.py) and [result](rational-profile-wall.json.gz) retain the exact four-coordinate states, seed placements, move data, Gamma counters, profile constraints, and contraction outputs. The finite full-prism theorem above is separate from this short-word experiment; a negative short-word result would not be an orbit exhaustion or a rational-profile impossibility theorem.

The one run exhausted this authorized static scope in approximately 0.87 seconds, below its 60-second limit:

| Quantity | Result |
| --- | ---: |
| Active placements on \(K_{31,3}\) | 114 |
| Active placements on \(K_{35,1}\) | 108 |
| Unique generic seed states | 90 |
| Signed-twist candidates | 3,060 |
| Full-prism-safe reflection candidates | 204 |
| Total analyzed generic states | 558 |
| States from \(K_{31,3}\) / \(K_{35,1}\) | 369 / 189 |
| Generic three-star contraction candidates | 366 |
| Distinct reduced classes | 2 |
| New reduced class or opposite-target hit | 0 |
| Specialization-enabled contraction candidate | 0 |
| Unsafe generic four-neighbor center | 0 |

Every generic contraction has zero final Gamma counter and returns to its own initial core. The two reduced classes match the identity and \(b\leftrightarrow c\) frames of their respective sources. All safe-reflection outputs were already represented among the recorded states; signed twists supplied the 468 new generic classes beyond the seeds.

The 188 support-wall encounters give exactly

\[
f=a,\ b,\ c,\ a+b,\ a+c,\ b+c.
\]

All six have denominator one and are valid over the full positive base cone. None deletes enough incident edges to create a new three-neighbor center in this prefix. No unsafe four-neighbor center occurs, so there is no first chamber-only reflection box here, let alone a box inaccessible to the six old integer profiles.

Thus a genuinely new rational-profile mechanism must go beyond the analyzed one-move prefix after its first active insertion. The generic states, profile constraints, and provenance have been retained for that distinction; the experiment did not expand a generated generic state, a specialized output, or a chamber-only reflection. It reran no old cut table or archive. No further computation was performed in this batch.

Reproduction command:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/rational_profile_wall.py
