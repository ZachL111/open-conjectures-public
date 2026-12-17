# Short lists of divisors for rough weird numbers

[Preprint](cover.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

This unrefereed preprint gives a proposed divisibility theorem related to [Erdős 470(i)](https://www.erdosproblems.com/470). A weird integer is abundant and has no representation as a sum of distinct proper divisors. Its excess is $E(n)=\sigma(n)-2n$.

## A finite list and an exceptional set

Fix a large $B$ and consider weird integers $n$ with no prime divisor below $B$. Each column gives a list of integers, all at least $\exp(1.47487B^2)$. The lists can be chosen nested.

| $C$ | 1.703 | 1.786 | 1.911 | 1.962 | 2 | 2.023 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum list length | 1 | 2 | 7 | 13 | 25 | 47 |

| $C$ | 2.030 | 2.037 | 2.041 | 2.046 | 2.049 | 2.050 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum list length | 63 | 95 | 127 | 255 | 511 | 1023 |

- Every such $n$ with $\log(n/E(n))\le CB^2$ is divisible by a member of the list.
- Without any restriction on excess, at most $x\exp(-(C-o(1))B^2)$ such integers through $x$ escape the list. This holds uniformly in $x$ as $B$ tends to infinity.

The exceptions are multiples of a set of divisors $d>\exp(CB^2)$ satisfying $\sum_d d^{-s}\le\exp(-(sC-o(1))B^2)$ for each fixed $0.77\le s\le1$. Theorem 2 gives an estimate for the full range $1/2<s\le 1$.

The same table bounds the number of solutions of $|\sigma(n)-2n|=2$ with $\log n\le CB^2$ and no prime factor below $B$. Both signs count together. For example, the upper bound at $C=2$ drops from 31 to 25.

The argument is asymptotic. It does not supply explicit lists at a specified $B$ and leaves the existence of odd weird numbers open.

## Background and verification

Andrew Regnier's [common divisor argument](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/roughdensity.md) gives one divisor with exceptional upper density exponent 1.7. The preprint uses a [prefix with small signed excess](../pressure/), a [mixed moment for shifted primes](../shift/), a refinement of the [family of determinant inequalities](../multiplicity/), the progression idea in Regnier's argument, and a theorem of [Anavi, Pollack and Pomerance](https://math.dartmouth.edu/~carlp/sigmacongruence.pdf).

Run `sh verify.sh` with Python 3.10 or newer. The program computes the minimum cost at each support size, verifies the marginal costs and rational list thresholds and crossover values and tests 40,000 arithmetic progressions. The analytic estimates rely on the cited arguments. Independent human review and formal verification remain outstanding. OpenAI Codex assisted with derivations, manuscript preparation, internal review and code. No priority claim is made.
