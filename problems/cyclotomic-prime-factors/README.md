# Small prime factors of cyclotomic values at primes in an arbitrary set

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Threshold theorem with an application to odd perfect numbers · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:37:41Z

[Paper (PDF)](cyclotomic-prime-factors.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Results](verify.txt) · [Lean](lean/Overlap.lean) · [Axioms](lean/checked.txt)

Let $A$ be any finite set of primes at least $P$ with $\sum_{p\in A}1/p\le K$. Fix $0<\theta,\delta<1$. The threshold exponent in the preprint is

$$I(\theta)=1-\theta+\theta\log\theta.$$

- If $0<\beta<I(\theta)$, all but $o(1)$ of the reciprocal mass lies on primes $p\in A$ such that **every** cyclotomic value $\Phi_j(p)$ for $1\le j\le(\log P)^\beta$ has more than $\theta\log\log P$ distinct prime factors outside $A$ up to $p^\delta$. The estimate is uniform in $A$. It imposes no upper bound on the size of its largest prime.
- If $\beta>I(\theta)$, almost every prime in $[P,2P)$ fails that condition at some odd prime index, even if all small factors count. This transfers to $[P,P^2]$, whose reciprocal prime mass tends to $\log 2$.
- The preprint makes no claim for equality. At $\theta=0$ it establishes the first assertion, requiring at least one factor.

For a hypothetical odd perfect number $N$ with least prime factor $P$, the primes $p\mid N$ with even exponent and least prime factor of $v_p(N)+1$ larger than $(\log P)^{1-\varepsilon}$ have reciprocal sum $\log 2+o(1)$ for every fixed $0<\varepsilon<1$. At cutoff $c\log P$ the lower bound is $\gg_\varepsilon(\log P)^{-\varepsilon}$ for an absolute $c>0$ and each $\varepsilon>0$. These estimates hold without restricting the number of prime divisors. Existence remains open.

## Proof points for review

1. For each $j$, a weight measures how many primes outside $A$ in the progression $1\bmod j$ have appeared so far. Its decay pays for the part of this progression that is missing from $A$. To bound the remaining cost the proof squares a sum of weighted progression indicators, using the exact overlap factor $\varphi(\gcd(j,k))$.
2. A randomized upper sieve tests the lower tail for the number of small factors. Sifting in a progression as well as over all integers lets the mass estimate use only the successful primes on its right side.
3. For the converse, truncate to a middle range of prime divisors and compare joint probabilities via the Chinese remainder theorem and Bonferroni inequalities. At a given modulus two distinct orders are mutually exclusive. The error of substituting independent events is small after removing the initial range.
4. A sufficiently high fixed moment bounds the exceptional **integers** by $o(P/\log P)$. A second sieve controls small and large omitted factors on primes satisfying each middle-range event, avoiding any independence assumption about those tails.

## Checks

Run with Python 3.9+, Lean 4.33.1 and the pinned Mathlib revision, and TeX Live with Latin Modern. If Mathlib is already on the Lean search path, run the following from this directory.

~~~sh
sh verify.sh
pdflatex -no-shell-escape -halt-on-error -jobname=cyclotomic-prime-factors main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=cyclotomic-prime-factors main.tex
~~~

For a new Lake environment, use the [Lean instructions](lean/README.md). The main script compares the Python transcript. The separate Lean script checks the two finite inequalities. Python checks small order counts, overlaps, random sieve weights, the two-order distribution over a full period and Bonferroni bounds. Lean proves two finite real inequalities under explicit hypotheses. Neither check certifies the analytic estimates or the threshold theorem.

## Prior work

- [Fletcher, Nielsen and Ochem](https://mathdept.byu.edu/~pace/OPNSieves_web.pdf), [Yamada](https://math.colgate.edu/~integers/u91/u91.pdf) and [Hexagon 2612.00265v2](https://hexagonmath.org/2612.00265v2) study sieves for restricted exponents. The last paper is the source of the individual progression idea. [Preprint 128](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/odd-perfect-exponents/) supplies the averaging idea in Lemma 4.
- [Kumchev’s notes](https://tigerweb.towson.edu/akumchev/distributionofprimesnotes.pdf) state the distribution estimates used in the paper. [Ford](https://arxiv.org/abs/2408.03803) studies probabilistic models for shifted primes.
- Web, arXiv and GitHub searches included prime factors of cyclotomic polynomials, sieve estimates for odd perfect numbers, shifted prime factors, Poisson approximation, large deviations and cyclotomic closure. The closest GitHub hit on [closure defects](https://github.com/raphaelchristi/cyclotomic-closure-defects) concerns factorization identities for particular polynomials. No identical threshold result was located in this search. Independent review and priority assessment remain open.

OpenAI Codex developed this argument and the accompanying checks.

## Formal scope

Lean checks a finite weighted second moment and absorption under explicit assumptions. It does not establish the analytic inputs or the threshold. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
