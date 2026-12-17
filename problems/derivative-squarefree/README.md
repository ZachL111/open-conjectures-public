# Squarefree values of the arithmetic derivative

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed density formulas for arithmetic derivatives · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](derivative-squarefree.pdf) · [Source](main.tex) · [Finite arguments in Lean](lean/SquarefreeDerivative.lean) · [Lean transcript](lean.txt) · [Python checks](verify.py) · [Python transcript](verify.txt)

Let $D(p)=1$ for primes, $D(1)=0$, and $D(ab)=aD(b)+bD(a)$. For squarefree inputs with a squarefree arithmetic derivative the proposed count is

$$
\#\{n\le X:n,D(n)\text{ squarefree}\}
=CX+B\frac{X}{\sqrt{\log X}}+
 O_\epsilon\left(\frac{X}{(\log X)^{3/4-\epsilon}}\right),
\quad C=\prod_p(1-2/p^2+1/p^3),\quad B>0.
$$

[D. Phillips, claims C30–C36 and C42](https://github.com/duggiephresh/erdos-307/blob/8684231efa43390e5974866c1242655557e4d03b/CLAIMS.md) gives a lower density of at least $C\log 2$, an upper density at most $C$, and a prediction of a second term on the scale $X/\log X$. Theorem 1 would establish the density $C$ and disprove that prediction. The proof singles out two Fourier characters of order six. Their prime average is $1/2$ and their combined coefficient is strictly positive.

Theorem 2 permits a separate prohibited power $p^{t_p}$ of each prime with $2\le t_p\le p$, and upper bounds on the input exponents. It includes [all squarefree derivatives](https://oeis.org/A328393). Corollary 6 gives the following natural densities, with the displayed digits justified by rational product bounds. Here $\mathcal U$ is the set of positive integers divisible by no $p^p$ and $R(n)=\operatorname{rad}(n)D(n)/n$.

| Question | Event for $n>1$ | Proposed mean |
|---|---|---|
| [A368915](https://oeis.org/A368915) | $D(n)\in\mathcal U$ | 0.58608065 |
| [A341996](https://oeis.org/A341996) | $D(n)\notin\mathcal U$ | 0.41391935 |
| [A360111](https://oeis.org/A360111) | $n\in\mathcal U$, $D(n)\notin\mathcal U$ | 0.13590958 |
| [A368914](https://oeis.org/A368914) | $R(n)\in\mathcal U$ | 0.76966568 |
| [A368913](https://oeis.org/A368913) | $R(n)\in\mathcal U$, $D(n)\notin\mathcal U$ | 0.18358503 |

In particular A360111 would differ from the suggested $0.13585793$. Within $\mathcal U$ the relative density of $D(n)\in\mathcal U$ is $0.81175704$ in increasing order. The [previous Lean proof of A368916](https://github.com/lefttosolve2/open-math-agents/blob/eb9aef3e661c0d546be63dca87658b2c8d80e17a/proofs/oeis-a368916.lean) gives $0.86414207$ in primorial digit order. The two enumerations sample the same set with different limiting frequencies.

## Prime derivatives

Write a squarefree composite as $n=mq$ with $q$ the largest prime factor. Then $D(n)=D(m)q+m$. Theorem 7 evaluates the full sum of the prime-pair prediction in [Phillips, §2.1](https://github.com/duggiephresh/erdos-307/blob/8684231efa43390e5974866c1242655557e4d03b/derivative-density/push/NOTES.md) as asymptotic to $X/\log X$. It also gives the unconditional upper bound $O(X/\log X)$ for the actual [prime count](https://oeis.org/A157037), dropping the $(\log\log X)^2$ loss in C44. The predicted asymptotic for that actual count in C45 remains open here. The paper leaves Erdős 307, binary Goldbach and the twin-prime conjecture open. The case $m=2$ would require a lower bound at a single fixed coefficient.

## Arguments to check

1. For large $p^2\mid D(n)$ seek a squarefree divisor $a$ of $n$ substantially larger than $p$ for which $a/P^-(a)$ is substantially smaller than $p$. For fixed $n/a$ the reduced fractions $D(a)/a$ agree modulo $p^2$. Their real spacing yields an upper bound after summation.
2. Multiply the large prime factors in descending order. If the product comes too close to $p$, omit the last factor and try again. Two near hits force a prime factor to be comparable to a consecutive product of later factors. A spare prime beyond this block gives the needed saving. Near the largest possible $p$ a separate square-root congruence applies.
3. Truncate inclusion-exclusion at the first product above a logarithmic threshold. Ramanujan sums separate frequencies with zero prime mean. For the others use [Granville–Soundararajan, Corollary 1](https://arxiv.org/abs/math/9911246) and [de la Bretèche–Tenenbaum, Theorem 1.2](https://arxiv.org/abs/2010.12929).
4. Uniform local bounds give bounded moments of the singular-series weight. Excluding by inclusion-exclusion the primes above a fixed power of $X$ supplies the local laws after removing the largest prime factor.

## Sources and verification

Web, arXiv full-text, GitHub code and commit searches covered squarefree values, arithmetic derivatives, Erdős 307, the sequence identifiers, the constant in C36 and related distribution questions. In addition to Phillips and the primorial-order proof, related work includes [Ziller, Lemma 5.1](https://arxiv.org/abs/2310.15628), [Bourgain–Garaev on reciprocal sums](https://arxiv.org/abs/1309.1124), the [LeanOpenProblems statement of A341996](https://github.com/epoch-research/LeanOpenProblems/blob/6d71225ff2a3793a48d85b46c8c329d6046c473d/apn/data/oeis/Sources/341996_243fef75.lean), and Phillips C76 on one-prime distributions. We found no matching proof of the two-term estimate. Coverage is incomplete and we make no priority claim.

Using Python 3.10 or newer with assertions enabled, Lean 4.33.1 with matching Mathlib, and pdfLaTeX, run in this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=derivative-squarefree main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=derivative-squarefree main.tex
~~~

Lean verifies primitivity, recovery of the denominator, determinant divisibility, the bound on a sorted list of fractions and the single-omission argument under explicit finite hypotheses. Python checks finite instances of these steps, Fourier grouping and truncation, Euler products, the secondary coefficient identity and local factors for prime pairs. Neither checks the full analytic argument. OpenAI Codex developed this preprint and the verification files.


## Formal scope

Reduced fractions and a determinant identity, the packing estimate and the divisor omission calculation. The asymptotics and prime estimates are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
