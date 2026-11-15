# Chamber continuation for weighted-core certificates

Research date: 2026-11-15. Status: proposed deduction, pending independent review. This enlarges the usable certificate domain. A symbolic core identity need only hold on one open positive parameter chamber to prove an identity of the original periods and all original Martin terms. It need not be a direct combinatorial identity on every integer parameter triple.

## Chamber principle

Let \(G_1,G_2\) be admissible simple four-regular graphs with at least six vertices. Fix removed vertices \(u_1,u_2\), and use the weighted core periods

\[
\mathcal C_{G_i,u_i}^{(k)}(a,b,c),\qquad
a+b+c=k,\quad D=4k,
\]

defined in [the direct integral proof](star-triangle-period.md).

Suppose there is a nonempty open homogeneous cone

\[
\mathcal U\subset\{(a,b,c)\in\mathbb R_{>0}^3\}
\]

and a fixed permutation \(\sigma\in S_3\) with the following property: a symbolic chain of valid weighted-integral identities proves

\[
\mathcal C_{G_1,u_1}^{(k)}(a,b,c)
=
\mathcal C_{G_2,u_2}^{(k)}(a_{\sigma(1)},a_{\sigma(2)},a_{\sigma(3)})
\tag{1}
\]

for every \((a,b,c)\in\mathcal U\) with \(a+b+c=k\), for each positive integer \(k\). Every local gamma factor must cancel, and the local and global convergence hypotheses must hold on that chamber.

Then the original graphs have equal periods in every dimension \(4k\), equal full positive Mellin families, and equal complete Martin sequences.

**Proof.** For fixed \(k\), both core functions are holomorphic on the connected tube

\[
\mathcal T_k=\{(a,b)\in\mathbb C^2:
\Re a>0,\ \Re b>0,\ \Re(k-a-b)>0\}.
\]

This is the positive-core convergence lemma. Homogeneity and openness make \(\mathcal U\cap\{a+b+c=k\}\) a nonempty open subset of the real two-dimensional simplex. The identity theorem extends (1) from that real open subset to all of \(\mathcal T_k\): locally one can apply the one-variable identity theorem in each coordinate successively, and connectedness then gives the global continuation.

The symmetric Barnes reconstruction contour lies in \(\mathcal T_k\). Inserting the continued identity and permuting its parameters gives

\[
\mathcal P_k(G_1)=\mathcal P_k(G_2)\qquad(k=1,2,\ldots).
\]

The [integer dimension criterion](dimensional-lift.md) gives the full positive Mellin-family and Martin-sequence equalities. Its graph-size recovery covers unequal endpoint sizes. At \(k=1\), the original physical periods agree directly. ∎

The last Martin implication invokes the proposed Mellin-pole argument from that criterion, but does not assume the original numerical-period converse. The stronger input is an identity in every positive integer dimension.

## Larger initial-core convergence tube

The initial weighted cores converge on a larger domain than the positive transition simplex. For fixed \(k>0\), define

\[
\mathcal V_k=\{a+b+c=k:
\Re(a+b)>0,\ \Re(a+c)>0,\ \Re(b+c)>0\}.
\tag{2}
\]

Equivalently, \(\Re a,\Re b,\Re c<k\). This is a connected convex tube containing the positive-real-part tube, and it allows one parameter to be negative.

The original cut proof still applies. After replacing a cut by its complement, it contains zero, one, or two neighbors of the removed vertex. In the first two cases its exponent is at least \(6k\). In the last case its exponent is at least \(4k+2(k-z)\), where \(z\) is one of \(a,b,c\). Condition (2) makes the real part of \(k-z\) positive. Individual transition edges may therefore be numerators, while every nontrivial completed cut remains strict. The core period is holomorphic on \(\mathcal V_k\).

Consequently a gamma-one fixed-target identity proved on any nonempty real open part of \(\mathcal V_k\), for every positive integer \(k\), extends to the positive Barnes tube and proves the original period and Martin identities. The starting chamber need not have \(a,b,c>0\).

One useful fresh cone is

\[
a=-x,\qquad b=x+y,\qquad c=x+z,\qquad x,y,z>0.
\]

Here \(r=a+b+c=x+y+z\), and an old edge coefficient triple transforms as

\[
(A,B,C)\longmapsto(-A+B+C,\ B,\ C).
\]

The regular and half-degree forms remain \((4,4,4)\) and \((2,2,2)\). This permits a new search starting from the transformed initial core with gamma potential zero. It does not automatically validate old paths whose star arguments or intermediate cuts required \(a>0\).

## Search consequence

Earlier symbolic searches required all edge forms to be nonnegative on the full cone \(a,b,c\geq0\). This can be unnecessarily restrictive. For the ordered chamber \(a>b>c>0\), introduce

\[
x=a-b,\qquad y=b-c,\qquad z=c.
\]

Then

\[
a=x+y+z,\qquad b=y+z,\qquad c=z,\qquad
r=a+b+c=x+2y+3z.
\]

A coefficient triple \((A,B,C)\) in \(a,b,c\) becomes

\[
(A,\ A+B,\ A+B+C)
\tag{3}
\]

in \(x,y,z\). Thus nonnegative triples in the new coordinates allow some old forms with negative coefficients, such as \(a-b\), while retaining positivity throughout the chamber. The regular degree vector becomes \((4,8,12)\), and the half-degree vector for star–triangle operations becomes \((2,4,6)\).

A finite chain with positive star/triangle gamma arguments and strict cut inequalities in these coordinates proves (1) on the chamber. It is not necessary to find separate chains for the other five orderings of \(a,b,c\). Analytic continuation supplies the rest of the positive parameter tube.

This principle applies only after the actual local identities and convergence conditions have been established. A graph move valid at a few numerical points, a noncanceling multiplier, or a formally zero gamma argument does not suffice.

The initial [bounded experiment](ordered-cone-search.md) applies this coordinate method to the remaining \(31/35\) pair. It finds no connection at the specified bounds. Partial insertion does produce 384 chamber-dependent states among 436 states at maximum ten vertices, so the coordinate change genuinely extends the previous full-cone search class. These negative bounded results do not limit the analytic continuation theorem.

## Boundary distinction

The chamber principle proves the all-index identity of the **original completed graphs**. The larger tube also covers a triple with exactly one zero parameter and the other two positive: every pair sum is still positive. A fixed-target core identity continued to this point, followed by the even-degree criterion below, proves its pointwise Martin identity when the remaining parameters are integers.

Triples with two zero parameters can fall outside the strict convergence domain, even though their combinatorial Martin invariants remain well defined. No general limiting argument for those potentially divergent corners has been supplied. A particular corner whose core is independently known to satisfy the strict cut criterion can instead be treated directly.

This distinction does not obstruct the original objective. Barnes reconstruction uses strictly positive real parts, and the original graphs satisfy the strict convergence hypotheses needed by the integer dimension criterion. It avoids any need to infer missing boundary terms of the first-transition sum individually.

## Barnes-compatible parameter change

**Subsequent restriction.** The [endpoint-domain theorem](core-gamma-domain.md) shows that an actual Barnes-compatible linear identity between these standard first-transition cores forces the parameter map to be a permutation. The formal calculation below remains a sufficient change-of-variables criterion, but its nonpermutation examples cannot be realized by the stated positive core periods. The obstruction uses the larger tube's finite positive values on a single-zero face.

The target parameter map need not be a permutation. Let \(T\) be an invertible real \(3\times3\) matrix preserving the parameter sum,

\[
(1,1,1)T=(1,1,1),\qquad
\alpha' =T\alpha,\quad \alpha=(a,b,c)^{\mathsf T}.
\]

Suppose a nonempty open homogeneous cone has both \(\alpha>0\) and \(T\alpha>0\). Write

\[
W_k(\alpha)=
\frac{\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2}{\Gamma(k)^4},
\qquad a+b+c=k.
\]

A sufficient core identity for equality of the original periods is

\[
\mathcal C_1^{(k)}(\alpha)
=|\det T|\,
\frac{W_k(T\alpha)}{W_k(\alpha)}
\mathcal C_2^{(k)}(T\alpha)
\tag{4}
\]

on that open cone, for every positive integer \(k\), with all local integral steps justified there.

To prove this, extend (4) holomorphically to the intersection tube \(\Re\alpha>0,\ T\Re\alpha>0\). Choose a Barnes contour through any real point \(\sigma\) of this intersection with sum \(k\). The four-star formula and its absolute-interchange proof work on any such positive contour, not only on the symmetric one. The linear map \(T\) takes the complete imaginary two-plane onto itself and sends this contour to the contour through \(T\sigma\). Its two-dimensional absolute Jacobian is \(|\det T|\): the third direction, the sum coordinate, is fixed. Substituting (4) therefore turns the first Barnes integral exactly into the second.

Equality in every integer dimension again gives the full original Martin identity by the integer-dimension criterion. No bijection of the finite integer transition simplex is required.

For an integer unimodular \(T\), only the gamma-weight ratio remains. For example,

\[
(a,b,c)\longmapsto(a-b,\ b,\ b+c)
\]

preserves the sum and has determinant one; it maps \(a>b>0,c>0\) into positive parameters. On the ordered coordinates \(a=x+y+z,b=y+z,c=z\), its target arguments are \(x,y+z,y+2z\), all positive.

In a search whose stored gamma potential satisfies \(\mathcal P_{\rm state}=F(\alpha)\mathcal C_1(\alpha)\), an endpoint isomorphic to \(\mathcal C_2(T\alpha)\) should therefore be accepted when

\[
F(\alpha)=
\frac{W_k(\alpha)}{|\det T|\,W_k(T\alpha)}.
\tag{5}
\]

For unimodular \(T\), the target gamma counter is twice the multiset of old parameter forms minus twice the multiset of new parameter forms. Requiring an empty counter only tests the permutation special case.

This formally enlarges the algebraic target. The subsequent endpoint-domain theorem proves that no nonpermutation instance can be an actual identity for these standard core endpoints.

Within the integer-form search class, the gamma potential gives a finite target filter without guessing matrices \(T\). In a chosen independent coordinate basis, let \(O_L\) count occurrences of a form \(L\) among the three old parameters, and let \(F_L\) be the stored gamma exponent of \(L\). Define

\[
N_L=O_L-\frac12F_L.
\]

For a determinant-one-in-absolute-value certificate, the \(N_L\) must be nonnegative integers with total three. They determine the multiset of target parameter forms. Check that these forms sum to the old parameter sum, are linearly independent, and have the same absolute determinant as the old three forms. Their at most six assignments to \(a',b',c'\) then give all target graphs to test.

The [gamma uniqueness argument](signed-period-move.md) shows why hidden identities among homogeneous gamma factors cannot invalidate this filter: choose a generic positive integer direction in the common chamber and use consecutive-integer gamma ratios. The same argument forces a constant Jacobian factor to have absolute value one when the local certificate contains only such gamma factors.

There is an additional restriction in the original full positive cone with direct coordinates \(a,b,c\). If all local gamma arguments have nonnegative integer coefficients there, every recovered target form has the same property. Three independent such forms summing to \(a+b+c\) must just be its three individual parameters. Thus a nonpermutation Barnes target requires chamber-dependent gamma arguments (or another local factor class); merely allowing negative residual graph edges while keeping all star arguments positive on the full cone does not suffice.

## Even-degree extension

For completeness, the integer dimension criterion extends to primitive even-regular graphs. This explains what can also be concluded about nonnegative integer core triples with all three pair sums positive.

Let \(Q\) be a loopless \(2h\)-regular multigraph with \(n\) vertices, \(h\geq2\), and every nontrivial edge cut larger than \(2h\). Keep its parallel edges distinct. Its decompletion has

\[
m=h(n-2)
\]

edges. In dimension \(D=2hs\), give each edge exponent \(s\). For positive integer \(s\), its normalized period is

\[
\mathcal J_Q(s)=
\frac{\Gamma(hs)}{\Gamma(s)^m}\,
\mathcal I_Q(s),\qquad
\mathcal I_Q(s)=
\int\Omega\,\frac{\prod_e x_e^{(h-1)s-1}}{\Psi_{Q\setminus v}^{hs}}.
\tag{6}
\]

In the gauge \(x_{e_0}=1\), this is the Mellin integral of the positive Laurent polynomial

\[
\mathcal F_Q(x)
=\frac{\Psi_{Q\setminus v}(x,1)^h}
{\prod_{e\ne e_0}x_e^{h-1}}.
\]

Convergence at \(s=1\) puts the origin inside its Newton polytope; thus \(\mathcal I_Q(s)\) exists for every \(s>0\). The source spanning-tree partition theorem gives

\[
M(Q^{[r]})
=\frac{(r!)^m}{(hr)!}\operatorname{CT}\mathcal F_Q^r.
\tag{7}
\]

Indeed, the tree polynomial of the \(r\)-fold edge duplication is obtained by replacing each edge variable by the sum of its \(r\) copies. Extracting one copy of every duplicated edge introduces \((r!)^m\). Complementing tree monomials converts the target powers \(r\) to \((h-1)r\), which are precisely the constant-term condition in (7). This is the general \(2h\)-regular version of the supplied Panzer–Yeats coefficient theorem.

For two such graphs of the same \(h\) and \(n\), equality of \(\mathcal J_Q(s)\) at every positive integer \(s\) cancels the common gamma prefactor in (6). Compact moment determinacy then gives equality of the whole \(\mathcal I_Q\) families. The proposed Mellin-pole formula and (7) give equality of all Martin terms.

The corresponding signed interpolation is

\[
\mathcal J_Q(0)=\frac{\mathcal H_Q}{h},\qquad
M(Q^{[r]})
=(-1)^{(h+m)r}
\frac{\mathcal J_Q(-r)}{\mathcal J_Q(0)}.
\tag{8}
\]

The sign follows from \(\Gamma(-hr+h\epsilon)\) and \(\Gamma(-r+\epsilon)^{-m}\). It is always positive in the four-regular case \(h=2\), and also for the transition cores below, where \(h\) is even.

In particular, fix nonnegative integers \(a,b,c\) with all three pair sums positive and sum \(r_0\). Each core \(K_{G,u}(a,b,c)\) is a primitive \(4r_0\)-regular multigraph by the larger-tube lemma, so take \(h=2r_0\). Omit any zero edge bundles. A continued core identity evaluated at \((sa,sb,sc)\) in dimension \(4r_0s\) supplies exactly the integer-dimensional hypothesis for these two fixed multigraphs. Hence, when the cores have the same vertex count, it proves their pointwise Martin equality as well as all their duplication identities. Potentially divergent corner triples remain outside this argument.
