# Binary HPL integration and endpoint jet

Date: 2026-11-15. Status: a reusable exact integration algorithm and endpoint cancellation certificates for the actual square-bulk and fourth-moment outer integrands. No expected value of either bulk was supplied to this calculation. The completed coefficient evaluations are recorded separately in [six-loop-square-bulk.md](six-loop-square-bulk.md).

## Interface

[six_loop_binary_integral.py](six_loop_binary_integral.py) uses the convention

\[
H_{0w}'(x)=H_w(x)/x,\qquad
H_{1w}'(x)=H_w(x)/(1-x),\qquad H_\varnothing=1.
\]

The input to `integrate_terms(terms, x=x)` is

```python
{(word, constant_factors): rational_function_in_x}
```

Here `word` is a tuple of binary letters, and `constant_factors` is a tuple of admissible binary MZV words. The output is a dictionary from admissible endpoint words to exact rational coefficients; the empty word denotes the rational unit. Rational coefficients may have poles at zero and one and a polynomial part. Other poles are rejected.

The API returns the finite constant-cutoff term for each summand. It does not silently assume that the separate summands converge. `endpoint_divergences(terms, x=x)` checks the combined integrand's potentially nonintegrable Taylor-log coefficients, before the outer constant term is interpreted as an ordinary integral.

## Exact integration rule

For simple poles, integration prefixes a letter and takes the shuffle-regularized endpoint:

\[
\int_0^1\frac{H_w(x)}x\,dx=Z_{\rm reg}(0w),\qquad
\int_0^1\frac{H_w(x)}{1-x}\,dx=Z_{\rm reg}(1w),
\]

where the displayed identities are understood as constant-cutoff identities if a summand diverges.

For a polynomial term or a pole of order at least two, choose its rational primitive $g$. Then

\[
\operatorname{FP}\int_0^1g'(x)H_w(x)\,dx
=\operatorname{CT}_{x=1}(gH_w)
-\operatorname{CT}_{x=0}(gH_w)
-\operatorname{FP}\int_0^1g(x)f_a(x)H_{\widetilde w}(x)\,dx,
\tag{1}
\]

with $w=a\widetilde w$ and $f_0=1/x$, $f_1=1/(1-x)$. For the empty word the final integral is absent. Each recursive step shortens the word, so the algorithm terminates. It does not replace the finite boundary term by the product of separately regularized factors.

For example,

\[
\operatorname{CT}_{x=1}\frac{\log x}{1-x}=-1,
\qquad
\operatorname{CT}_{x=1}\frac{H_{10}(x)}{(1-x)^2}=\frac14.
\tag{2}
\]

The first-order and second-order vanishing pieces of the HPL supply these constants. Taking only $Z_{\rm reg}(w)$ would lose them.

## Taylor-log construction

At zero the module recursively integrates the exact geometric-series kernels. Its basic finite formula is

\[
\int t^{n-1}\log^k t\,dt
=t^n\sum_{j=0}^{k}
\frac{(-1)^j k!}{(k-j)!n^{j+1}}\log^{k-j}t,
\qquad n\neq0,
\]

while the $n=0$ case is $\log^{k+1}t/(k+1)$. This gives every required coefficient in $H_w(t)$ through a prescribed finite Taylor order.

At one, finite path composition and reversal give

\[
\boxed{H_w(1-t)
=\sum_{j=0}^{|w|}(-1)^j
H_{\overline{w[:j]}}(t)\,Z_{\rm reg}(w[j:]),}
\tag{3}
\]

where the bar exchanges zero and one. Thus every endpoint Taylor-log coefficient is a finite rational vector of canonical MZV words. Shuffle regularization is reused from the already recorded word algebra; no numerical limit is used to identify a motivic constant.

If $g$ has pole order $m$, the constant term of $gH_w$ requires HPL Taylor coefficients only through order $m$. If a rational coefficient of the *integrand* has pole order $m$, diagnosing all nonintegrable terms requires only HPL orders through $m-1$. The module retains every logarithmic power at those Taylor orders.

Multiplying the resulting endpoint constants by the input's constant factors uses finite shuffle products. It does not assume algebraic independence of MZVs, or completeness of any MZV relation set.

## Actual outer endpoints

The input is read only from the `q_integral` list in the two JSON files. The recorded certificates include both the file hash and the hash of that input list. The latter identifies the integrand independently of unrelated evaluation metadata.

| Outer input | Endpoint | Terms with a rational pole | Highest pole | Required HPL jet | Nonzero scalar word contributions before summing |
| --- | ---: | ---: | ---: | ---: | ---: |
| Square bulk, 335 terms | 0 | 64 | 1 | 0 | 0 |
| Square bulk, 335 terms | 1 | 274 | 2 | 1 | 2156 |
| Fourth moment, 133 terms | 0 | 62 | 1 | 0 | 0 |
| Fourth moment, 133 terms | 1 | 71 | 1 | 0 | 239 |

For **both inputs and both endpoints**, every coefficient of $t^n\log^k t$ with $n<0$ vanishes exactly. At zero each possible pole is killed by its accompanying HPL before summation. At one the coefficients cancel literally as admissible MZV word vectors after shuffle and endpoint regularization. No extra double-shuffle or numerical relation is needed.

The certificates retain separate positive and negative word vectors for every potential divergent sector; they are equal. The relevant artifacts are [six-loop-binary-integral.json](six-loop-binary-integral.json) and [six-loop-fourth-moment-endpoint.json](six-loop-fourth-moment-endpoint.json).

Since the remaining endpoint expansions have nonnegative Taylor order and only finite logarithmic powers, the combined outer integrands are integrable. Therefore their constant-cutoff outer integrals equal their ordinary outer integrals. This statement concerns these actual one-dimensional word integrands; the separate graph-to-word and global relative-boundary comparisons are not inferred from it.

## Reproduction and scope

The default command runs six focused finite-jet checks and the 335-term endpoint certificate:

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_binary_integral.py
```

The fourth-moment certificate can be generated with `--input research/phi4-motivic-coaction/work/six-loop-fourth-moment.json --output research/phi4-motivic-coaction/work/six-loop-fourth-moment-endpoint.json`.

The optional `--integrate` flag also runs the general outer integration API. It was not used to repeat the already completed 58-word bulk evaluation. The new work here is the reusable full-jet algorithm and the actual endpoint cancellation, including the finite contributions in (2).

Equation (1) is an exact finite-cutoff integration-by-parts identity. Equations (2)–(3) and the explicit cancellation witnesses justify its endpoint constant terms in the canonical word algebra. This is not a proof of a general period-map injectivity statement or of the full φ⁴ coaction conjecture.
