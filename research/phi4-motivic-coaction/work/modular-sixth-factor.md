# Generic factorization for the modular sixth edge

Status: exact multivariate algebra supporting the [closed grouped sixth-edge connection](modular-sixth-transport.md), whose independent tangential endpoint identification remains open. All 21 first-adjacency collisions and all 16 endpoint coefficients split into factors affine in $\alpha_6$. Four additional individual descendant resultants are genuinely nonsplit quadratics, but their coefficients cancel in the full weighted Chen variation, including its lower-length initial terms. They are a useful diagnostic of an overlarge alphabet, not an obstruction to that generic connection. Prepared 2026-11-15; the exploratory result awaits review.

## Data and convention

The input is the existing [modular-next-block.json](modular-next-block.json), specifically `affine_edge5_coefficients` and `antisymmetric_adjacency`. Its SHA-256 at this calculation is `b4585c3d668940a8e4271bda8d84360590b32bb3c3de7cc13e745cf92be0175d`.

No spanning tree or forest was re-enumerated. The sole projective specialization is $\alpha_{16}=1$. The parameters $\alpha_6,\ldots,\alpha_{15}$ remain algebraically independent during every generic factorization and factor reconstruction.

Write $s=\alpha_5$, $t=\alpha_6$, and

$$
\ell(s)=\ell_{(0)}+s\ell_{(1)},\qquad
\ell\in\{a,p,q,r,k,m,h_q,h_r\},
$$

where $p=p_0$, $k=k_0$ in the preceding forest notation and $m=q+r$, $h_q=p+q$, $h_r=p+r$. Parenthesized subscripts distinguish coefficients in $s$ from the forest names $p_0,k_0$.

The collision convention is

$$
R(\ell,j)=\ell_{(1)}j_{(0)}-\ell_{(0)}j_{(1)}.
\tag{1}
$$

Python-FLINT factors the actual integer polynomials in ten variables. For every result, multiplication of the returned factors reconstructs (1) exactly. The data retains every sparse monomial and integer coefficient.

## Initial adjacency factor

The [normalized initial inventory](modular-sixth-factor-inventory.json) contains 24 primitive integer factors: 17 have degree one in $t$ and seven have degree zero. Normalization gives positive lexicographic leading coefficient. This inventory covers all 21 pairs in the union of both original antisymmetric adjacency sets, together with all 16 endpoint coefficients $\ell_{(0)},\ell_{(1)}$.

Only seven factors occur in the collision polynomials themselves:

| Label | Degree in $t$ | Number of monomials |
| --- | --- | --- |
| $F_{01}$ | 1 | 161 |
| $F_{02}$ | 1 | 125 |
| $F_{03}$ | 1 | 178 |
| $F_{04}=\alpha_{12}$ | 0 | 1 |
| $F_{05}$ | 1 | 58 |
| $F_{06}$ | 1 | 120 |
| $F_{07}$ | 0 | 44 |

The four initially requested quadratic factorizations are

$$
\begin{aligned}
R(a,p)&=-F_{01}F_{02},\\
R(a,h_q)&=-F_{02}^{2},\\
R(k,m)&=F_{03}^{2},\\
R(k,p)&=-\alpha_{12}F_{05}F_{06}.
\end{aligned}
\tag{2}
$$

Their expanded resultants have respectively 5194, 3595, 6404 and 2720 monomials. Factoring them took approximately 0.02–1.4 seconds each after the input was loaded. Additional generic quadratics occur among the other adjacency pairs; some of their leading terms vanish at the earlier all-one diagnostic specialization. They also split, but their generic degrees must not be inferred from that specialization.

There is a short common description. Put

$$
X=F_{01},\quad Y=F_{02},\quad Z=F_{03},\quad
C=F_{07},\quad U=F_{06},\quad T=\alpha_{12}F_{05}.
$$

Exact sparse polynomial subtraction gives

$$
X-Y=C,\qquad Z=U+T.
\tag{3}
$$

In particular, $X$ and $Y$ have the same $t$-coefficient. A generating table for the 21 first-adjacency factorizations is

| Collision | Exact value |
| --- | --- |
| $R(a,p)$ | $-XY$ |
| $R(a,h_q)$ | $-Y^2$ |
| $R(a,h_r)$ | $-X^2$ |
| $R(a,m)$ | $-C^2$ |
| $R(a,q)$ | $CY$ |
| $R(a,r)$ | $-CX$ |
| $R(k,m)$ | $Z^2$ |
| $R(k,p)$ | $-TU$ |
| $R(h_q,k)$ | $-U^2$ |
| $R(h_r,k)$ | $-T^2$ |
| $R(p,q)$ | $UY$ |
| $R(p,r)$ | $TX$ |
| $R(q,r)$ | $-CZ$ |

The rest follow by bilinearity from $m=q+r$, $h_q=p+q$, $h_r=p+r$, and are also individually reconstructed in the data. The endpoint factorization is recorded there with the same labels; no endpoint contributes a factor of degree greater than one in $t$.

This result establishes the generic rational splitting needed for this specified finite collision set. It does not establish closure of the full parameter-variation system under that set.

## Descendant collision

Keeping lower-length initial terms in the moving-pole calculation produces four further pairs absent from the original antisymmetric adjacency set. The supplied descendant calculation motivated evaluating their actual multivariate resultants. The result is:

| Collision | Degree in $t$ | Number of monomials | Generic factor |
| --- | --- | --- | --- |
| $R(h_q,m)$ | 2 | 6578 | $F_{25}$ |
| $R(h_r,m)$ | 2 | 7784 | $F_{26}$ |
| $R(h_r,q)$ | 2 | 6551 | $F_{27}$ |
| $R(h_q,r)$ | 2 | 4396 | $F_{28}$ |

Each is irreducible over the rational function field in the remaining parameters. The [extended inventory](modular-sixth-extended-inventory.json) retains the initial labels $F_{01},\ldots,F_{24}$ and appends these four factors. It therefore has 28 factors: 17 affine, seven independent of $t$, and four quadratic.

Their structure in the previous factors is particularly simple:

$$
\begin{aligned}
R(h_q,m)&=YZ-CU,\\
R(h_r,m)&=XZ+CT,\\
R(h_r,q)&=XU+CT,\\
R(h_q,r)&=YT-CU.
\end{aligned}
\tag{4}
$$

These equations follow by bilinearity of (1), using (3), and their full polynomial residuals are zero. The individual nonsplitting comes from a difference or sum of products of previously known affine factors, not a missing factorization of the original 21 resultants. The subsequent grouped connection cancels their coefficients.

## Exact nonsplitting certificate

For a quadratic polynomial $A t^2+B t+C_0$ with coefficients in $\mathbb Q[\alpha_7,\ldots,\alpha_{15}]$, splitting over its fraction field requires $B^2-4AC_0$ to be a square in that field. Because this coefficient ring is a unique factorization domain, a polynomial which is a square in its fraction field is already the square of a polynomial over $\mathbb Q$. Any rational specialization of that polynomial must consequently be a rational square.

Evaluate the generic discriminants at $\alpha_7=\cdots=\alpha_{15}=1$, solely to disprove their being generic squares. The resulting exact values are:

| Collision | Specialized coefficients $(C_0,B,A)$ | Discriminant | Floor of its square root |
| --- | --- | --- | --- |
| $R(h_q,m)$ | $(-144,4944,13130)$ | $32006016$ | $5657$ |
| $R(h_r,m)$ | $(3312,14304,13130)$ | $30658176$ | $5536$ |
| $R(h_r,q)$ | $(2592,10332,8484)$ | $18788112$ | $4334$ |
| $R(h_q,r)$ | $(-1008,-708,4646)$ | $19233936$ | $4385$ |

Every discriminant lies strictly between the squares of the last-column integer and its successor. The leading coefficients are nonzero. Hence none is a rational square, proving generic nonsplitting of the four quadratics. This argument is decisive for nonsplitting; no generic splitting claim is inferred from a specialization.

## Scope for the next transport

The first-adjacency factorization alone was insufficient, so the subsequent [grouped variation calculation](modular-sixth-transport.md) retained all 94 formal terms of the normalized fifth-edge fibre: the 50 length-three words and every initial logarithm/dilogarithm term. After rewriting the moving-pole connection in the exact factor basis above, the four quadratic coefficients and all compact-coordinate slope terms cancel. The grouped presentation closes with 26 states and 17 affine factors; adding the integrated sixth-edge state gives 27 states. The endpoint and regular-quotient arguments belong to that transport note, not to this factorization certificate.

The individual quadratics remain useful evidence that unweighted descendant lists or unrestricted pairwise resultants are too large. They do not refute the physical coaction conjecture or the actual grouped sixth-edge construction.

## Computation record

[modular_sixth_factor.py](modular_sixth_factor.py) consumes the retained coefficients and produces the raw factors, exact reconstruction results and discriminant specializations. [modular_sixth_inventory.py](modular_sixth_inventory.py) normalizes and deduplicates the cached records, verifies coverage of the initial pair and endpoint set, and proves the sparse polynomial relations (3)–(4). The records are:

* [First four collisions](modular-sixth-factor.json).
* [Remaining first-adjacency collisions](modular-sixth-factor-rest.json).
* [Sixteen endpoints](modular-sixth-endpoint-factor.json).
* [Four descendant collisions](modular-sixth-descendant-factor.json).
* [Initial normalized inventory](modular-sixth-factor-inventory.json).
* [Extended normalized inventory](modular-sixth-extended-inventory.json).

To reproduce a selected factor calculation, use `uv run research/phi4-motivic-coaction/work/modular_sixth_factor.py --pairs <left,right> [...] --output <file.json>`. The options `--all-required` and `--endpoints` select the original 21 pairs and 16 endpoint coefficients. The normalized cached inventory is generated with `uv run research/phi4-motivic-coaction/work/modular_sixth_inventory.py [--include-descendant]`. The extended inventory contains the six exact relation residuals.

All factor computations have finished; no live process remains from this subtask. The data is encoded compactly because the descendant quadratics contain thousands of monomials. No canonical boundary transport is added by the factorization program itself.
