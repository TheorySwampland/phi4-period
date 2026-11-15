# Zigzag assembly input

## Scope

This note supplies exact word indexing and formal coefficient compatibility for the finite-chain statements in [zigzag-kernel-chain.md](zigzag-kernel-chain.md) and [zigzag-moving-green.md](zigzag-moving-green.md). It records the current result at the end of the compute batch. No additional test or extension of the geometric arguments is performed here.

The coefficient identities and puncture-order statements used below are proved in [zigzag-motivic-coefficient.md](zigzag-motivic-coefficient.md). Identification of the initial graph, the total kernel chain and the collision specialization must use their actual recorded geometric comparisons; the coefficient formulas alone do not replace them.

## Fixed target and prefix

Fix a target loop order $n\geq3$, and put

\[
k=n-2,\qquad \varepsilon=n\bmod2.
\]

Choose the anchors

\[
a_j=(\varepsilon+j-1)\bmod2,\qquad 1\leq j\leq k.
\tag{1}
\]

Then the alternating word $w_k=a_1\cdots a_k$ ends in $1$. Define every prefix and its numerator word by

\[
w_0=\varnothing,\quad
w_j=a_1\cdots a_j,\quad
v_j=\widetilde w_j\,01\,w_j.
\tag{2}
\]

Thus $v_0=01$, $|v_j|=2j+2$, and

\[
v_j=a_jv_{j-1}a_j.
\tag{3}
\]

Use the unhatted formal series $S^{\mathfrak m}$ for $\varepsilon=0$ and the hatted series $\widehat S^{\mathfrak m}$ for $\varepsilon=1$. Denote the corresponding finite coefficient functions by $F^{\varepsilon,\mathfrak m}_v$.

The family is fixed for an entire target chain; it does **not** alternate as $j$ changes. For $j\geq1$, $v_j$ has exactly one $00$ and no $11$ when $\varepsilon=0$, and exactly one $11$ and no $00$ when $\varepsilon=1$. Therefore all $v_j$ and their reversals belong to the required word coalgebra $B^\varepsilon$.

Define

\[
g_j^{\mathfrak m}(z,q)
=(-1)^j
\left(
F^{\varepsilon,\mathfrak m}_{v_j}(z,q)
-F^{\varepsilon,\mathfrak m}_{\widetilde v_j}(z,q)
\right).
\tag{4}
\]

Here $q$ is an independent algebraic variable, restricted to $\bar z$ on the real chain. The corresponding graphical function is $g_j/(z-q)$ and has sequential label $2w_j$.

For example:

| Target | Anchor chain | Numerator words |
| --- | --- | --- |
| $n=4$ | $0,1$ | $01,\ 0010,\ 100101$ |
| $n=5$ | $1,0,1$ | $01,\ 1011,\ 010110,\ 10101101$ |

The $g_0$ in this note is the base numerator called $g_1$ in some other unit notes. The label-independent identification is $g_0=(z-q)f_2$.

## Compatibility of the two series

The overlap $B^0\cap B^1$ consists precisely of strictly alternating words. On it, the two constant series have identical coefficients: their common nonconstant contribution is

\[
A=-4\sum_{r\geq1}
\zeta^{\mathfrak m}(2r+1)(01)^r0.
\]

All other contributions to $S^{\mathfrak m}$ contain a doubled $0$, and all other contributions to $\widehat S^{\mathfrak m}$ contain a doubled $1$, or lie outside the relevant quotient. Every contiguous subword of a strictly alternating word is also strictly alternating. Hence the defining finite sums give the actual formal equality

\[
F^{0,\mathfrak m}_v=F^{1,\mathfrak m}_v
\qquad(v\in B^0\cap B^1).
\tag{5}
\]

In particular, both target parities have the same base numerator:

\[
\begin{aligned}
g_0={}&L_{10}(q)+L_0(q)L_1(z)+L_{01}(z)\\
&-L_{01}(q)-L_1(q)L_0(z)-L_{10}(z).
\end{aligned}
\tag{6}
\]

This is the canonical base word expression with numerical value $4iD(z)$. Equality (5), rather than a comparison of numerical solutions, is the required match between the hatted and unhatted chains. No subsequent switch of series is needed.

## Append identity

KZ differentiation and (3) give

\[
\boxed{
-\partial_z\partial_q g_j^{\mathfrak m}(z,q)
=\frac{g_{j-1}^{\mathfrak m}(z,q)}
{(z-a_j)(q-a_j)}.}
\tag{7}
\]

The sign $(-1)^j$ in (4) is essential. It matches the normalized factor $-1/\mathbb L^{\mathfrak m}$ for each retained Dirichlet kernel in the finite-chain notes.

For every prefix, the formal coefficient result supplies:

* finite iterated-integral expressions and their algebraic connection;
* formal Betti monodromy invariance;
* antisymmetry $g_j(z,q)=-g_j(q,z)$;
* positive local order times finite logarithms at $0,1$, and positive order in the reciprocal coordinates at infinity.

For the last point, the order-zero regular-singular polynomial is invariant under opposite translation of $\log t,\log\bar t$ by the Tate period. It is therefore radial and symmetric; antisymmetry kills it. This argument applies to every $v_j$ in its fixed word family, not only to the final numerator.

Thus each $(g_j,g_{j-1},a_j)$ supplies the arithmetic and puncture-order input required by the moving Green contraction. The geometric statements additionally require their actual finite coefficient and twisted Betti diagrams, supplied by the separate Green construction.

## First normal jet

Since $a_k=1$, write

\[
v_k=1u1,\qquad |u|=2n-4.
\]

For the formal first normal jet at $(z,q)=(0,0)$, KZ differentiation and reflection give

\[
\begin{aligned}
\frac12(\partial_z-\partial_q)g_k\big|^{\mathrm{reg}}_{0,0}
&=(-1)^k
\left(
F^{\varepsilon,\mathfrak m}_{u1}(0)
-F^{\varepsilon,\mathfrak m}_{1u}(0)
\right)\\
&=(-1)^k
\left(
S^{\varepsilon,\mathfrak m}_{u1}
-S^{\varepsilon,\mathfrak m}_{1u}
\right).
\end{aligned}
\tag{8}
\]

The second equality is the tangential constant-term identity: every nonempty normalized iterated integral has zero regularized value at zero. This is a formal word statement. Its identification with the convergent graph collision is the separate specialization input.

The coefficient formulas in the source then reduce (8) to

\[
c_n\zeta^{\mathfrak m}(2n-3),\qquad
c_n=
4\frac{(2n-2)!}{n!(n-1)!}
\left(1-\frac{1-(-1)^n}{2^{2n-3}}\right).
\tag{9}
\]

Explicitly, for even $n$ the extracted difference is

\[
-S^1_{1,0}\!\left(\frac{n-2}{2},\frac{n-2}{2}\right)
+S^1_{1,0}\!\left(\frac n2,\frac{n-4}{2}\right),
\]

and for odd $n$ it is

\[
\widehat S^1_{1,0}\!\left(\frac{n-1}{2},\frac{n-3}{2}\right)
-\widehat S^1_{1,0}\!\left(\frac{n-3}{2},\frac{n-1}{2}\right).
\]

For $n=5$, these are $-189\zeta^{\mathfrak m}(7)/8$ and $-315\zeta^{\mathfrak m}(7)/4$, giving $441\zeta^{\mathfrak m}(7)/8$.

The coefficient on the right of (9) has the full coaction

\[
\Delta_L(c_n\zeta^{\mathfrak m}(2n-3))
=(\mathbb L^{\mathrm{dR}})^{2n-3}
\otimes c_n\zeta^{\mathfrak m}(2n-3)
+c_n\zeta^{\mathrm{dR}}(2n-3)\otimes1.
\tag{10}
\]

Transferring this to the graph amplitude requires that (8) be its actual nearby-cycle/jet comparison, rather than a numerical limiting operation. Equation (10) retains the Tate factor.

## Assembly boundary

No mismatch remains between the two coefficient series or between successive prefix differential equations. The hatted and unhatted branches share the exact base (6); every fixed-target prefix stays in one valid coalgebra; the signs match the append kernels; and the endpoint coefficient is (9).

This note does not independently inspect the geometric proofs of simultaneous resolution, chain transport, moving central-face contraction or collision specialization. Those are the named inputs in the current assembly. It adds no new numerical matching assumption and makes no conclusion about unrelated primitive graphs.

## Source

* Brown–Schnetz, [version-locked source](source/arxiv-1208.1890v2/ZigZagv2.tex), §1.2 for the overlap identity and §5 for $v=\widetilde w01w$, the sign, recurrence and coefficient extraction.
* [zigzag-motivic-coefficient.md](zigzag-motivic-coefficient.md) for the formal series, complete arithmetic dependency and puncture-order proof.
* [zigzag-kernel-chain.md](zigzag-kernel-chain.md) and [zigzag-moving-green.md](zigzag-moving-green.md) for the actual total-chain inputs to which (7) applies.
