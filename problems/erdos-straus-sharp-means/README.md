# Sharp prime means for ternary Egyptian fractions

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed sharp orders for prime means · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](erdos-straus-sharp-means.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Python output](verify.txt) · [Lean identities](lean/QuadraticPoints.lean) · [Lean output](lean.txt)

Let $R(m,p)$ count triples $1\le x\le y\le z$ with $m/p=1/x+1/y+1/z$, and let $A_3(p)$ count the positive numerators represented at least once. Theorem 1 proposes the following sharp orders over prime denominators.

| Sum over $p\le X$ | Proposed order | Prior bound |
|---|---|---|
| $R(4,p)$, even restricted to exactly one denominator divisible by $p$ | $X\log^2 X$ | [Elsholtz–Tao, Theorem 1.1](https://arxiv.org/abs/1107.1010) have the lower bound and one extra $\log\log X$ in the Type I upper bound |
| $A_3(p)$ | $X\log^3 X$ | [Luca–Pappalardi](https://arxiv.org/abs/1905.06151) give the lower bound and [Mond–Portier](https://arxiv.org/abs/2201.11805) give an upper bound with two extra $\log\log X$ factors |
| $\sum_m R(m,p)$, including multiplicity | $X\log^3 X$ | The earlier project paper on [all numerators](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-straus-all-numerators) has one extra $\log\log X$ |

The same orders hold with distinct denominators. Repeated denominators across all numerators contribute at most $O(X\log X)$, as shown in Section 1. The Type I and II naming follows Elsholtz–Tao. The upper bound for an individual numerator is uniform in that numerator.

**The Erdős–Straus conjecture remains open.** These bounds cannot exclude a prime with no representation of $4/p$. They concern the order of a sum. They do not identify a leading constant for the sum over primes.

## Main arguments to review

For Type I the parameters satisfy $ef=ku^2+1$ and $p=kuc-f$. The progression in $c$ can be short. This paper combines the progression estimate with two other estimates.

- For $k$ larger than $u$, complete both divisor variables modulo a multiple of $u^2$ and apply the Weil bound. Truncating the divisor weight and using Cauchy–Schwarz allows a short level of distribution. The complementary weight uses [Henriot, Theorem 5](https://arxiv.org/abs/1102.1643), whose upper bound survives the [erratum](https://doi.org/10.1017/S0305004114000280).
- For $u$ larger than $k$, use separated quadratic points on a congruence cover. The most delicate steps are the quantitative level switch in Section 4 and the shrinking-interval estimate in Section 5. Section 4 spells out the dependence on small auxiliary moduli in a version of the exceptional spectral large sieve of Deshouillers–Iwaniec and [Drappeau](https://arxiv.org/abs/1504.05549). The proof uses the Kim–Sarnak eigenvalue bound. Section 6 computes the zero Fourier mode separately.
- Section 9 gives a second term with power-saving remainder for the sum of $\tau(ku^2+1)$ on rectangles with polynomially separated side lengths. [Grimmelt–Merikoski](https://arxiv.org/abs/2508.17979) prove a first-order asymptotic on a square. The claimed stronger precision here excludes comparable lengths.

## Reproduction and limitations

Python 3.9+, Lean 4.33.1 with the corresponding Mathlib environment, and pdfLaTeX with Latin Modern suffice.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-sharp-means main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-sharp-means main.tex
~~~

The direct search through prime 151 recovers the two parameterizations, checks the exceptional cases and tests scaling. Other checks cover 67,250 integral basis changes, 133,060 pairs of points, 9,672 residue lift counts, 880 local density comparisons and 4,935 complementary pairs of levels. Lean proves covariance, stability, the distance identity and separation for integral triples satisfying the quadratic equation. Neither program verifies the analytic estimates or the main theorem.

Searches included the web, arXiv, GitHub code and GitHub commits. Topics included Type I prime averages, large moduli, Heegner points, prime-denominator Egyptian fractions, Mond–Portier, and divisor asymptotics on binary cubic polynomials. The [withdrawn Jiang preprint](https://arxiv.org/abs/2609.09204) is excluded from the argument and the comparison. No independent priority claim is made. AI assisted the argument, searches, writing, and checks.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

## Formal scope

Determinant, covariance and separation identities for quadratic points. The spectral estimates, sieve and mean value results are written proofs. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
