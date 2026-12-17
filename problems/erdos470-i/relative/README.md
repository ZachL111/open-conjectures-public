# Primitive weird numbers are sparse among primitive abundant numbers

[Preprint](relative.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

A positive integer $n$ is primitive abundant here if its divisor sum exceeds $2n$ and every proper divisor is deficient. It is weird if no subset of its distinct proper divisors sums to $n$. Any least odd weird number would belong to both classes.

**Among primitive abundant numbers the proportion that are weird tends to zero.** This preprint gives the conclusion for all such numbers, for the odd ones alone, and even for odd squarefree numbers avoiding any prescribed finite set of primes.

## Why the proportion tends to zero

Put $Z=\sqrt{\log X\log\log X}$. The argument separates the two counts on the same scale.

| Integers counted through $X$ | Proposed estimate |
|---|---|
| Primitive weird numbers of either parity | At most $X\exp(-(\sqrt2+c)Z)$ for an absolute $c>0$ |
| Odd squarefree primitive abundant numbers with every prime at least $B$ | At least $X\exp(-(\sqrt2+o(1))Z)$ for any $B=o(\sqrt Z)$ |

The strict difference between the two coefficients makes the ratio tend to zero. Both counting estimates allow an infinite set of odd examples. The existence problem in [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.

## Proof and checks

A missing sum forces many small primes to occur close together. It also confines most of the large primes to a bounded number of intervals on a logarithmic scale. Combining those restrictions with [Avidon’s spacing argument](https://doi.org/10.4064/aa-77-2-195-205) gives the upper estimate. The construction for the lower estimate uses many choices of primes in short intervals to grow a deficient starting product. Earlier work includes [Amato, Hasler, Melfi and Parton](https://doi.org/10.1016/j.jnt.2019.02.027), [Regnier](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot), [trureturing](https://www.trureturing.org/research/zelinsky-2026-conjectures-11-13-15/), [He](https://doi.org/10.5281/zenodo.24670117) and [the earlier estimate for the excess](../excess/).

Run `sh verify.sh` with Python 3.9 or newer. It checks finite examples of index spacing, stopping products and the construction. The proofs are independent of these examples.

This is an unrefereed, AI-assisted preprint. OpenAI Codex assisted with the derivations, code, manuscript and checks. Formal verification, independent human review and full priority checks remain outstanding.
