# An exceptional set for a ternary quadratic form over primes

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Exceptional set for a ternary quadratic form · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](ternary-exceptional-set.pdf) · [Source](main.tex) · [Algebra in Lean](lean/ExceptionalSet.lean) · [Lean transcript](lean.txt) · [Python checks](verify.py) · [Python transcript](verify.txt)

Let $F(x,y,z)=xy+xz+yz$. Fix three unit classes $u,v,w$ modulo 24. Theorem 1 claims that, except for $O(Y\exp(-c\sqrt{\log Y}))$ integers $Y<N\le2Y$ in the class $F(u,v,w)$ modulo 48, there are $\gg\sqrt Y/(\log Y)^8$ ordered representations $N=F(p,q,r)$ by distinct primes in the prescribed classes with $\sqrt N/3<p,q,r<\sqrt N$. The argument gives an absolute $c>0$ without a numerical threshold.

The classes cover the admissible targets of [Fouvry and Shparlinski](https://doi.org/10.4064/aa150-3-5). Their pointwise question remains open here. The exceptional set is small enough to imply the claim for almost every prime target $11$ modulo 12. Each product $pqr$ has arithmetic derivative $N$. For the application to inverse chains, see [Infinite chains for the arithmetic derivative](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/derivative-tree/).

## Main steps to check

1. The prime model includes the varying factor $n^{\beta-1}$ from a possible exceptional real zero. A conductor larger than $H^{100}$ costs little in additive frequencies by the induced Gauss sum bound. Here $H=\exp(\eta\sqrt{\log X})$ with a sufficiently small constant $\eta$.
2. Three disjoint sets of prime divisors weight the three pair sums. When replacing a prime weight, the divisor of the opposite pair sum produces a linear equation in the second moment. The other two divisor counts are expanded in additive characters only for the terms with distinct slopes.
3. After the comparison, restricting to the negative character sign gives a lower bound. A quadratic circle method estimates the sieve count. To pass to the full periodic density, the proof uses a mean square estimate only up to $X^{1/20}$. For larger denominators it groups the reduced numerators first and uses the smooth support and local density bounds.
4. At a large prime of the exceptional conductor, a cubic character sum gives a uniform lower bound for every required triple of signs. For the three divisors, pairwise independence across primes on complete periods controls how many targets lack enough compatible choices.

## Related work and verification

The companion papers *Prime triples and the arithmetic derivative* and *Almost all values of a ternary quadratic form over primes* supply the earlier method. This paper gives the analytic proof independently. Classical inputs include the prime number theorem with an exceptional term, as in [Drappeau and Fiorilli, equation (1.4)](https://doi.org/10.1112/tlm3.12030), and Vinogradov's estimate as in [Zorin-Kranich, Theorem 5.3](https://arxiv.org/abs/1403.4085). Searches of the web, arXiv full text, GitHub code and commit messages for Fouvry–Shparlinski, the polynomial, prime triples, exceptional sets and arithmetic derivatives found no matching proof. [Irving](https://arxiv.org/abs/1301.6372) studies large prime factors. Related GitHub search results included [an OEIS mirror](https://github.com/africamonkey/OEIS-Spider/blob/7cbc069b47ea504c99a845a429ac9b1bdab96139/prepare/data/data/A189759.txt). Coverage is incomplete and no claim of priority is made.

With Python 3.10 or later, Lean 4.33.1 and matching Mathlib, and pdfLaTeX, run in this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=ternary-exceptional-set main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=ternary-exceptional-set main.tex
~~~

Lean checks the transformations, collision identity, kernel description, two finite-field identities and the residue choices for Corollary 2. Python checks a signed weighted second moment, the count of solutions with prescribed signs, the exact Fourier factorization for a small period and residue lifts. Neither verifies the analytic proof. OpenAI Codex developed this preprint and its checks.

## Formal scope

The algebraic changes of variables, collision and local identities, and the two choices in Corollary 2. The prime estimates and exceptional set theorem are written proofs. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
