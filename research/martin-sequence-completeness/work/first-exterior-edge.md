# One-edge integration of the exterior polynomial

Research date: 2026-11-15. The twelve-variable exterior integral admits an exact one-edge beta integration. However, no choice of the eliminated edge on each side followed by an monomial birational change of the remaining projective variables identifies the two densities. The proof uses irreducibility of all forty-eight edge-face polynomials and their support counts. This is a new restricted obstruction, not a proof that the exterior integrals differ.

## Exact edge elimination

Write either [colored exterior polynomial](first-exterior-polynomial.md) as

\[
\Phi(s;q)=xA(y;q)+B(y;q),
\]

where \(x=s_e\) is any selected edge and \(y\) denotes the other eleven variables. The two factors have degrees five and six in \(y\). Their coefficients belong to \(K=\mathbb Q(q_{01},q_{0z},q_{1z})\). On the positive domain both are strictly positive.

Choose a projective gauge among the \(y\) variables. Direct beta integration gives

\[
\int_0^\infty\frac{x^{r-1}\,dx}{(Ax+B)^{2r}}
=\frac{\Gamma(r)^2}{\Gamma(2r)}(AB)^{-r}.
\tag{1}
\]

Thus the exterior integral, including its prefactor but with the common boundary factor \(q_{01}^{-r}\) suppressed, becomes

\[
\boxed{
\frac1{\Gamma(r)^{10}}
\int_{\mathbb P_{>0}^{10}}
\left(\frac{\prod_{j=1}^{11}y_j}{A(y;q)B(y;q)}\right)^r
\Omega_{\log}(y).
}
\tag{2}
\]

This removes one projective integration variable without introducing a sum. Every selected edge has this same normalization.

The corresponding exact constant-term identity is

\[
\operatorname{CT}_{x,y}
\left(\frac{(Ax+B)^2}{x\prod_jy_j}\right)^k
=\binom{2k}{k}\operatorname{CT}_{y}
\left(\frac{AB}{\prod_jy_j}\right)^k.
\tag{3}
\]

Indeed, exactly \(k\) of the \(2k\) selected factors must supply \(Ax\). Equation (3) is symbolic for every nonnegative integer \(k\); no additional auxiliary coefficient has been evaluated.

## Irreducibility from support exchange

Let \(P\in K[y_1,\ldots,y_N]\) be homogeneous and multiaffine. Form a graph on its variable indices by joining \(i,j\) whenever two supported monomials differ by exchanging \(y_i\) for \(y_j\).

**Lemma.** If this exchange graph is connected and \(N\geq2\), then \(P\) is irreducible over \(K\), up to a nonzero scalar.

**Proof.** In a factorization \(P=FG\), each variable occurs in at most one factor because \(\deg_{y_i}P\leq1\). Homogeneity permits homogeneous factors. Thus a nontrivial factorization partitions the variables, and every supported monomial has the same total degree in each part. A single exchange across two parts would violate that degree constraint. Hence every exchange edge stays inside one part. Connectedness leaves only one nonconstant factor. ∎

Apply this to \(A\) and \(B\) for every edge. In each graph, the three distance colors have disjoint edge supports, so a monomial coefficient is one of the three nonzero elements \(q_{ij}\). Their union is the correct support over \(K\). The [exact certificate](first-exterior-edge.json) gives a ten-edge spanning tree of the exchange graph for each of the forty-eight factors; every tree edge includes its two witnessing supported monomials. All eleven remaining variables are connected in every case.

Consequently every \(A\) and every \(B\) is irreducible over \(K\). There is no need to assume a matroid representation or perform a symbolic factorization in fifteen variables.

## Exclusion after one beta integration

Suppose that, after selecting one edge on each side, a monomial birational projective substitution identifies the two densities in (2) for every \(r\). Its coefficients may depend rationally and positively on the boundary distances. A permutation of the distance colors is also allowed.

After fixing one remaining edge variable, this substitution is an automorphism of a ten-variable Laurent polynomial ring over \(K\). Comparing two values of \(r\) forces equality of the two potentials, up to any explicitly common boundary scalar. Thus the two products \(A B\) must agree under this automorphism up to a Laurent monomial unit.

Dehomogenizing an irreducible homogeneous factor at a variable does not create a factorization; rehomogenizing any proposed factorization would contradict the lemma. Localization at the coordinate variables preserves irreducibility, since these factors have hundreds of monomials and are not coordinate variables. Unique factorization therefore matches the two irreducible factors, possibly interchanging \(A\) and \(B\).

A monomial birational substitution preserves the number of supported monomials in each factor. The projective gauge does not merge supported monomials, because all monomials of each original factor have one fixed degree. It follows that a necessary condition is equality of the unordered pair

\[
\{\#\operatorname{supp}A,\#\operatorname{supp}B\}.
\tag{4}
\]

But the two faces partition the original forest support. For **every** source edge their support counts sum to \(482\), whereas for **every** target edge they sum to \(485\). Equation (4) is therefore impossible for all \(12\times12\) edge choices, without any enumeration of monomial coordinate maps.

This excludes a useful enlarged class beyond the direct monomial-density obstruction: an exact beta integration may be performed first. It does not exclude a nonmonomial rational change, a second integration with a nontrivial kernel, a parameter-dependent integral identity, or equality after the remaining integrations.

## Exact second-edge kernel

The next integration is also explicit, but retains a nontrivial kernel. For two selected edges write

\[
\Phi(x,y,w;q)=\alpha xy+\beta x+\gamma y+\delta,
\]

where the four coefficients are functions of the ten remaining variables \(w\) and the boundary distances. Suppose they are positive on the chosen domain, and put \(\zeta=\alpha\delta/(\beta\gamma)>0\). Two consecutive Euler integrals give

\[
\begin{aligned}
&\int_0^\infty\!\int_0^\infty
\frac{x^{r-1}y^{r-1}\,dx\,dy}
{(\alpha xy+\beta x+\gamma y+\delta)^{2r}}\\
&\qquad=
\left[\frac{\Gamma(r)^2}{\Gamma(2r)}\right]^2
(\beta\gamma)^{-r}
{}_2F_1(r,r;2r;1-\zeta).
\end{aligned}
\tag{5}
\]

For completeness, first integrate \(x\), obtaining

\[
\frac{\Gamma(r)^2}{\Gamma(2r)}
\bigl[(\alpha y+\beta)(\gamma y+\delta)\bigr]^{-r}.
\]

Then set \(y=\delta t/\gamma\) and \(u=t/(1+t)\). The remaining integral becomes

\[
(\beta\gamma)^{-r}
\int_0^1u^{r-1}(1-u)^{r-1}
\bigl[1-(1-\zeta)u\bigr]^{-r}\,du,
\]

which is the defining Euler integral on the right of (5). No analytic continuation is needed for \(r,\zeta>0\).

Accordingly the original exterior, with the common \(q_{01}^{-r}\) factor suppressed, is

\[
\frac1{\Gamma(2r)\Gamma(r)^8}
\int_{\mathbb P_{>0}^{9}}
\left(\frac{\prod_jw_j}{\beta\gamma}\right)^r
{}_2F_1(r,r;2r;1-\zeta)\,\Omega_{\log}(w).
\tag{6}
\]

The corresponding partial constant term is the exact finite expression

\[
[x^ky^k]\Phi^{2k}
=(2k)!\sum_{j=0}^k
\frac{(\alpha\delta)^j(\beta\gamma)^{k-j}}
{(j!)^2((k-j)!)^2}.
\tag{7}
\]

Thus a second elimination does not justify replacing the result by another bare equal-exponent graph polynomial. Its hypergeometric kernel, or equivalently the two-product sum (7), must be transformed together with the remaining measure. The [earlier two-edge criterion](two-edge-mutation.md) classifies equality of (7) before the remaining diagonal: its unordered coefficient-product pair must agree. That earlier computation concerned the original sixteen-edge decompletions; it is not an exhaustive comparison of the present colored exterior polynomials. No such new pair census is performed here.

## Artifact and continuation

The [script](first_exterior_edge.py) reads only the previously saved colored forest supports and retains their hash. It constructs support exchanges, records spanning-tree witnesses for all forty-eight connected graphs, and retains every edge-face count. Its exploratory support calculation took about \(0.08\) seconds. No Martin invariant, numerical integral, optimizer, or higher exterior coefficient is computed.

The next constructive target is consequently a change using additions, or an integration identity that changes the factorization structure in (2). The decorated electrical coordinates in [the Dirichlet note](first-exterior-dirichlet.md) provide explicit additions and their exact measure factors; merely deleting one edge and rescaling the rest cannot suffice.

Reproduction command:

    uv run research/martin-sequence-completeness/work/first_exterior_edge.py
