# Six-loop current ansatz

Date: 2026-11-15. Status: two exact obstructions to specified finite-current constructions. Neither is a nonexistence theorem for a general Stokes certificate, a nonmembership result in the amplitude span, or a counterexample to the coaction conjecture. The signed six-loop relation remains unresolved.

The entry and current status were reread. This calculation uses the established [ladder and contact setup](six-loop-relation-route.md), without rechecking its unchanged integral reductions.

## Target and known current

Write $f_i=F_i(z)$ for $i=1,2,3$, $w=F_0(z)=1/N(z-1)$, and $V=1/N(z)$. Away from the two anchors, the ladder equations are

\[
\Delta f_1=-4Vw,\qquad
\Delta f_2=-4Vf_1,\qquad
\Delta f_3=-4Vf_2,\qquad \Delta w=0.
\tag{1}
\]

The density whose period is the remaining zero combination is

\[
\mathcal D=f_1^4+16wf_1^2f_2
-12Vw(f_1f_3+f_2^2)
+6w\nabla f_2\cdot\nabla f_3.
\tag{2}
\]

There is already an exact Green current

\[
J_0=3\bigl(w\nabla(f_2f_3)-f_2f_3\nabla w\bigr),
\]

whose divergence is precisely the degree-two part of (2):

\[
\operatorname{div}J_0
=-12Vw(f_1f_3+f_2^2)
+6w\nabla f_2\cdot\nabla f_3.
\tag{3}
\]

Its nonzero anchor flux is the product contact term already retained in the previous route. Constructing a current for (2) cannot simply discard that flux. The new search therefore targeted either a whole current with divergence (2), or a correction whose divergence is

\[
R=f_1^4+16wf_1^2f_2.
\tag{4}
\]

## First-jet ansatz using only Laplace equations

Consider currents of the form

\[
J=B(z,f)+\sum_{i=1}^3 A_i(z,f)\nabla f_i.
\tag{5}
\]

Here $B$ is a four-vector, the $A_i$ are scalar, and their coefficients may be arbitrary rational functions of the position coordinates, including $N(z)$ and $N(z-1)$. Their dependence on the three $f_i$ is polynomial, or more generally twice differentiable on an open set. The current is linear in first gradients and contains no Hessian or nonlinear gradient product.

This test asks whether the divergence identity follows universally from (1). Thus first gradients are independent jet variables. It does not assert their independence as functions of the actual ladder family; additional special ladder identities are deliberately outside this first test.

The quadratic-gradient terms in the divergence are

\[
\sum_{i,j}\frac{\partial A_i}{\partial f_j}
\nabla f_i\cdot\nabla f_j.
\]

Matching (2) forces

\[
\partial_jA_i+\partial_iA_j=S_{ij},
\qquad
S_{23}=S_{32}=6w,
\qquad S_{ij}=0\text{ otherwise}.
\tag{6}
\]

The right side is independent of $f$. Differentiating and combining the three permutations gives

\[
2\partial_j\partial_k A_i
=\partial_jS_{ik}+\partial_kS_{ij}-\partial_iS_{jk}=0.
\]

Hence every $A_i$ is affine in $f$. Explicitly,

\[
A_i=a_i(z)+\sum_j K_{ij}(z)f_j
+3w(\delta_{i2}f_3+\delta_{i3}f_2),
\qquad K_{ij}=-K_{ji}.
\tag{7}
\]

The remaining terms linear in the gradients are

\[
\sum_i\bigl(\nabla_z A_i+\partial_i B\bigr)\cdot\nabla f_i.
\]

Since (2) has no such terms, they vanish only if $\partial_iB=-\nabla_zA_i$. Thus $B$ has degree at most two in $f$. The integrability conditions also give $\nabla_zK_{ij}=0$. A convenient normal form is

\[
B=b(z)-\sum_i f_i\nabla a_i(z)-3f_2f_3\nabla w,
\]

with constant antisymmetric $K$. Applying (1) to the remaining divergence produces a polynomial of degree at most two in $f$. It cannot have the coefficient one of $f_1^4$ in (2), nor the required cubic term.

**Conclusion.** No current of the form (5) has divergence (2) as a universal first-jet identity using only the Laplace equations (1). This statement permits arbitrary rational position coefficients and does not depend on a guessed numerical degree cutoff for the $A_i$.

The result explains why repeating scalar polynomial-gradient IBP constructions only reproduces the Green/contact part: matching the desired gradient term has already fixed the nonlinear part of the current to (3).

## Radial correction with rational position coefficients

A second test grants the stronger radial ladder rules as formal relations,

\[
E f_k=-f_k-\frac{\ell}{k}f_{k-1},
\qquad E=z\cdot\nabla,
\qquad \ell=\log N(z),\qquad E\ell=2.
\tag{8}
\]

These rules are useful guides from the ladder differential system. Granting them here does not assume an unproved canonical polylogarithmic lift: the result is a negative statement about what those formal rules can establish with a specified ansatz.

Consider a correction $J=zH$ with $H$ polynomial of total degree at most four in $f_1,f_2,f_3$. Its coefficients may be rational in the actual position coordinates and in $\ell$. Restrict to a generic ray $z=r\omega$, where $N(\omega)=1$, and let $K$ be the field of rational direction functions. Put

\[
c=\omega\cdot1,\quad
w=\frac1{b(r)},\quad
b(r)=r^2-2cr+1,\quad
\delta=r\partial_r+2\partial_\ell.
\]

This enlarges the coefficient field to $K(r,\ell)$ and therefore includes rational functions of $N(z)$, $N(z-1)$ and the coordinates. The ray restriction is only used for a necessary condition on a global rational current. Assume $c^2\neq1$, so the two roots of $b$ are distinct.

Define the nilpotent lowering operator

\[
\mathcal N=\frac12 f_1\partial_{f_2}
+\frac13 f_2\partial_{f_3}.
\]

For the homogeneous degree-$j$ component $H_j$ of $H$, the radial divergence is

\[
\operatorname{div}(zH_j)
=(4-j+\delta-\ell\mathcal N)H_j
-\ell w\partial_{f_1}H_j.
\tag{9}
\]

The final term lowers the degree in the three $f_i$ by one; $w$ is part of the coefficient field, not a fourth ladder variable.

### Quartic normal form

To match (4), the quartic equation is

\[
(\delta-\ell\mathcal N)H_4=f_1^4.
\]

Since $\mathcal N$ is nilpotent on degree four, $\exp(\ell^2\mathcal N/4)$ is a finite polynomial operator. Conjugating reduces the equation to $\delta Y_4=f_1^4$. The rational constants of $\delta$ on $K(r,\ell)$ are exactly $K$. Consequently

\[
\boxed{H_4=\frac\ell2 f_1^4
+\exp(\ell^2\mathcal N/4)C_4(f),}
\tag{10}
\]

where $C_4$ is a degree-four polynomial with coefficients in $K$. In particular, $H_4$ is polynomial in $\ell$ and independent of $r$.

For completeness, the constants assertion is elementary. A pole divisor of a rational $\delta$-constant must be invariant under $\delta$. If an irreducible polynomial $P(r,\ell)$ is invariant, then $\delta P=\lambda P$ for a constant $\lambda$, since $\delta$ does not raise total polynomial degree. Comparing powers of $r$ shows that the polynomial coefficient of each power satisfies $2p'(\ell)+(j-\lambda)p(\ell)=0$. A nonzero polynomial solution forces $j=\lambda$ and $p$ constant, so the only nonconstant irreducible invariant divisor is $r=0$. A rational constant is therefore a Laurent polynomial in $r$ with polynomial coefficients in $\ell$; the same comparison forces it to lie in $K$.

### Cubic residue obstruction

The cubic equation is

\[
(1+\delta-\ell\mathcal N)H_3
=w\left(16f_1^2f_2+\ell\partial_{f_1}H_4\right).
\tag{11}
\]

At a generic root of $b(r)$, $\delta b=r b'(r)\neq0$. If rational $H_3$ had a pole of order $m\geq1$ there, differentiating it by $\delta$ would give a pole of order $m+1$. The other terms on the left of (11) cannot cancel that leading pole, while the right has at most a simple pole. Therefore $H_3$ must be regular along $b=0$.

It follows that the numerator on the right of (11) must vanish along $b=0$. By (10), that numerator is independent of $r$, so it must vanish identically:

\[
16f_1^2f_2+\ell\partial_{f_1}H_4=0.
\]

This is impossible. Its constant term as a polynomial in $\ell$ is $16f_1^2f_2$.

**Conclusion.** No radial correction $zH$ of ladder degree at most four, even with rational position and logarithm coefficients, has divergence (4) as a formal consequence of (8). Adding lower-degree currents cannot repair the quartic/cubic obstruction. In particular, the natural construction $J_0+zH$ does not yield the desired full current within this class.

The [simpler radial note](six-loop-radial-current.md) gives a complementary obstruction for coefficients in $\mathbb Q(\ell)$ without a ladder-degree bound. Neither statement excludes currents with nonlinear gradients, higher derivatives, additional ladder functions, nonrational angular coefficients, or identities particular to the actual ladder functions beyond the imposed rules.

## Exact calculation

[six_loop_current_ansatz.py](six_loop_current_ansatz.py) constructs the polynomial systems (6) through coefficient degree four. Their exact ranks are:

| Coefficient degree | Unknown | Rank | Homogeneous freedom |
| --- | ---: | ---: | ---: |
| 1 | 12 | 6 | 6 |
| 2 | 30 | 24 | 6 |
| 3 | 60 | 54 | 6 |
| 4 | 105 | 99 | 6 |

The six free directions are the three translations and three antisymmetric rotations in ladder-variable space. The finite calculation agrees with the unrestricted Killing-equation argument. It also checks the exact Green divergence, the residual (4), and the finite nilpotent exponential in (10). Its [output](six-loop-current-ansatz.json) records eight successful checks.

Run `uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_current_ansatz.py`.

The pole argument and interpretation of the formal differential rules are mathematical parts of the proof, not assertions established by these finite matrix checks. The result directs the next construction toward combined gradient kernels or genuinely angular information. It does not change the unresolved status of the six-loop period identity or the full coaction conjecture.
