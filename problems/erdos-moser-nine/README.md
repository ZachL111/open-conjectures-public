# Nine missing primes in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary condition for the Erdős–Moser equation · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:45:16Z

[Paper (PDF)](erdos-moser-nine.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt) · [Lean proof](lean/Link.lean) · [Axioms](lean/checked.txt)

If $1^k+\dots+(m-1)^k=m^k$ with $k\ge2$, then **at least nine distinct prime divisors of $(m^2-1)(4m^2-1)$ do not divide $k$**. If one of the four shifts contributes only one such prime, the total is at least eleven. The argument gives no solution of the original conjecture.

Let $U$ be the product of the four greatest common divisors of $k$ with $m-1,(m+1)/2,2m-1,2m+1$. For every prime $q\mid m-1$ the preprint proves $q^9U\le 768m^5$. If only two primes were absent from each shift, their local congruences would force $U$ to be at least a constant times $m$ and $q$ to be at least a constant times $\sqrt m$ for the largest missing prime in $m-1$. These conclusions contradict the displayed inequality.

The same exponents hold for each shift with a larger constant. For the last two shifts the proof needs to exclude $2m-1=3q^2-2q$ and $2m+1=3q^2-4q$. Two additional reciprocal-square relations rule these out. If the counts are $2,2,2,3$ in some order, the resulting estimate forces $U\gg m^{28/29}$ but leaves this case open.

The proof uses the elementary cube-root assertion of the [previous reciprocal-square paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-reciprocals) and the classical local congruences described by [Moree](https://arxiv.org/abs/1011.2940). It uses no recent theorem on the irrationality exponent of logarithms. Web and arXiv searches covered Erdős–Moser, the four shifts, shared divisors, Bernoulli denominators and prime factor restrictions. GitHub searches included Erdős–Moser and denominator. No same bound was located, and priority remains unverified.

Use Python 3.9+ and TeX Live with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-nine main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-nine main.tex
~~~

The finite checks cover polynomial reduction, the new reciprocal-square identities and the numerical constants. The Lean theorem MoserLink.first_shift proves the main inequality from its polynomial, divisibility and size hypotheses. It does not formalize the local input or the count. With Lean 4.33.1 and the pinned Mathlib on the Lean search path, run sh verify.sh to check both transcripts. For a fresh Lake project run lake update, lake exe cache get and lake env sh verify.sh in the lean subdirectory. The proof is in the manuscript. OpenAI Codex prepared this preprint and the checks for independent review.

## Formal scope

Lean checks the polynomial reduction under stated hypotheses. The shift and counting arguments remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
