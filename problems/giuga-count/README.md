# Counting signed Giuga numbers by complementary divisors

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Analytic bounds for signed weak Giuga numbers · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:13:15Z

[Paper (PDF)](giuga-count.pdf) · [LaTeX](main.tex) · [Arithmetic checks](verify.py) · [Transcript](verify.txt)

## What is counted

For each nonzero integer $h$, let $W_h(x)$ count squarefree composite $n\le x$ with $n/p\equiv h\pmod p$ for every prime factor $p$. For the signs $h=1,-1$ the proposed bound is

$$W_h(x)\ll\frac{\sqrt x}{(\log x)^{1/250}}.$$

The first sign gives weak Giuga numbers, and the second gives composite weak primary pseudoperfect numbers. The [Agoh–Giuga conjecture](https://en.wikipedia.org/wiki/Agoh%E2%80%93Giuga_conjecture) requires excluding the first family under the additional Carmichael condition. Our argument does not accomplish that or improve the stronger known bounds when the Carmichael condition is imposed.

For varying $h$ the paper separates the exact contribution of products of two distinct primes summing to $h$. Beyond these products we obtain the same square-root term plus $O_\varepsilon(|h|^{2/3+\varepsilon})$, with $3/4$ in place of $2/3$ if $h$ is positive and $1$ modulo four. The only source of the larger exponent is a five-prime case. Section 6 extends the count to prime powers and estimates the number of composite inverse images under the arithmetic derivative.

## Why the logarithmic exponent changes

The proof needs only one divisor near the square root and its complement. There are many geometric scales at which a typical divisor has a small product of primes below that scale. At such a scale the complement either has an unusually large product at a lower cutoff or it contains a prime in a middle range. The first event is too infrequent to account for all the scales. In the second case the spacing of reciprocals bounds how often the required prime can occur. The argument uses independent prime selection as a comparison model for each side separately.

## Sources and priority

- [Luca, Pomerance and Shparlinski](https://math.dartmouth.edu/~carlp/giugafinal.pdf) distinguish the two kinds of count. [Hexagon 2612.00263, Theorems 1.2 and 1.3](https://hexagonmath.org/pdf/2612.00263v1) and [Grau and Sánchez Galán, Theorem 1](https://arxiv.org/abs/2612.08266) give square-root estimates for the weaker problem, as well as much better savings for actual counterexamples.
- [MIHUKUAKU, commit c7bd469, 13 December 2026](https://github.com/MIHUKUAKU/weak-giuga-lean/tree/c7bd4690c38a7caed74f2f5e91f8e4165120b945) gives the first logarithmic saving located for both signs, with exponent $10^{-6}$ and a Lean formalization. We checked the statement and proof guide. Its proof counts exchanges of divisors. We do not claim priority for a logarithmic saving, the independent model, or the use of short intervals for reciprocals.
- [Grau, Oller-Marcén and Sadornil, Theorem 2](https://arxiv.org/abs/2111.14211) supplies the Sondow terminology. [Grau and Oller-Marcén](https://arxiv.org/abs/1103.2298) discuss the arithmetic derivative. The derivative identity for products of two primes is classical.
- Web, arXiv full-text and direct GitHub file, repository and commit searches covered Giuga counts, weak Giuga, both signs, primary pseudoperfect numbers, logarithmic savings, Sondow numbers, reciprocal congruences, arithmetic antiderivatives and Goldbach. The GitHub commit search was essential to finding the earlier logarithmic exponent. Other results may be unindexed or use different terminology. The proposed exponent, uniform estimates and applications await expert review.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=giuga-count main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=giuga-count main.tex
~~~

The verifier uses rational series bounds for the constants. It also checks the reciprocal criterion and local reductions on finite inputs. In the general case the integral expression is $F(n)-h/n$, with $F(n)=\sum_{p\mid n}1/p$. Reversing the role of $h$ and $1$ would change the local congruence for general residues. The growth estimates and uniform transfer are written mathematical arguments. No part of this new paper is presented as a Lean formalization. OpenAI Codex developed and internally reviewed the manuscript.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
