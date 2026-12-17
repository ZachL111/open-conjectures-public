# Equal-weight divisor separation and LCM triangles

[Preprint](erdos536.pdf) · [Source](main.tex) · [Finite checks](checks.py)

**17 December 2026 · Candidate quantitative refinement for [Erdős 536](https://www.erdosproblems.com/536).** The qualitative density question already has [a public Lean submission](https://github.com/deetilya/erdos-536-equal-lcm). The extremal order remains undetermined.

Let $f(N)$ be the largest number of integers in $[1,N]$ with no three distinct elements having equal pairwise least common multiples. With $L=\log 3$, $\beta=1-(1+\log L)/L$ and $\gamma=3/2-(\log L)/(2L)$, the proposed bound is

$$f(N)\gg \frac{N}{(\log N)^\beta(\log\log N)^\gamma}.$$

The leading exponent was already recorded by [Lasu Shin](https://github.com/La5u/erdos-536) using Stef's divisor proximity result. The paper gives an explicit second factor and a single infinite set attaining this lower bound along a sequence of scales. The construction separates divisors of equal prime count. This reduces the number of sign patterns that have to be excluded.

Run `python3 -IB checks.py | diff -u checks.txt -` using Python 3.10 or later. The checks cover finite instances of the probability identities, multiplicity estimates and construction. The asymptotic theorem relies on the written proof. No independent human review or formal verification is claimed.
