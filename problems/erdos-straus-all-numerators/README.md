# Three unit fractions across all numerators

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**An average bound and a listing algorithm · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](erdos-straus-all-numerators.pdf) · [Source](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

For each prime $p\le X$ and every positive numerator $m$, count the triples $x\le y\le z$ with $m/p=1/x+1/y+1/z$. Repetitions are allowed. Theorem 1 proposes an upper bound of $O(X\log^3 X\log\log X)$ for the total number of these records. It also gives a deterministic algorithm to list them all in $X(\log X)^{O(1)}$ bit time and space, allowing batch factorization.

| Quantity summed over primes up to $X$ | Result |
|---|---|
| Distinct solvable numerators | [Luca and Pappalardi](https://arxiv.org/abs/1905.06151) give a lower bound of order $X\log^3 X$ |
| Distinct solvable numerators | [Mond and Portier](https://doi.org/10.1007/s40993-022-00339-4) give the upper bound $O(X\log^3 X(\log\log X)^2)$ |
| All representations including multiplicity | The preprint gives the upper bound $O(X\log^3 X\log\log X)$ |

**Erdős–Straus remains open.** The estimate does not guarantee any particular prime appears with numerator four. Even a sharp average count could miss individual cases.

## Reproduction

Use Python 3.9 or later with assertions enabled and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-all-numerators main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-all-numerators main.tex
~~~

The tests compare the row enumeration against a direct search through ordered denominators for every numerator and prime through five cutoffs. The largest cutoff gives 7,318 triples in 795 numerator-prime pairs. The reference implementation uses scalar modular reductions at the product-tree nodes and checks every divisor list by trial division. It also checks the quadratic root inequality on 6,000 coefficient-modulus pairs. These computations do not establish the analytic bound or implement the fast arithmetic required for the complexity estimate. The paper has no formal proof.

## Prior work and scope

- The [Elsholtz–Tao polynomial divisor estimate](https://terrytao.wordpress.com/wp-content/uploads/2011/07/egyptian-count13.pdf#page=20), Theorem 7.1, and the [Pomerance–Weingartner parameterizations](https://math.dartmouth.edu/~carlp/ESS-ExceptionsV8.pdf) are central. The paper retains the weight $q/\varphi(q)$ inside the divisor sums. A character-sum argument averages over both free coefficients in the quadratic case. This avoids paying the largest possible value of the totient weight separately. The remaining logarithmic loss comes from the prime progressions near the top of the range.
- [Dahan](https://arxiv.org/abs/2608.24035v2), [Nano-AI](https://github.com/Nano-AI/erdos-straus/blob/52d6a9f45ddc15d69f196591eac1a9c38b583b56/article/interval-sieve.tex) and the [prior project paper](https://github.com/ZachL111/open-conjectures-public/blob/main/problems/erdos-straus-packets/main.tex) discuss interval algorithms. The method here reuses the product-tree idea for the simultaneous list across all numerators. It allows extracting prime divisors. The restriction in Dahan’s factorization question is a separate issue.
- A recent [preprint of X. Hu](https://hexagonmath.org/pdf/2612.02171v1) concerns a subpower count at a single denominator via a geometric input. That argument has not been verified here. The present proof is independent of that claim.
- Searches covered the web, arXiv, direct GitHub code and commit queries, including variants of ternary Egyptian fractions, all numerators, prime denominator, Mond–Portier, Luca–Pappalardi, divisor estimates and interval algorithms. Some GitHub commit searches were rate-limited. No assertion of priority follows from the search.

AI assisted the proof development, search, writing and tests. Independent review of the mathematical argument and its novelty is needed.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
