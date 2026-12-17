# Goldbach and twin-prime alternatives at a fixed distribution level

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Conditional prime applications and unconditional sieve obstructions · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:08:01Z

[Paper (PDF)](goldbach-twin-level.pdf) · [Source](main.tex) · [Verifier](verify.py) · [Transcript](verify.txt)

Both the binary Goldbach conjecture and the twin prime conjecture remain open here. The two partner sequences are $N-p$ and $p+2$ for primes $p$. The argument tries to force a prime among the partners by estimating how often each squarefree modulus divides them. Its output allows one extra prime factor. A second theorem constructs sets that explain why such estimates alone cannot eliminate that last factor.

## Fixed-level theorem

For $0<\delta\le 1/4$, suppose the required residue class of the primes has level of distribution $\theta=1-\delta$, in the precise sense of the condition on page 1. Only the one relevant residue, squarefree moduli, a single interval, and a fixed logarithmic saving are needed. No level this high is established here for the primes.

Theorem 1 forces either a prime partner or a semiprime $rq$ with $r<q$ and $\log r/\log x$ in **any fixed finite union of intervals** of total length $1.49\delta$ inside $[.30\delta,1/2]$. There are many such partners in total. Choosing the leftmost interval gives $r\le x^{1.79\delta}$ when $r>1$.

| Assumption | Goldbach alternative | Twin-prime alternative |
|---|---|---|
| Corresponding single-class hypothesis at level $0.999$ | $N=p+rq$ for every sufficiently large even $N$ | $p+2=rq$ for infinitely many $p$ |
| Factor restriction in either assertion | $p,q$ prime, $r=1$ or a prime $\le q^{0.0018}$ | The same restriction |

The proof considers the quadratic $W(u)=(1-u)(\theta-u)$ inside a signed divisor sum over rough integers. Completing this sum at the actual size of the integer leaves primes and semiprimes, up to a tail. Applying the sharp linear sieve in the other order leads to alternating sums on simplices with total exponent $\theta$. All dimensions above two cancel exactly. The two roots of $W$ control the errors at the two endpoints. Replacing the quadratic by a linear polynomial makes the useful integral vanish too.

Proposition 6 also bounds the weighted order-two Selberg sum at fixed level. At level $0.999$ its normalized value differs from $2$ by at most $0.00439+o(1)$.

## Unconditional obstruction

Theorem 3 gives ordinary sets of integers with the same main terms for divisibility by every $d\le x^{1-\delta}$, even with arbitrary logarithmic savings in the sum of the absolute errors. Yet those sets contain neither primes nor semiprimes with smaller factor at most $x^{\delta^2/41}$. This works for the local densities attached to either problem.

The construction multiplies the Liouville function by Chebyshev polynomials in the numbers of small prime divisors in successive ranges. The signs on prime and selected semiprime inputs are prescribed exactly. Expanding into divisor sums leaves enough room for classical Liouville cancellation. Independent sampling then gives sets with zero-one membership. Theorem 7 shows that the order $\delta^2$ is optimal within a specified class of Liouville perturbations. The general gap from $\delta^2$ to $\delta$ remains open in this preprint. These artificial examples do not rule out the use of additional properties of the actual prime partners.

## Sources and priority

- [Li and Liu, Theorems 1.3 and 1.4](https://arxiv.org/abs/2606.05224v2) give $r\le q^{0.4}$ in both directions under their weighted hypothesis at level $0.999$. The first estimate in that hypothesis with only the weight at $m=1$ implies the input used here.
- [Gaudin, Zenodo 24416482](https://doi.org/10.5281/zenodo.24416482) reports $r\le q^{0.2156}$ for Goldbach at this level and a different method for approaching the endpoint. The comparison uses the public record description. We did not independently verify that calculation.
- [Bombieri](https://media.accademiaxl.it/memorie/S5-VI-II-1975-1976/Bombieri243-269.pdf), [Friedlander and Iwaniec](https://www.numdam.org/item/ASNSP_1978_4_5_4_719_0/) and [Debouzy](https://arxiv.org/abs/1907.06393) provide prior work on asymptotic sieves and localization. In particular, the idea of obtaining arbitrarily small fixed factors under distribution at every exponent below one predates this paper.
- The analytic input is Friedlander and Iwaniec, *Opera de Cribro*, Theorem 11.12, also stated in [Grimmelt, Lemma 2.5](https://arxiv.org/abs/1809.10008v2). [Tao’s notes](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) supply the convolution normalization. A correction in the comments directs readers to the book for the proof.
- For earlier parity examples see [Ford](https://arxiv.org/abs/math/0401215), [Aquila](https://hexagonmath.org/2612.00985v1) and [Reichardt](https://hexagonmath.org/2612.01296v1).
- Web, arXiv, Hexagon, Zenodo and direct GitHub code and commit searches covered the Li–Liu exponents, fixed levels, Debouzy, Goldbach and Chen semiprime constraints, Chebyshev polynomials, and Liouville parity models. Related GitHub hits included [a computational Chen project](https://github.com/MathiasRodriguezCastro/goldbach-chen-frontier), [a two-sided parity study](https://github.com/woznickiainslie141-dot/goldbach-e9-lean/blob/123f1f61510924b7732be2ab7f16bdd071621f14/research/2026-12-06/two-sided-parity-model.md) and [least-factor ranges](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/theory-2026-11-20/strong-goldbach/QuadraticLeastFactorReserve.md). We did not locate the fixed-level bound or the Chebyshev construction in these searches. Search coverage is incomplete and no priority claim is made.

## Reproduction and limitations

With Python 3.10 or later and a standard pdfLaTeX installation, run in this directory with assertions enabled.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=goldbach-twin-level main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=goldbach-twin-level main.tex
~~~

The verifier checks numerical comparisons by rational bounds, instances of the quadratic identities, Euler factors and an exact Chebyshev/Newton example. It does not prove the analytic estimates or test the distribution hypothesis at asymptotic scales. OpenAI Codex developed and internally reviewed the paper. The arguments are unformalized and external review is outstanding.


Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
