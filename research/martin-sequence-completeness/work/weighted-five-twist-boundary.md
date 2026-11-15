# Boundary condition for a weighted five-twist

Research date: 2026-11-15. This note fixes the exponent convention and derives the boundary and completion conditions needed to search weighted transition cores. The source is the supplied [five-twist paper](../input/arxiv-2505.02578v1/source/main.tex), especially thm:main and prop:AA. The deductions are exploratory and await independent review.

## Dual boundary degree

Write \(h=D/2\), so \(h=2r\) for the transition cores. Use propagator exponents \(\omega_e=\lambda\nu_e\). Let a planar four-terminal patch have cyclically ordered terminals \(x_0,x_1,x_2,x_3\). Let \(A_i\) be the outer boundary arc from \(x_i\) to \(x_{i+1}\), with indices modulo four. Count edge occurrences in the boundary walk when a bridge occurs twice.

Define

\[
q_i=\sum_{e\in A_i}(h-\omega_e)
=hN_i-W_i,
\qquad
N_i=|A_i|,\quad W_i=\sum_{e\in A_i}\omega_e.
\tag{1}
\]

These are the exponent degrees of the four external vertices of the planar Fourier dual. The internal-face condition is

\[
\sum_{e\in\partial f}\omega_e=h(|\partial f|-2),
\tag{2}
\]

which makes every internal dual degree equal to \(D=2h\).

The exact balance conditions for the three nonidentity double transpositions in the dual are:

| Primal boundary permutation | Dual arc permutation | Required equality |
| --- | --- | --- |
| \(x_1\leftrightarrow x_3\) | \((0\,3)(1\,2)\) | \(q_0=q_3,\ q_1=q_2\) |
| \(x_0\leftrightarrow x_2\) | \((0\,1)(2\,3)\) | \(q_0=q_1,\ q_2=q_3\) |
| \((x_0\,x_2)(x_1\,x_3)\) | \((0\,2)(1\,3)\) | \(q_0=q_2,\ q_1=q_3\) |

Indeed, a reflection of the terminal cycle reverses the orientation of each arc. For \(i\mapsto-i\), the arc index changes by \(i\mapsto-i-1\); for \(i\mapsto2-i\), it changes by \(i\mapsto1-i\). The table follows.

The condition should be checked using \(q_i\), as in the Fourier proof. Equal original arc-weight sums \(W_i\) alone do not suffice when the arc lengths \(N_i\) differ.

## Completion correction

Let \(\infty\) be the deleted completion vertex. Split the decompletion into the planar patch and the remaining exterior. Let \(d_i\) be the patch exponent degree at boundary terminal \(x_i\), including any boundary edges assigned to the patch.

After a boundary permutation \(\rho\), the unique completion correction is

\[
\omega'_{\infty i}
=\omega_{\infty i}+d_i-d_{\rho^{-1}(i)}.
\tag{3}
\]

Every other completion spoke is unchanged. This restores degree \(D\) at each finite vertex. The degree at \(\infty\) is also preserved because the four changes sum to zero.

Equation (3) is only a degree correction. It cannot enforce (1)'s dual balance: completion spokes are absent from the decompleted patch and do not alter its boundary arcs. Nonnegativity of the new spokes and strict convergence of the completed result must be checked separately.

More generally, after any additional change within the decompletion, the correction at every finite vertex \(v\) is

\[
\omega'_{\infty v}
=\omega_{\infty v}+\deg_H(v)-\deg_{H'}(v).
\tag{4}
\]

Its total preserves the degree at \(\infty\) whenever the total finite-edge exponent is unchanged.

## A restricted boundary-edge allocation

Suppose the patch already satisfies all internal face equations, and an adjacent-terminal edge \(x_i x_{i+1}\) is available in the exterior. Allocate exponent \(\ell_i\) to this edge in the patch, drawing it outside the old arc \(A_i\) so that it becomes the new outer arc. The old arc and new edge enclose one new face. Equation (2) forces

\[
W_i+\ell_i=h(N_i-1),
\qquad
\ell_i=q_i-h.
\tag{5}
\]

Thus the allocated amount is not a free balancing parameter. The new dual external degree is

\[
q_i'=h-\ell_i=2h-q_i.
\tag{6}
\]

This allocation is available only when the required \(\ell_i\) is nonnegative and does not exceed the exponent of the corresponding available exterior edge. Other convergence requirements remain in force.

For these outer-edge allocations, each \(q_i\) can only remain \(q_i\) or become \(2h-q_i\). Consequently a paired arc can be balanced only if its original degrees are equal or add to \(2h=D\), before checking availability. This is a finite signed-degree test for this particular allocation class.

It is not a classification of all separator-edge assignments. An opposite-terminal edge embedded in an internal face changes that face's balance equations and must be handled with the full embedding. Such assignments cannot be justified by freely adjusting the completion spokes.

## Leaf compensation

There is a controlled extension of the boundary calculation when the two reflected terminals are leaves of the planar patch. It follows from the same Fourier framework as the supplied theorem and is not required for the strict-balance test above.

Consider \(\rho=(x_0\,x_2)\), assume those two patch terminals have leaf-edge exponents \(w_0,w_2\), and suppose

\[
q_0-q_1+q_2-q_3=0,\qquad
\delta=q_0-q_1.
\tag{7}
\]

Use momenta \(p_i=z_i-z_{i-1}\). In exponent notation, source prop:AA gives a multiplier

\[
\left(\frac{|z_3-z_1|}{|z_2-z_0|}\right)^{q_0-q_1+q_2-q_3}
\left(\frac{|z_2-z_1|}{|z_3-z_0|}\right)^{q_0-q_1-q_2+q_3}.
\]

By (7), this reduces to \((p_2^2/p_0^2)^\delta\). The dual permutation \((0\,1)(2\,3)\) sends \(p_i\) to \(-p_{\rho(i)}\); simultaneous momentum reversal has no effect on a scalar distance integral.

After reflecting the patch, change its two leaf exponents to

\[
w'_0=w_2-\delta,\qquad
w'_2=w_0+\delta.
\tag{8}
\]

The Fourier transform of a leaf propagator of exponent \(w\) is proportional to

\[
\kappa(w)(p^2)^{w-h},\qquad
\kappa(w)=\frac{\Gamma(h-w)}{\Gamma(w)}.
\]

The powers of \(2\) in the Fourier normalization cancel because the total shift in (8) is zero. Therefore the new patch amplitude is the old amplitude times

\[
C=
\frac{\kappa(w_2-\delta)\kappa(w_0+\delta)}
{\kappa(w_0)\kappa(w_2)}.
\tag{9}
\]

The other diagonal reflection follows by cyclic relabeling. A safe analytic implementation requires \(0<\Re w_i,\Re w'_i<h\), a common domain for the Fourier identities, and convergence of the glued completed periods. The multiplier (9) must be retained; it is not generally one.

The completion now needs (4), because the internal endpoints of the shifted leaf edges also change degree. In particular, if these endpoints are distinct and both originally have zero completion-spoke exponent, any nonzero \(\delta\) makes one new completion spoke negative. This is a useful obstruction when the search is restricted to nonnegative completed graphs.

For a plain four-star the operation is trivial: \(q_i=2h-w_i-w_{i+1}\), so \(\delta=w_2-w_0\), and (8) restores the original leaf exponents. A nontrivial application needs more of the planar patch. No connection between the exceptional cores is asserted by this local calculation alone.
