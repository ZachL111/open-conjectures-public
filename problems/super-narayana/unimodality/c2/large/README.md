# Log-concavity for large inner indices

2026-12-15 · **Candidate proof of the last range of** [Rodelet–Causse and Tevlin, §6.4, Conjecture 2](https://arxiv.org/pdf/2505.09821#page=24). In view of the [transfer](../transport.md) and [angular argument](../angular.md) we concentrate on $31\le k\le l$, $0\le m<l$. The new exact calculation also includes smaller $k$.

## Finite range

The program `finite.cpp` implements the two-step square and neighbor computation from [the earlier range](../angular.md) with the same shifts and coefficient comparisons. It checked all $1\le k\le l\le129$, $0\le m<l$, or 723,905 triples, on 2026-12-15. Output is sorted by $l$ in [finite.log](finite.log). The outer variable called `m` in `run` and `main` is now $l$. The two arguments of `block` are $l,m$ in that order. The array prefix of $6l+6$ zeroes covers every backward shift and includes negative indices needed when reflecting the base square beyond degree $2m^2$.

Here $64L\ge10l+1$ is sufficient for the modular computation. In the [notation of U](../../full.md), $F(1)$ is at most $2^{2m+k+l}$ times $\prod_{i=1}^k(m+l+i)/(m+i)$. If $m\le l/2$ this last product is at most $\binom{k+l}{k}\le2^{2l}$. Otherwise put $x=m/l$. The total base-two logarithm divided by $l$ is at most $2x+2+\log_2(1+1/x)$, increasing from $x=1/2$ to 1 by differentiation, hence at most 5. The square and the smaller neighbor product at 1 bound their respective nonnegative coefficients as before.

```sh
clang++ -O3 -std=c++17 -pthread finite.cpp -o finite
./finite 1 129 3
```

## Analytical work

For $l\ge130$, use the two-product integral of [the angular argument](../angular.md), with the scale $H=\min(l,M)$ and parameter $u=l/M$.

1. [The local analysis](inner.md) treats $M<13$ by comparison with truncated partition series. Otherwise it gives the lower bounds on the signed local integral in the table below.
2. For $u\ge1$, [the compact argument](compact.md) gives the first absolute error through scaled frequency 16. [The harmonic argument](far.md) gives the second above 16.
3. For $u\le1$, [the weighted annular argument](sector.md) gives the two errors through and beyond scaled frequency 1.8.

| Range | Local lower | First error | Second error | Net lower |
|---|---:|---:|---:|---:|
| $0<u\le1$ | .57 | .14 | .20 | .23 |
| $1\le u\le1.25$ | .57 | .36 | .051 | .159 |
| $u\ge1.25$ | .35 | .25 | .051 | .049 |

All net lower bounds are positive. This covers both ends of the coefficient comparison by reversal, as in [the angular proof](../angular.md). Together with that proof for $k\le l\le m$ and [the transfer](../transport.md) for $k\le30$, this gives a **candidate solution of Conjecture 2** for the full parameter range. The separate sufficient conjecture (A) in [the transfer reduction](../README.md) remains open in general.

## Reproduction

Use Python 3.9 or newer with assertions enabled and a C++17 compiler with signed and unsigned 128-bit integers and overflow trapping. Run `./verify.sh` here. The environment variables `CXX` and `JOBS` select a compiler and a worker count from 1 through 6. The script uses a temporary build folder. Pass `--analytic-only` to skip the long exact sweep. Compare [inner.log](inner.log), [compact.log](compact.log), [outer.log](outer.log), and [finite.log](finite.log). The earlier [angular](../angular.md) and [transfer](../transport.md) checks have their own instructions.

## Provenance and checks

2026-12-15. We used RT (87), (117) and their symmetry as in [U](../../full.md), the positivity theorem of [Warnaar and Zudilin, Proposition 2](https://arxiv.org/pdf/1003.1999#page=4), and the Fourier and annular strategy of [Qin, §§2–3](https://arxiv.org/pdf/2611.38062). The code adapts the rational enclosures, harmonic method and square recurrences developed for U and [the angular argument](../angular.md) in this repository. The prefix bounds with a variable gap, the separate Gaussian attenuation after regrouping RT (117), and the sector weight applied directly to the difference of products were derived for this range. The unweighted sector method had left an unbounded length factor when $l/k$ grows.

A new search on 2026-12-15 for “super q-Narayana” with “log-concavity”, “Fourier”, “coefficientwise”, “saddle” and the authors' names did not locate a proof. [Tevlin §6](https://arxiv.org/pdf/2611.15811#page=15) proves unimodality along a row. [Zeng](https://arxiv.org/abs/2610.28691) treats a log-convexity question for a family of row polynomials. [Chen, Wang and Yang](https://arxiv.org/abs/0806.1561) study ordinary Narayana polynomials and numbers. These are different comparisons. Priority remains uncertain.

The calculations passed on 2026-12-15. They check finite cases and inequalities used by a hand proof. No independent review or machine verification of the full claim is implied. The next step is a line-by-line audit of the integral bounds, the exact arithmetic, and the transitions between parameter ranges.
