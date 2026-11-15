# Residue recovery in exact Mellin families

Research date: 2026-11-15. The search for equal entire Mellin families with unequal constant-term sequences instead led to explicit residue formulas recovering the sequence. These examples support the general normal-fan derivation in [Mellin converse](mellin-converse.md). No counterexample is claimed.

## General one-dimensional formula

Let

$$
F(x)=\sum_{k=-p}^{q}c_kx^k,\qquad p,q>0,\qquad c_k\geq0,\qquad c_{-p}c_q>0.
$$

Some intermediate coefficients may vanish. Define

$$
I_F(s)=\int_0^\infty F(x)^{-s}\,\frac{dx}{x},
\qquad \Re s>0.
$$

Then the meromorphic continuation has at every nonpositive integer \(s=-r\) the residue

$$
\operatorname{Res}_{s=-r}I_F(s)
=\left(\frac1p+\frac1q\right)\operatorname{CT}F^r,
\qquad r\geq0.
\tag{1}
$$

If the constant term vanishes, (1) says that there is no residue; the continued function may be regular or zero there.

To prove (1), choose \(R>1\) large enough for the two endpoint expansions. On the positive logarithmic tail \(x=e^y\), \(y>\log R\), write

$$
F(e^y)=c_qe^{qy}Q(e^{-y}),\qquad
Q(z)=\sum_{k=-p}^{q}\frac{c_k}{c_q}z^{q-k},
\qquad Q(0)=1.
$$

The coefficient expansion \(Q(z)^{-s}=\sum_{j\geq0}b_j(s)z^j\) has coefficients entire in \(s\). Integrating a finite Taylor expansion, with a remainder continued far enough to include \(s=-r\), gives denominators \(qs+j\). Only \(j=qr\) contributes a pole at that point. Since

$$
c_q^r b_{qr}(-r)=[z^{qr}]\left(c_qQ(z)\right)^r
=\operatorname{CT}F^r,
$$

this tail contributes \(\operatorname{CT}F^r/q\). Replacing \(x\) by \(x^{-1}\) gives \(\operatorname{CT}F^r/p\) from the other tail. The integral over the compact interval \([R^{-1},R]\) is entire in \(s\), completing the proof.

In particular,

$$
\operatorname{CT}F^r
=\frac{\operatorname{Res}_{s=-r}I_F(s)}
{\operatorname{Res}_{s=0}I_F(s)}.
\tag{2}
$$

Equality of the entire positive-real Mellin family therefore forces equality of every constant term in one dimension. No lattice-saturation assumption is required for this direction.

## Beta family with full lattice

For integers \(0<a<b\), take

$$
F_{a,b}(x)=x^{-a}(1+x)^b.
$$

Every coefficient is a positive integer, the support is the consecutive interval \([-a,b-a]\), and its difference lattice is \(\mathbb Z\). The beta integral gives

$$
I_{a,b}(s)
=\frac{\Gamma(as)\Gamma((b-a)s)}{\Gamma(bs)},
\qquad
\operatorname{CT}F_{a,b}^r=\binom{br}{ar}.
$$

Using \(\Gamma(-k+\epsilon)\sim(-1)^k/(k!\epsilon)\) gives

$$
\operatorname{Res}_{s=-r}I_{a,b}(s)
=\frac{b}{a(b-a)}\binom{br}{ar}.
$$

The prefactor is precisely \(1/a+1/(b-a)\), including at \(r=0\). For instance, \(F_{1,3}=x^{-1}+3+3x+x^2\) has first constant terms \(3,15,84\), and the residues at \(-1,-2,-3\) are \(9/2,45/2,126\).

An attempted counterexample using beta associativity also preserves the constant-term sequence exactly. For positive integers \(a,b,c\),

$$
B(as,bs)B((a+b)s,cs)
=B(as,(b+c)s)B(bs,cs).
$$

Both sides correspond to separable two-variable positive Laurent polynomials. Their \(r\)-th constant terms are equal because

$$
\binom{(a+b)r}{ar}\binom{(a+b+c)r}{(a+b)r}
=\frac{((a+b+c)r)!}{(ar)!(br)!(cr)!}
=\binom{(a+b+c)r}{ar}\binom{(b+c)r}{br}.
$$

Thus this exact integral identity cannot produce the sought counterexample.

## Simplex family in arbitrary dimension

For \(d\geq1\), define

$$
F_d(x)=\frac{(1+x_1+\cdots+x_d)^{d+1}}{x_1\cdots x_d}.
$$

The support has positive integer coefficients, contains the origin in its interior, and generates the full difference lattice \(\mathbb Z^d\). The multidimensional beta integral gives

$$
I_d(s)=\int_{\mathbb R_{>0}^d}
\frac{\prod_{j=1}^{d}x_j^{s-1}\,dx_j}
{(1+x_1+\cdots+x_d)^{(d+1)s}}
=\frac{\Gamma(s)^{d+1}}{\Gamma((d+1)s)}.
$$

The constant term is the central multinomial coefficient

$$
\operatorname{CT}F_d^r
=\frac{((d+1)r)!}{(r!)^{d+1}}.
$$

At \(s=-r+\epsilon\), the numerator has a pole of order \(d+1\), while the denominator has a pole of order one. Consequently,

$$
\lim_{\epsilon\to0}\epsilon^d I_d(-r+\epsilon)
=(d+1)\frac{((d+1)r)!}{(r!)^{d+1}}.
\tag{3}
$$

At \(r=0\), the same leading coefficient is \(d+1\). Dividing the coefficient of the order-\(d\) pole at \(-r\) by that at \(0\) therefore recovers the entire sequence, exactly as in the proposed general residue theorem.

## Consequence for the research direction

These formulas concern equality of the whole function \(I_F(s)\), initially on \(s>0\) and then by meromorphic continuation. They do not turn equality at the single physical value \(s=1\) into equality of sequences. The original graph conjecture still requires a mechanism that promotes its one numerical equality to enough analytic information.

The calculations above are exact elementary derivations, not numerical screens. They were developed as a counterexample search and have not been independently reviewed.
