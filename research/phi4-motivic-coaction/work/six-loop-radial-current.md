# Six-loop radial current

Date: 2026-11-15. Status: a precise obstruction to a restricted current construction, not a proof or disproof of the six-loop signed period identity. The entry was reread in full. The existing contact identity is used without repeating its review.

## Target and allowed rule

Write $w=F_0=1/N(z-1)$, $V=1/N(z)$ and $\ell=\log N(z)$. The remaining density in [six-loop-relation-route.md](six-loop-relation-route.md) is

\[
\mathcal D=F_1^4+16wF_1^2F_2
-12Vw(F_1F_3+F_2^2)
+6w\nabla F_2\cdot\nabla F_3.
\]

Away from the contact point, the known Green current

\[
C_0=3\bigl(w\nabla(F_2F_3)-F_2F_3\nabla w\bigr)
\]

has divergence equal to the last two terms. A possible completion would be $C_0+zH$ with

\[
\operatorname{div}(zH)=R,
\qquad R=F_1^4+16wF_1^2F_2.
\tag{1}
\]

To give this attempt more information than the Poisson equations alone, grant the radial ladder rules

\[
E\ell=2,\qquad
EF_k=-F_k-\frac\ell kF_{k-1},\qquad E=z\cdot\nabla,
\quad k=1,2,3.
\tag{2}
\]

The following calculation is in the formal differential algebra defined by these rules. It does not assume or prove algebraic independence of the actual ladder functions. In particular, it only excludes an identity obtained as a polynomial consequence of the stated rules in the specified current class. Any use of extra functional identities or their canonical boundary transport lies outside this calculation.

## Specified class

Consider

\[
J=zH(\ell,F_1,F_2,F_3),
\qquad H\in\mathbb Q(\ell)[F_1,F_2,F_3].
\tag{3}
\]

Thus coefficients may have arbitrary rational dependence on the radial logarithm, but may not explicitly involve $w$, $N(z)$, $N(z-1)$, angular coordinates, or other functions. No fixed polynomial-degree cutoff is needed for the obstruction below.

Equation (2) gives the exact divergence operator

\[
\mathcal L H=
4H+2\partial_\ell H
-F_1\partial_{F_1}H-F_2\partial_{F_2}H-F_3\partial_{F_3}H
-\ell\left(w\partial_{F_1}H+
\frac{F_1}{2}\partial_{F_2}H+
\frac{F_2}{3}\partial_{F_3}H\right).
\tag{4}
\]

Treating $w$ as a coefficient symbol, its required coefficient in (1) forces

\[
-\ell\,\partial_{F_1}H=16F_1^2F_2,
\]

and hence

\[
H=-\frac{16}{3\ell}F_1^3F_2+K(\ell,F_2,F_3).
\tag{5}
\]

The forced term has total ladder degree four, so the $4H-\sum F_i\partial_{F_i}H$ part vanishes on it. Direct substitution gives

\[
\mathcal L\left(-\frac{16F_1^3F_2}{3\ell}\right)-R
=\frac53F_1^4+\frac{32}{3\ell^2}F_1^3F_2.
\tag{6}
\]

On the other hand, $K$ is independent of $F_1$. The only term of $\mathcal L K$ involving $F_1$ is $-(\ell F_1/2)\partial_{F_2}K$. Therefore its $F_1$-degree is at most one, and it cannot cancel either term in (6).

**Conclusion.** Equation (1) has no solution in the formal current class (3), even after granting all the radial rules (2). Consequently adding a current of that class to $C_0$ does not complete the known contact construction.

This obstruction precedes any endpoint or convergence analysis. It is not an all-current obstruction, a statement that the desired integral is nonzero, or a counterexample to coaction closure.

## A misleading near-current

The superficially tempting choice

\[
H=-\frac{2F_1^3F_2}{\ell}
\]

satisfies

\[
\operatorname{div}(zH)
=F_1^4+6wF_1^2F_2+
\frac{4F_1^3F_2}{\ell^2}.
\tag{7}
\]

Thus even the coefficient six suggested by its leading terms leaves an additional nonzero term. For the required coefficient sixteen, the forced quartic coefficient is $8/3$ instead of one. Omitting the logarithm derivative would erase both discrepancies incorrectly.

The current also has a new pole along $\ell=0$, that is, the entire unit-radius hypersurface. It cannot be integrated as though the only boundaries were the original graph collision loci. A finite construction involving such a current would have to specify cancellation or a relative contribution on that additional hypersurface.

## Remaining option

The calculation directs further work toward a genuinely larger class: explicit position-dependent coefficients, angular derivatives, nonlinear gradient currents, additional ladder functions with controlled relations, or the finite rational kernels themselves. Those possibilities were not excluded. In particular, the combined numerator in the contact term should remain intact; its divergent partial splitting is not repaired by the radial near-current.

[six_loop_radial_current.py](six_loop_radial_current.py) reproduces the exact divergence and residual calculations, with [output](six-loop-radial-current.json). Run `uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_radial_current.py`. The symbolic checks concern only the declared formal differential algebra and current class.
