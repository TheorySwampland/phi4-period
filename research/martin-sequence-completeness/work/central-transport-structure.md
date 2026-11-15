# Central projection and parameter transport

Research date: 2026-11-15. This note gives structural criteria for interpreting the retained ten-vertex frontier in [double-transition duality](double-transition-duality.md). It does not extend that graph search. Its main distinction is between the finite collection of central weighted graphs and the potentially infinite collection of symbolic parameter families above them.

## Finite central projection

Let a loopless signed weighted graph have \(n\geq4\) vertices, integer central edge weights \(w_{uv}\), weighted degree \(12\) at every vertex, and

\[
w(\delta S)>12\qquad(2\leq |S|\leq n-2).
\tag{1}
\]

Absent edges have weight zero in this statement. A two-vertex cut gives

\[
w(\delta\{u,v\})=24-2w_{uv}>12,
\]

so every edge weight satisfies \(w_{uv}<6\), hence \(w_{uv}\leq5\). The degree equation at \(u\) then implies

\[
w_{uv}=12-\sum_{z\ne u,v}w_{uz}
\geq12-5(n-2).
\tag{2}
\]

For \(n\leq10\), the uniform bounds are therefore

\[
-28\leq w_{uv}\leq5.
\tag{3}
\]

Consequently there are finitely many labeled central weighted graphs on at most ten vertices. For ten vertices, ignoring all degree and cut restrictions gives the crude upper bound \(34^{45}\). A symbolic edge may be a nonzero form that evaluates to zero centrally; retaining a separate present/absent flag for zero-weight edges changes this bound to \(35^{45}\). Thus central support-colored classes are finite as well.

The integer hypothesis is relevant. Bounded real or rational weights without a denominator bound do not form a finite set. In the retained frontier, integer coefficient vectors and the integer point

\[
q_0=(3,1,1,1,1)^T
\]

give integer central weights. The twist implementation explicitly rejects a compensation when its coefficient vector cannot be halved integrally; the other recorded moves use integer sums and differences of existing vectors and \(2r\).

The exceptional smaller completed graphs can be handled separately: on three vertices the degree equations force all three central edge weights to be \(6\); on two vertices they force the single weight to be \(12\). The pair-cut bound is not asserted for these cases.

## What central evaluation forgets

Write \(q=(r,a,b,d,e)^T\). On a fixed symbolic support with \(m\) edges, let \(C\in\mathbb Q^{m\times5}\) list all edge forms, so the edge-weight vector is \(Cq\). Let \(B\) be the unsigned vertex-edge incidence matrix of that support. Completed degree and central evaluation are the linear conditions

\[
BC=4\mathbf1 e_r^T,\qquad Cq_0=w,
\tag{4}
\]

where \(e_r=(1,0,0,0,0)^T\).

If \(C\) and \(C'\) have the same central weighted graph on this labeled support, then their difference satisfies

\[
B(C'-C)=0,\qquad (C'-C)q_0=0.
\tag{5}
\]

The vector space of such differences is naturally

\[
\ker B\otimes\ker(q_0^T),
\]

and has dimension

\[
4\bigl(m-\operatorname{rank}B\bigr).
\tag{6}
\]

For a connected support, \(\operatorname{rank}B=n\) when the support is nonbipartite and \(n-1\) when it is bipartite. Indeed a vector in the left nullspace must satisfy \(z_u+z_v=0\) along every edge; connectedness leaves one alternating degree of freedom in the bipartite case, while an odd cycle forces it to vanish.

The same loss of information is especially transparent in centered coordinates

\[
z_1=a-r/3,\quad z_2=b-r/3,\quad
z_3=d-r/3,\quad z_4=e-r/3.
\]

Every linear form with central value \(k\) can be written

\[
L(q)=\frac{k}{3}r+\sum_{j=1}^4p_jz_j.
\tag{7}
\]

Central evaluation retains \(k\) and discards all four slopes \(p_j\). Weighted degree requires the slopes to sum to zero around each vertex. The finitely many central classes thus do not bound symbolic coefficient size.

When the difference space in (6) is nonzero, rational directions can be cleared of denominators to give integer directions. Adding arbitrary integer multiples of one such direction preserves (4) and every strict central cut test. After excluding any values at which an intended nonzero edge form becomes identically zero, this already gives infinitely many centrally admissible symbolic lifts. This is a statement about the ambient state space, not about which lifts are reached by the recorded moves.

## Exact transport from an aligned repeat

Suppose two symbolic states have the same central support-colored graph, and fix an exact vertex alignment between them. Include all edges of this common symbolic support in the same order. Their form matrices are \(C,C'\).

Assume \(\operatorname{rank}C=5\). There is at most one matrix \(T\in\mathbb Q^{5\times5}\) such that

\[
C'=CT.
\tag{8}
\]

To find it, choose any nonsingular five-row minor of \(C\), solve the corresponding five-row equation, and check (8) on every remaining row. Equal central graphs alone do not imply that this last check succeeds: their slopes can differ in ways that are not one common parameter change.

If (8) succeeds and \(C'\) also has rank five, then \(T\) is invertible. Equations (4) imply

\[
Tq_0=q_0,\qquad e_r^TT=e_r^T.
\tag{9}
\]

For the first equality, \(C(Tq_0-q_0)=0\) and the full column rank is sufficient. For the second, apply the degree equation to (8):

\[
4\mathbf1 e_r^TT=BC'=4\mathbf1 e_r^T.
\]

In the centered coordinates \((r,z_1,z_2,z_3,z_4)\), every such transport has block form

\[
T\sim\begin{pmatrix}1&0\\0&S\end{pmatrix},
\qquad S\in\operatorname{GL}_4(\mathbb Q).
\tag{10}
\]

Equivalently, on normalized transition variables \(a/r,b/r,d/r,e/r\), it acts affinely about the common center \((1/3,1/3,1/3,1/3)\).

## Repeat-word theorem

Suppose a finite exact word of graph moves, ending with a vertex relabeling, sends \(C\) to \(CT\). Assume:

1. Every move in the word is defined by rational linear combinations of edge forms and \(r\), with its stated support and linear-identity conditions.
2. Every intermediate local gamma argument required by the word is strictly positive at \(q_0\), and the intermediate completed graphs obey the strict central cut condition.
3. \(T\) is invertible and satisfies (9).
4. If one requires the integer-coefficient search class, substitution by every power of \(T\) keeps all intermediate edge and compensation forms integral. It is sufficient that \(T\) is an integer matrix. More generally it is sufficient that \(T\) preserves a row lattice containing all intermediate forms.

Then the word can be repeated indefinitely. If its intermediate matrices are \(C_0=C,C_1,\ldots,C_\ell=CT\), its \(k\)-th repetition has intermediate matrices

\[
C_0T^k,C_1T^k,\ldots,C_\ell T^k.
\tag{11}
\]

**Proof.** Parameter substitution commutes with every indicated linear move formula and fixes \(r\). Invertibility of \(T\) preserves whether an edge form is identically zero, so symbolic support and all graph-separator conditions are unchanged. Every required local argument \(L\) has the same central value after substitution, since \(LT^kq_0=Lq_0\). The same calculation applies to every cut margin. Integer validity follows from assumption 4; in particular the implementation's halving test remains valid because each original half-compensation form remains integral. Thus the next copy of the same word is legal and has the asserted output. Induction proves (11). ∎

The integrality qualification should not be omitted for a rational transport. The period identity may permit rational coefficient forms even when the particular search implementation rejects them. A rational \(T\) that happens to send the first state to an integer state need not keep all later intermediate compensation forms integral.

Strict positivity at the one central point supplies an open parameter neighborhood for each finite iterate. It need not supply one fixed open neighborhood valid for all iterates. Nor does (9) imply preservation of the full positive product of two transition simplices. A unipotent transport can preserve the center while eventually taking every other point in some direction outside that cone.

## Why ten-vertex repeats supply reversible words

The retained output-10 continuation permits twists, four-star reflections, and contractions, with no insertion. A recorded path from its ten-vertex anchor to a ten-vertex state cannot contain a contraction. It therefore consists only of twists and reflections, both of which are involutions after their relevant labels are retained.

Consequently any two ten-vertex frontier states are connected by an exact reversible word: reverse the first recorded path back to the anchor, then follow the second recorded path, and finally apply the chosen central alignment. This is the word needed for the theorem above whenever the aligned endpoint forms admit (8).

The analogous assertion is not automatic for two nine-vertex states. Reversing a path from the ten-vertex anchor may require a star insertion, which is outside this no-insertion search class. For those states one needs an ancestor-to-descendant path with equal vertex counts, an explicitly found same-level connector, or a deliberately enlarged move class.

## Finite certificate of infinite order

If \(C\) has rank five and \(T\) has infinite order, then the matrices \(CT^k\) are all distinct. If two were equal, a left inverse of \(C\) would imply \(T^{i-j}=I\). They also give infinitely many weighted graph isomorphism classes: each fixed labeled graph has at most \(n!\) vertex relabelings.

A particularly transparent certificate is

\[
T=I+N,\qquad N\ne0,\qquad N^\nu=0.
\]

In characteristic zero,

\[
T^k=I+kN+\binom{k}{2}N^2+\cdots+
\binom{k}{\nu-1}N^{\nu-1},
\tag{12}
\]

so a nonidentity unipotent transport has infinite order. Full column rank of \(C\) implies \(CN^{\nu-1}\ne0\); at least one edge coefficient therefore grows as a nonconstant polynomial in \(k\). In the centered split (10), one can take \(\nu\leq4\).

There is also a complete bounded test for the order of a rational \(5\times5\) transport:

\[
T\text{ has finite order}\quad\Longleftrightarrow\quad T^{120}=I.
\tag{13}
\]

To prove the nontrivial implication, a finite-order rational matrix is diagonalizable over \(\mathbb C\), with roots of unity as eigenvalues. The order \(m\) of each eigenvalue must have cyclotomic degree \(\varphi(m)\leq5\). The possibilities are

\[
m\in\{1,2,3,4,5,6,8,10,12\},
\]

whose least common multiple is \(120\). Therefore every eigenvalue has order dividing \(120\), and diagonalizability gives \(T^{120}=I\). The reverse implication is immediate. The sharper four-dimensional split is compatible with the same list and bound.

Thus a successful repeat-word certificate with \(T^{120}\ne I\), together with the replay and integrality conditions above, proves that the symbolic orbit is infinite. It explains growth beyond a state cap without another graph-orbit expansion.

## Transport group and gamma bookkeeping

Finite order of each sampled transport does not prove that the group they generate is finite. Products of finite-order maps can have infinite order. Repeatedly testing individual maps therefore cannot replace a group argument. One useful sufficient criterion is that all generators preserve a common full-rank lattice and a positive-definite quadratic form. After choosing a lattice basis, integral matrices preserving that positive-definite form have bounded entries and hence form a finite group. Lattice preservation matters: rational orthogonal matrices can have infinite order.

The graph transport also carries a gamma cocycle. If a repeat word gives

\[
\mathcal P_C(q)=G(q)\mathcal P_C(Tq),
\]

then repetition gives

\[
\mathcal P_C(q)=
\left(\prod_{j=0}^{k-1}G(T^jq)\right)\mathcal P_C(T^kq).
\tag{14}
\]

At the fixed center, positivity and finiteness of the period imply \(G(q_0)=1\). This does not mean that the formal gamma counter vanishes or that \(G(q)\) is identically one.

A search quotient should therefore retain the transport and gamma action, not identify states merely because their central weighted graphs coincide. In particular, a parameter change on a two-transition family need not preserve the original positive summation domain or its multinomial weight. Equation (14) is a family relation; converting it into an all-index Martin identity requires the reconstruction measure to be treated as well.

## Gamma-one transport has a finite integer orbit

There is a stronger conclusion when the repeat word has an actual gamma-one period multiplier on an open neighborhood at a fixed dimension. It follows from [parameter-kernel rigidity](parameter-kernel-rigidity.md), independently of the proposed Mellin interpolation and saddle results.

Use centered fixed-\(r\) coordinates \(z\in\mathbb R^4\), so the aggregated edge weights are \(w+Az\), and the transport acts by \(z\mapsto Sz\). Suppose

\[
P(w+Az)=P(w+ASz)
\tag{15}
\]

on a neighborhood of the center where both ordinary integrals converge. A parameter-independent multiplier would also have to be one, by evaluating at the fixed center. Write

\[
H=\nabla_z^2\log P(w+Az)\big|_{z=0}.
\]

Then (15) implies \(S^THS=H\). The kernel theorem gives \(\ker H=\ker A\); more precisely, the Hessian \(K\) of the logarithmic period as a function of degree-preserving edge variations is positive definite on \(\operatorname{im}A\), and \(H=A^TKA\). Therefore

\[
(AS^j)^TK(AS^j)=H\qquad(j\geq0).
\tag{16}
\]

Each column of \(AS^j\) lies in the fixed space \(\operatorname{im}A\). Positive definiteness of \(K\) on this space makes every column uniformly bounded. If the iterated symbolic edge forms have integer coefficients, then these slope matrices lie in a fixed lattice; a fixed common denominator is sufficient as well. There are only finitely many possibilities for \(AS^j\). Their central values are fixed, so the remaining \(r\)-coefficients are determined and the full edge-form matrices \(CT^j\) also have only finitely many possibilities.

**Corollary.** A gamma-one repeat satisfying the central replay hypotheses and retaining integer coefficients cannot generate infinitely many distinct symbolic graph families. This remains true when the source parameter map is rank deficient: an infinite-order action confined to its invisible kernel does not generate new edge-form matrices.

If \(C\) has rank five, its fixed-dimension slope map has rank four. In this case \(H\) is positive definite, the matrices \(T^j\) themselves have only finitely many possibilities, and invertibility gives finite order. Consequently \(T^{120}=I\) by (13). One need not assume that \(T\) is integral: integrality of all \(CT^j\), together with a fixed rational left inverse of \(C\), supplies a uniform denominator bound for \(T^j\).

The same argument applies to a group of actual gamma-one transports fixing the same center, if its graph-form matrices stay in a fixed lattice. Every group element preserves the same logarithmic Hessian, so its effective graph-form orbit is finite. Finite order of sampled generators alone was insufficient; the common positive form and lattice condition supply the missing argument.

This is a necessary condition on an actual period identity, not a test that a formal counter has been evaluated correctly. A nonconstant gamma cocycle in (14) adds its logarithmic Hessian and need not preserve \(H\). Likewise, rational iterates with unbounded denominators need not form a finite orbit. No infinite-order repeat has been found in the retained frontier, and this corollary does not turn its unfinished search into an exhaustion result.

## Status

The bounds, transport criteria, replay theorem, and finite-order test above have complete elementary arguments. They are structural tools for the separate scan of the retained 10,001-state frontier. This note does not claim that an infinite-order transport has actually been found there, and it does not establish a new equality between the exceptional graphs.
