# Multivariate Lucas independence and finite frame rigidity

Research date: 2026-11-15. A finite constant-coefficient relation between pure multivariate Laurent constant-term families can only identify families that already agree at every nonnegative index. Consequently, for same-size one-transition cores, equality of the two full \(S_3\)-symmetrizations is equivalent to equality under one fixed parameter permutation. The same conclusion holds for the standard finite frame group of any number of independent transitions. It does not apply to the outer transition sum over all parameter compositions at fixed total degree.

This is a discrete result. An integer Martin certificate needs no period interpolation. Applying it to a Gamma-one period identity still requires the analytic transfer premise. This extends the one-variable argument in [Lucas linear independence](lucas-linear-independence.md), without using its meromorphic interpolation statement.

## Constant-coefficient theorem

For each \(i\), let \(Z_{i1},\ldots,Z_{id}\) be fixed integer Laurent polynomials, and set

\[
A_i(x)=\operatorname{CT}\prod_{j=1}^d Z_{ij}^{x_j},
\qquad x\in\mathbb Z_{\geq0}^d.
\tag{1}
\]

The Laurent variables may differ between families. In every case \(A_i(0)=1\). A **full family** means the entire function in (1), including boundary indices.

Let \(C\subset\mathbb R_{>0}^d\) be a nonempty open cone, and let

\[
D=C\cap\mathbb Z_{>0}^d\cap\{x:\|x\|>R\}
\tag{2}
\]

for a fixed \(R\geq0\). Openness is in the full ambient dimension; convexity is unnecessary.

**Theorem.** If the full families \(A_1,\ldots,A_N\) are pairwise distinct and none vanishes identically on \(D\), their restrictions to \(D\) are linearly independent over \(\mathbb Q\).

**Proof.** For fixed \(h,u\in\mathbb Z_{\geq0}^d\) and all sufficiently large primes \(p\), Frobenius gives

\[
A_i(ph+u)\equiv A_i(h)A_i(u)\pmod p.
\tag{3}
\]

Indeed, modulo \(p\), the factor with exponents \(ph\) is a Laurent polynomial in the \(p\)-th powers of the variables. The factor with exponents \(u\) has fixed finite support. Once \(p\) exceeds every absolute exponent coordinate in this support, its only exponent vector divisible coordinatewise by \(p\) is zero. Taking the constant term proves (3). The prime bound may depend on \(u\); no uniform digit hypothesis is needed.

Suppose a nonzero relation exists on \(D\), and choose one of minimal support:

\[
\sum_{i=1}^k c_iA_i(h)=0\quad(h\in D),\qquad c_i\in\mathbb Z\setminus\{0\}.
\tag{4}
\]

Its support has at least two terms by the nonvanishing assumption. Fix arbitrary \(u\in\mathbb Z_{\geq0}^d\). For every fixed \(h\in D\), openness and conicity imply \(ph+u\in D\) for all sufficiently large \(p\): the directions \(h+u/p\) converge to \(h\). Evaluate (4) there and use (3). The fixed integer \(\sum_i c_iA_i(h)A_i(u)\) is divisible by infinitely many primes, so it is zero. Subtracting \(A_1(u)\) times (4) gives

\[
\sum_{i=2}^k c_i\bigl(A_i(u)-A_1(u)\bigr)A_i(h)=0\quad(h\in D).
\]

Minimality forces every displayed coefficient to vanish. Since \(u\) was arbitrary, all families in the support agree on their full domain, contrary to distinctness. ∎

Thus, after grouping identical full families, any finite constant-coefficient relation on \(D\) is exactly cancellation of coefficients within those groups. The theorem requires each family to be nonzero somewhere on the common cone, not pointwise nonvanishing there.

## Rational-function extension

**Proposition.** Suppose, more strongly, each \(A_i(x)\) is nonzero at every sufficiently large integer point of \(C\). Then distinct full families are linearly independent over \(\mathbb Q(x_1,\ldots,x_d)\), with relations interpreted on the eventual integer cone wherever their coefficients are defined.

**Proof.** Clear denominators in a proposed relation, obtaining polynomial coefficients \(P_i\in\mathbb Z[x]\). To handle possible poles explicitly, let \(Q\) be a common nonzero polynomial denominator and \(Q_D\) its highest homogeneous part. Choose a smaller open angular cone \(C'\subset C\) with closure of its direction set compact in \(C\), on which \(|Q_D|\) is bounded away from zero. Such a cone exists because a nonzero polynomial cannot vanish on an open set. Above a sufficiently large radius the leading homogeneous term dominates uniformly, so \(Q\) has no zeros on \(C'\). Pointwise nonvanishing of all the \(A_i\) survives this restriction.

Write \(D'\) for a sufficiently truncated integer cone inside \(C'\). For fixed \(u,h\in D'\), evaluate the cleared relation at \(ph+u\). In addition to (3), use \(P_i(ph+u)\equiv P_i(u)\pmod p\). Infinitely many primes give the exact relation

\[
\sum_i P_i(u)A_i(u)A_i(h)=0\quad(h\in D').
\]

The constant-coefficient theorem implies \(P_i(u)A_i(u)=0\) for every \(i\). Hence \(P_i(u)=0\) for all \(u\in D'\).

The integer points of \(D'\) are Zariski dense. To see this directly, choose \(d\) linearly independent integer vectors sufficiently close to a single interior direction that their positive hull lies in \(C'\). Their positive integer combinations with all coefficients sufficiently large form an invertible linear image of an integer grid inside \(D'\). Iterating the univariate root bound shows that a polynomial vanishing on this grid is zero. Thus every \(P_i=0\). ∎

The stronger nonvanishing hypothesis matters. The pure family

\[
A(a,b)=\operatorname{CT}z^{a-b}=\mathbf 1_{a=b}
\]

is nonzero at arbitrarily large positive indices, but satisfies \((a-b)A(a,b)=0\). This does not contradict the constant-coefficient theorem. The finite-frame application below uses that theorem and does not need the rational-function extension.

## Finite orbit consequence

Let a finite group \(H\) permute the \(d\) parameter coordinates. Suppose all full families appearing in the two orbits \(A_1\circ\sigma\) and \(A_2\circ\sigma\), \(\sigma\in H\), are nonzero somewhere on the same eventual cone \(D\). Then

\[
\sum_{\sigma\in H}A_1(\sigma x)
=\sum_{\sigma\in H}A_2(\sigma x)\quad(x\in D)
\tag{5}
\]

holds if and only if there is a single \(\pi\in H\) such that

\[
A_1(x)=A_2(\pi x)\quad\text{for every }x\in\mathbb Z_{\geq0}^d.
\tag{6}
\]

For the forward implication, group the finite relation (5) by identical full families. The theorem makes the multiplicity of each class the same on both sides. The class of \(A_1\) occurs on the left, so it occurs as \(A_2\circ\pi\) on the right. Conversely, (6) reindexes the group sum. Stabilizers merely repeat identical terms and cause no exception.

With \(H\) trivial, this also proves a cone-to-boundary identity principle: equality of two nonzero pure families on an eventual open integer cone forces equality at every nonnegative index.

## One-transition Martin consequence

For a standard one-transition core \(K_\nu(a,b,c)\) on \(n\) vertices, set \(m=2n-4\) and \(r=a+b+c\). Its three unit corners are completed four-regular graphs. Decomplete all corners at the same retained vertex, and take three disjoint colored copies of their \(m\) labelled edges on the common vertex set. Let \(T_\nu\) be the spanning-tree polynomial of the colored union. As established in [colored constant term and corner positivity](multivariate-core-gamma-rigidity.md),

\[
Z_{\nu,j}=\frac{T_\nu^2}{\prod_{e\text{ of color }j}z_e},\qquad
A_\nu(a,b,c)=\operatorname{CT}\prod_j Z_{\nu,j}^{x_j},
\]

and the tree-partition coefficient formula gives

\[
M(K_\nu(a,b,c))
=\frac{(a!b!c!)^m}{(2r)!}\,A_\nu(a,b,c),\qquad r>0.
\tag{7}
\]

For a nonunit primitive starting graph, every one-transition corner is four-edge-connected and has positive Martin invariant, even when its ordinary period diverges. Thus each \(Z_{\nu,j}\) has a positive constant coefficient. All its Laurent coefficients are nonnegative, so

\[
A_\nu(x)\geq\prod_j A_\nu(e_j)^{x_j}>0.
\tag{8}
\]

For two cores with the same number \(n\) of vertices, the factor in (7) is common and invariant under \(S_3\). Therefore an identity

\[
\sum_{\sigma\in S_3}M(K_1(\sigma x))
=\sum_{\sigma\in S_3}M(K_2(\sigma x))
\tag{9}
\]

on any eventual open positive integer cone is equivalent to

\[
M(K_1(x))=M(K_2(\pi x))
\tag{10}
\]

for one fixed \(\pi\in S_3\) and every nonnegative integer triple \(x\) with \(r>0\). In particular, a finite symmetrized identity is not a weaker alternative to a fixed-permutation identity for the remaining one-core candidate.

The boundary assertion in (10) is unconditional for an **integer Martin certificate**: a chain of valid Martin identities with nonnegative integral edge multiplicities and cancelling factorial factors on an open integer cone suffices. No finite boundary period is required. An integer-coefficient Gamma-one **period** chain with signed intermediate weights is different: it still needs the analytic transfer premise to produce interior Martin equality. Lattice integrality alone does not assign Martin values to signed intermediate graphs.

## Independent-transition frame consequence

Now remove \(p\) independent vertices, each with four distinct unit spokes, from a primitive completed four-regular graph. Suppose \(n\geq3\) vertices remain. Index the \(q=3^p\) joint smoothing corners by \(\alpha\in\{1,2,3\}^p\). Introduce independent nonnegative corner multiplicities \(t_\alpha\), with \(r=\sum_\alpha t_\alpha\). The usual triple of parameters at removed vertex \(j\) is the marginal

\[
x_{j,k}=\sum_{\alpha:\alpha_j=k}t_\alpha,
\qquad \sum_kx_{j,k}=r.
\tag{11}
\]

Every nonnegative integer collection of such marginals has an integer realization \(t\): for each row, list its \(r\) matching labels with the prescribed multiplicities, align the lists, and count the resulting joint labels. Positive real marginals have a strictly positive realization \(t_\alpha=r\prod_j(x_{j,\alpha_j}/r)\), so an open positive marginal cone has a nonempty open preimage in corner coordinates.

Use all \(q\) corners as colors in the same tree-polynomial construction. With \(m=2n-4\), it gives pure CT families and the common normalization

\[
M(K_\nu(x(t)))
=\frac{\prod_\alpha(t_\alpha!)^m}{(2r)!}\,A_\nu(t).
\tag{12}
\]

The standard frame group \(H=S_3^p\rtimes S_p=S_3\wr S_p\) permutes the joint corner labels. Hence the factor in (12) is frame invariant.

The required nonzero-family condition holds on the full positive corner cone, even though some individual corners may have zero invariant. At the central point \(t_\alpha=1\), every marginal entry is \(r/3\), where \(r=3^p\). To check positivity, consider a nontrivial cut of the retained vertices with at least two vertices on each side. Let \(B\) count surviving original crossing edges, \(h\) count removed vertices with a \(1/3\) neighbor split, and \(k\) count removed vertices with a \(2/2\) split. Independence of the removed vertices lets us place each on the better side separately. The resulting original cut has size

\[
q_0=B+h+2k\geq6,
\qquad q_0\geq2k.
\]

The central core cut divided by \(r\) is

\[
B+h+\frac{4k}{3}
=q_0-\frac{2k}{3}
\geq\max(6,2k)-\frac{2k}{3}\geq4.
\tag{13}
\]

Singleton cuts have size \(4r\) by regularity. Thus this core is \(4r\)-edge-connected. The supplied source's [Martin lower bound, `thm:martin-min`](../input/arxiv-2304.05299v2/source/main.tex) gives a strictly positive invariant, so \(A_\nu(\mathbf1)>0\). Equation (3) also gives \(A_\nu(\ell\mathbf1)\equiv A_\nu(\mathbf1)\pmod\ell\) for primes \(\ell\); therefore the family is nonzero arbitrarily far out in the positive cone. Every frame fixes \(\mathbf1\). This argument uses only integer graphs, and does not assert strict ordinary convergence at the central point.

It follows that an all-parameter frame-symmetrized Martin identity between two same-size independent-transition core families forces one fixed frame identity. More generally, the same implication holds on any eventual open cone on which every orbit family is nonzero somewhere. The full-family conclusion then extends to all nonnegative \(t\), and the integer realization of (11) extends it to every standard nonnegative marginal tuple. The converse follows by reindexing the frame group.

The [unit-corner obstruction](double-transition-corner-martin.md) excludes every fixed frame for the standard \(P_{8,31}/P_{8,35}\) independent-transition families with \(p\geq2\). On both graphs only \(p=2,3\) are possible. Consequently a full finite frame symmetrization cannot rescue those pointwise Martin identities. The purely discrete assertion needs no analytic transfer; the analogous exclusion for a period certificate retains the explicit transfer premise of that note.

## Scope of the obstruction

The finite-orbit argument has a fixed finite number of terms, evaluated at fixed coordinate permutations of the same parameter vector, and a common factorial normalization. It does not apply to the reconstruction sum over all \(a+b+c=r\), or over several such compositions. In that outer sum the index set varies with \(r\), distinct terms sample different parameter vectors, and factorial weights remain inside the sum. A nontermwise identity after that summation is still a separate route. Neither the discrete theorem nor its period-transfer application establishes independence or inequality of numerical period values at the physical dimension.
