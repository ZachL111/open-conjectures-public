# Pairs of large prime divisors in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary condition · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:19:07Z

[Paper (PDF)](erdos-moser-shifts.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Expected results](verify.txt)

For any sufficiently large solution to the [Erdős–Moser equation](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation), consider the four numbers $m-1$, $m+1$, $2m-1$ and $2m+1$. The proposed bound is

$$pq<m^{199/200}$$

for **any two distinct primes** dividing their product. They may divide the same number or different ones. This restricts a single hypothetical solution, independently of the separation theorem for pairs of solutions. The result leaves the original conjecture open. We do not give an explicit starting point.

## Argument and sources

- [Moree, Section 2](https://arxiv.org/pdf/1011.2940) gives Moser's congruences, which already imply individual bounds of order $\sqrt m$. For each large prime $p$, the congruence writes $m$ as a quadratic in $p-1$ with small coefficients, while $p-1$ divides the exponent.
- [Gallot, Moree and Zudilin, Theorem 1](https://arxiv.org/pdf/0907.1356) gives the exponent asymptotic $k=m\log 2+O(1)$.
- [Marcovecchio, Theorems 1.1 and 1.2](https://www.impan.pl/shop/publication/transaction/download/product/82234) gives the rational and quadratic approximation bounds. When the two constant terms of the quadratic expressions differ, their difference controls the common divisor of $p-1$ and $q-1$. A separate argument handles equal constant terms.

Web and direct GitHub code searches on 17 December 2026 paired the equation name and variants with Marcovecchio, non-quadraticity, largest prime factor, largest prime divisor, shifted factors and pairs of primes. No identical joint restriction was located. This does not exclude a differently stated consequence in the literature.

Run the optional exact arithmetic checks with Python 3.10 or later and the standard library. Build the paper twice under TeX Live with Latin Modern.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-shifts main.tex
```

The script checks examples of the quadratic expressions, exceptional offset, order of the four ratios and the two exponent margins. The proof is analytic and requires no computational assumptions. This AI-assisted draft remains subject to independent mathematical and priority review.

## Lean 4.33.1

Quadratic forms for the four shifts, separation of the coefficient ratios and the common-divisor bounds from the local identities. [Theorems, hypotheses and commands](lean/).

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
