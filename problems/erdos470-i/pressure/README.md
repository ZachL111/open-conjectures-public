# Shifted primes and the excess of a weird number

[Preprint](pressure.pdf) · [LaTeX source](main.tex) · [Finite tests](check.py) · [Transcript](check.txt) · [Lean proofs](lean/)

**17 December 2026 · Proposed asymptotic bound for [Erdős 470(i)](https://www.erdosproblems.com/470).** Let $P$ be the least prime factor of a weird number $n$ and $E=\sigma(n)-2n$ its positive excess. As $P$ tends to infinity,

$$
\log(n/E)\ge (2^{0.5606}-o(1))P^2.
$$

The coefficient is approximately 1.47488. The argument also constrains the exponents in the prime factorization of $n$. For a fixed integer $m\ge2$, take $X=m^{0.5606}P^2$ and let $A_m$ count primes up to $X$ occurring in $n$ to a positive even exponent below $m$. The more general inequality is

$$
\log(n/E)+(m-2)A_m\log X\ge X-o(P^2).
$$

For example, if $\log(n/E)\le 2P^2$, more than $0.0438P^2/\log P$ primes through $4^{0.5606}P^2$ must occur to exponent exactly two for sufficiently large $P$. There is no bound on the size of $n$ or its number of prime factors. These results leave open whether an odd weird number exists.

## Method and dependencies

An initial product $w$ of the full prime powers of $n$, in increasing prime order, satisfies $0<|\sigma(w)-2w|\le\exp(O_\delta((\log w)^\delta))$ for any fixed $0<\delta<1$. The same prefix satisfies $\log(n/E)\ge\log w-O_\delta((\log w)^\delta)$. The construction uses [the earlier interval paper](https://github.com/ZachL111/open-conjectures-public/tree/05b103e8e4f2bc41690afd281437579ac2c787bb/problems/erdos470-i/rough), specifically Lemmas 5, 7 and 8. At a cut, an actual representation by proper divisors of the retained prefix accounts for almost all of the allowed reciprocal tail.

The number-theoretic step adapts Andrew Regnier’s [pilot notes](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot), especially [pairmajor.md](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/pairmajor.md), which gives the previous unrestricted coefficient $2^{0.55802}$. See also the [full-power divisor argument](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/squarefree245.md).

The value $0.5606$ relies on the analytic proof and separate numerical certificate in [A mixed moment for the prime factors of shifted primes](../shift/). The local second-moment proof gives a standalone replacement $11/20$ for that parameter, weaker than Regnier’s value. It also gives a family of estimates for both shifts $q-1$ and $q+1$.

## Reproduction

The standard-library Python tests verify the displayed numerical comparisons and test the finite inequalities on examples. They do not prove the asymptotic results. Run from this directory with Python 3.11 or newer.

~~~sh
set -eu
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
~~~

The [Lean companion](lean/) checks tail subtraction, the odd-exponent divisibility step, a finite inequality with arbitrary prime costs and the numerical implication of the limiting covariance bound. The prime-distribution estimates, descent and full asymptotic theorem remain outside this formalization. To check the external numerical dependency, also follow the [shifted-prime reproduction instructions](../shift/).

Build the paper with two passes of `pdflatex -no-shell-escape -jobname=pressure main.tex`. This AI-assisted preprint is unrefereed. Independent mathematical review and full priority checks remain outstanding.
