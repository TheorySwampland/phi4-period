# Closed grouped transport for the sixth modular edge

Status: a closed 27-state sixth-edge connection with specified finite-path initial framing and an inherited graph endpoint. Its generic 17-factor closure and cancellations are exact algebra. Independent canonical tangential endpoint transport remains open: analytic convergence is not used to discard any motivic boundary coefficient. The construction has not reached $D_{11}$ or computed the full constant cosmic-Galois orbit. The new derivation awaits independent review.

Prepared 2026-11-15 after reading `ENTRY.md` in full and inspecting the authoritative current worktree. The existing forest data, fifth-edge identity and $D_{11}$ algebra were not recomputed.

## Result and scope

Put $t=\alpha_6$. Let $\mathcal F_5(t)=\mathcal F_p+\mathcal F_q+\mathcal F_r$ be the complete fifth-edge fibre defined by equation (6) of [modular-next-block.md](modular-next-block.md). Its normalization is

$$
N(t)=\rho(t)\mathcal F_5(t),\qquad
\rho=r_{(1)}q_{(0)}-q_{(1)}r_{(0)}=F_{07}F_{03}(t).
\tag{1}
$$

Subscripts in parentheses denote coefficients in $\alpha_5$, while the $F$ labels refer to [the exact generic factor inventory](modular-sixth-extended-inventory.json). Write

$$
F_{03}(t)=c_1t+c_0,\qquad D_6=F_{07}c_1.
$$

Here $F_{07}$ is independent of $t$, and $c_0,c_1$ are strictly positive polynomials on the remaining positive core cell. The integrated sixth-edge state is specified by

$$
dZ=N\,d\log F_{03},\qquad Z(0)=0.
\tag{2}
$$

For finite positive endpoints the integrated state is compared with the physical path. At the infinite endpoint, write $Z_{\mathrm{phys}}^{\mathfrak m}$ for the same integral with its inherited graph boundary, rather than an independently regularized word value. The physical sixth-edge fibre is retained as

$$
\mathcal F_6^{\mathfrak m}=\frac{Z_{\mathrm{phys}}^{\mathfrak m}}{D_6}.
\tag{3}
$$

Formula (3) uses the regular quotient chart supplied by the unnormalized fifth-edge fibre when $F_{07}=0$. It is a boundary-anchored relative presentation, not an identification of $Z_{\mathrm{phys}}^{\mathfrak m}$ with the normalized system's tangential word endpoint. The finite path, initial values, remaining endpoint comparison and quotient chart are detailed below.

The system for $N$ and its required descendants closes with constant integer coefficients in $d\log F_i(t)$ for 17 affine factors. It includes all 94 formal terms of $N$: the 50 length-three words, every initial logarithm multiplying a length-two word, and every initial dilogarithm multiplying a length-one word. Four individual descendant resultants are nonsplit quadratics, but their rates cancel in the actual grouped connection. Treating them independently would incorrectly introduce an algebraic extension at this step.

## Generic algebra input

The calculation in [modular-sixth-factor.md](modular-sixth-factor.md) factors the actual sparse polynomials over $\mathbb Q[\alpha_6,\ldots,\alpha_{15}]$, with the fixed gauge $\alpha_{16}=1$. Every factorization was reconstructed by exact multiplication. All 21 initial collision pairs and all 16 endpoint coefficients split into affine factors in $t$.

Using

$$
X=F_{01},\quad Y=F_{02},\quad Z_0=F_{03},\quad
C=F_{07},\quad U=F_{06},\quad T=\alpha_{12}F_{05},
$$

the identities $X-Y=C$ and $Z_0=U+T$ organize the collision table. For example,

$$
R(a,m)=-C^2,\quad R(a,h_q)=-Y^2,\quad
R(h_q,k)=-U^2,\quad R(k,m)=Z_0^2,
$$

where $h_q=p_0+q$, $h_r=p_0+r$, and $k=k_0$.

The four extra resultants

$$
R(h_q,m),\quad R(h_r,m),\quad R(h_r,q),\quad R(h_q,r)
$$

are individually irreducible quadratics in $t$. Their exact nonsplitting certificates are retained as diagnostics. The transport below proves that their coefficients vanish after grouping, rather than assuming that the original adjacency list was already closed.

## Moving-pole variation with endpoints

Let $s=\alpha_5$ and $\tau=s/(1+s)$. A fifth-edge letter has

$$
\ell(s,t)=\ell_{(0)}(t)+s\ell_{(1)}(t),\qquad
\bar\ell(\tau,t)=\ell_{(0)}(t)(1-\tau)+\ell_{(1)}(t)\tau.
$$

Write $A_\ell=\ell_{(1)}-\ell_{(0)}$ and $z_\ell=-\ell_{(0)}/A_\ell$ on the chart $A_\ell\ne0$. The differential $d_\tau\log\bar\ell$ is $d\tau/(\tau-z_\ell)$. With the ascending path convention used in the preceding note, an iterated integral $I(i_1,\ldots,i_n)$ satisfies

$$
\begin{aligned}
d_t I(i_1,\ldots,i_n)
={}&-I(i_2,\ldots,i_n)d_t\log z_{i_1}\\
&+I(i_1,\ldots,i_{n-1})d_t\log(1-z_{i_n})\\
&+\sum_{j=1}^{n-1}
\bigl[I(\widehat{i_j})-I(\widehat{i_{j+1}})\bigr]
d_t\log(z_{i_j}-z_{i_{j+1}}).
\end{aligned}
\tag{4}
$$

The notation in the sum deletes the indicated letter from the original word. Equal adjacent letters give zero before any division. Formula (4) follows by differentiating $d\tau/(\tau-z_i)$ and integrating the resulting exact $\tau$-derivative over the ordered simplex. Its endpoint terms are indispensable.

The rates in (4) factor as

$$
\begin{aligned}
d\log z_i&=d\log\ell_{i,(0)}-d\log A_i,\\
d\log(1-z_i)&=d\log\ell_{i,(1)}-d\log A_i,\\
d\log(z_i-z_j)&=d\log R(i,j)-d\log A_i-d\log A_j.
\end{aligned}
\tag{5}
$$

Signs inside a logarithmic differential contribute no derivative. Every $d\log A_i$ cancels in the grouped system. Thus the apparent singularity of this coordinate chart when a pole goes to infinity does not introduce an extra factor.

The initial coefficients also vary. Set

$$
L_i^0=\log\frac{\ell_{i,(0)}}{m_{(0)}}\qquad(i\ne m).
$$

Their derivatives are the indicated endpoint logarithmic forms. Each $B_j^0=B_j(s=0,t)$ has the derivative table of the preceding note with every letter replaced by its $s=0$ value. Thus $d_tB_j^0$ is a linear combination of the seven $L_i^0$, multiplied by endpoint $d\log$ forms. The program applies the product rule to these coefficients as well as (4) to the words. They are not held constant during sixth-edge transport.

## Explicit cancellation of the quadratic rates

The first variation of the 50-word part gives combinations of length-two words. Differentiating one of these combinations in isolation can produce one of the four quadratic collision rates. But its coefficient must still be multiplied by the rate which created that combination in the first variation.

For example, the total coefficient for the collision $(h_q,m)$ is proportional to

$$
\begin{aligned}
&-d\log(z_a-z_m)+2d\log(z_m-z_q)
+d\log(z_a-z_{h_q})\\
&\qquad+d\log(z_{h_q}-z_k)-d\log(z_k-z_m)
-2d\log(z_{h_q}-z_q).
\end{aligned}
\tag{6}
$$

All slope factors cancel in this expression. The generic factor table reduces the remaining product inside its logarithmic differential to

$$
\frac{(CZ_0)^2Y^2U^2}{C^2Z_0^2(UY)^2}=1.
$$

Therefore (6) is identically zero over the full remaining parameter field, not merely at a specialization. The other three collisions have analogous exponent cancellations. Their complete rate combinations and zero factor-exponent residuals are retained in [modular-sixth-transport.json](modular-sixth-transport.json).

Equivalently, first rewrite the full first-variation rates in the exact factor basis. The resulting grouped length-two states each have no quadratic collision term in their subsequent variation. This supplies a closed differential presentation and avoids the mistake of splitting them into unrelated descendants.

## Closed relative presentation

The formal state space used by the certificate consists of products of:

* a fifth-edge word $I(w)$;
* either $1$, one of the seven endpoint logarithms $L_i^0$, or one of the three endpoint dilogarithm combinations $B_j^0$.

The target $N$ is expanded into 94 such terms. Variation by (4)–(5), with the endpoint product rule, is grouped by the factor $d\log F_i(t)$ before any descendant is inserted into the presentation. Integer common factors and duplicate grouped states are removed. The closure terminates after three weight decreases:

| Formal weight | Number of retained grouped states |
| --- | --- |
| 0 | 1 |
| 1 | 16 |
| 2 | 8 |
| 3 | 1 |

These 26 states need not be linearly independent; the count is a presentation size, not a minimal motivic rank. Adding (2) contributes one state of weight four. The resulting 27-state relative system has constant integer connection coefficients and 17 active factors:

$$
\begin{gathered}
F_{01},F_{02},F_{03},F_{05},F_{06},F_{08},F_{10},F_{11},F_{12},\\
F_{13},F_{14},F_{15},F_{16},F_{18},F_{19},F_{20},F_{23}.
\end{gathered}
\tag{7}
$$

Every active factor is affine in $t$. Its constant and linear coefficient polynomials are nonempty sums of positive monomials. Hence its root is strictly negative for a fixed positive remaining core. The actual path $0\leq t<\infty$ meets no pole of the closed connection. Neither the four nonsplit quadratics nor any compact-coordinate slope factor occurs in it.

The JSON record gives every grouped state's expression and every edge of this constant-coefficient differential system. It therefore specifies more than a candidate alphabet or a rank bound.

## Integrated path and initial framing

All 26 initial values are fixed by setting $t=0$ in their retained expressions: the fifth-edge words still use the path $\tau\in[0,1]$, and each endpoint log/dilog keeps the real path specified in the preceding sector construction. Their letter coefficients remain strictly positive at $t=0$, so these initial values are finite relative periods over the remaining core. They are not unspecified integration constants.

The added state has $Z(0)=0$. Since (1) and $d\log F_{03}=c_1dt/F_{03}$ imply

$$
dZ=D_6\mathcal F_5(t)\,dt,
\tag{8}
$$

its path on $0\leq t\leq T$ for finite $T$ is exactly the original sixth integration, with every coefficient-valued initial framing retained. To retain the infinite physical path, use the unnormalized common rational diagram and the compact coordinate

$$
\xi=\frac{c_0}{F_{03}(t)},\qquad
t=\frac{c_0(1-\xi)}{c_1\xi}.
$$

Then

$$
\mathcal F_6^{\mathfrak m}
=\frac1{D_6}\left[\int_0^1
N\!\left(\frac{c_0(1-\xi)}{c_1\xi}\right)\frac{d\xi}{\xi}
\right]_{\mathrm{phys}}^{\mathfrak m}.
\tag{9}
$$

The notation $[\cdots]_{\mathrm{phys}}^{\mathfrak m}$ retains the relative chain, boundary strata and coefficient framings from the original positive sector construction. The rational substitution and its common resolution give this presentation without selecting an independent extension of the normalized word basis at $\xi=0$. Every active factor becomes a positive affine interpolation divided by $\xi$, giving a candidate tangential coordinate for such a comparison, but a coordinate alone does not identify the relative endpoint objects.

Here convergence follows from the actual original simplex, not from the bare denominator. Fix the remaining positive parameters in a compact box. The Kirchhoff polynomial's positive monomials imply uniform upper and lower comparison with the polynomial at any reference point of that box. Since the full primitive integral converges, Fubini and this comparison imply that the first-six-variable fibre is finite at every positive point, uniformly on compact boxes. All transformations used so far preserve its positive sector realization.

There is a useful analytic endpoint check. The finite unipotent system with affine letters has asymptotics polynomial in $\log t$, plus terms $O(t^{-1}\log^M t)$. On $F_{07}\ne0$, its numerical period $N=F_{07}F_{03}\mathcal F_5$ has constant sign for the grouped positive fibre. Numerical convergence therefore forces the nondecaying logarithmic polynomial of that numerical function to vanish. This proves analytic decay, but does not prove that the corresponding coefficients vanish in the realization category. No motivic logarithmic coefficient or boundary slot is removed by this argument.

The exact 27-state connection, finite-path comparison and inherited physical framing remain valid. A standalone length-at-most-four tangential word formula for the infinite endpoint requires an additional relative endpoint comparison, or an exact grouped cochain/asymptotic cancellation proving the relevant motivic boundary classes vanish. The subsequent [endpoint flag calculation](modular-endpoint-flag.md) supplies an explicit positive normal factor in local rational logarithmic representatives, including the joint fifth/sixth and square corners. The incidence/comparison map and remaining core-boundary degeneration are still unassembled. Pairing the boundary-anchored object in (9) with the remaining positive core still denotes the original canonical amplitude; replacing it by an independently regularized word endpoint would be an unproved extra identification.

## Regular quotient chart

$F_{07}$ has coefficients of both signs, so no global nonvanishing assertion on the remaining positive core is assumed. Formula (3) is first written on its complement. The regular extension is fixed by the unnormalized fifth-edge construction:

$$
N=F_{07}F_{03}\mathcal F_5
$$

is already a framed identity obtained by multiplying the exact outer-form relations. Those relations remain valid when $F_{07}=0$. For finite sixth paths, (8) witnesses divisibility of $Z$ by $D_6$ in this framed-family sense. At the full physical path, the quotient is retained in the original relative pair and its common rational diagram, with its boundary data still present. This does not establish divisibility of a separately regularized word endpoint. One keeps the unnormalized chart near the vanishing locus rather than treating $1/F_{07}$ as a new pole or deleting a stratum of the simplex.

This regular chart is part of the construction. It is not inferred merely because two numerical functions coincide on a dense open set. Individual entries of the normalized presentation need not extend separately; the original grouped framed object supplies the extension.

## Reproducibility and remaining step

[modular_sixth_transport.py](modular_sixth_transport.py) consumes only the retained word and exact factor certificates. It constructs all initial lower-length terms, applies the endpoint-inclusive Chen variation, groups rates in the generic factor basis, and closes the presentation. It stops with an error if any quadratic factor or compact-coordinate slope survives at any level. The output [modular-sixth-transport.json](modular-sixth-transport.json) includes input hashes, the four weighted cancellation certificates, the 26-state connection, the added sixth-integral state, endpoint support, and the sparse coefficients $c_0,c_1$.

Run `uv run research/phi4-motivic-coaction/work/modular_sixth_transport.py`. The closure is an exact finite integer-word calculation using generic sparse factor identities; no all-one specialization is used to establish it.

Before treating the sixth endpoint as a standalone normalized word object, the remaining relative endpoint comparison must be completed. Work on $\alpha_7$ can meanwhile retain the original graph boundary as part of the grouped presentation; it must carry the coefficient-valued initial periods and that boundary, not just the remaining 17 polynomials. Five more ordered graph variables remain before comparison with $D_{11}$. No statement about an all-loop amplitude-span obstruction or the full canonical non-Tate coaction orbit follows from this connection calculation.
