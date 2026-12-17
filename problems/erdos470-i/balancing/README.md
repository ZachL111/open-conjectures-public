# Balancing divisors in two arithmetic congruences

[Preprint](balancing.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

This unrefereed preprint gives a proposed counting theorem relevant to [Erdős 470(i)](https://www.erdosproblems.com/470). It leaves the existence of an odd weird number open.

## How sparse can small excess be?

For every fixed $K>0$ and all sufficiently large $X$, the number of weird integers $n\le X$ with $\sigma(n)-2n\le (\log n)^K$ is at most

$$
\sqrt X\exp\left(-\delta\frac{(\log\log X)^2}{\log\log\log X}\right)
$$

for an absolute $\delta>0$. The same estimate applies to **all** integers with $|\sigma(n)-2n|=2$. An odd integer with excess two would be weird. In each set the series $\sum_n(\log n)^B/\sqrt n$ converges for every fixed $B\ge 0$.

The theorem counts sporadic solutions of $bF(n)=an+c$ simultaneously for $F=\sigma,\varphi$ and $1\le a,b,|c|\le(\log X)^K$. A solution is regular if $n=mp$ for a prime $p$ not dividing $m$ with $bF(m)=am$. The other solutions are sporadic. This covers the sporadic solutions of both $\sigma(n)\equiv c\pmod n$ and $n\equiv c\pmod{\varphi(n)}$, including composite Lehmer numbers when $c=1$ in the second congruence.

## Proof idea

Knowing a divisor made up of full prime powers restricts the cofactor to an arithmetic progression. The proof tries to split the prime factors into two products of size near $\sqrt n$ while retaining all small primes on one side. When this succeeds with room to spare, the ratio $F(V)/V$ of that side is so tightly constrained that one can recover part of $V$ from the rest.

When both choices of the splitting point nearly tie, assign the two adjacent primes to opposite sides and repeat on the smaller primes with the colors reversed. Three consecutive steps give an interval restriction on the logarithm of a prime in one of the products. Disjoint triples give simultaneous restrictions on the same product. Summing reciprocal prime weights over these intervals gives a saving larger than every fixed power of the logarithm. Sections 4 and 5 contain this argument.

## Background and verification

The argument uses ideas from [Anavi, Pollack and Pomerance](https://math.dartmouth.edu/~carlp/sigmacongruence.pdf) and Andrew Regnier's notes on [recovering factors](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/crossmesh.md) and [the parity bound](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/paritycount.md). Related counting results include [Luca and Pomerance](https://math.dartmouth.edu/~carlp/Lehmer0.5.pdf) and [Kwan and Miller](https://arxiv.org/abs/2406.06892).

Run `sh verify.sh` with Python 3.10 or newer. The script checks elementary arithmetic identities on proper unitary divisors for integers up to 10,000 and tests 459 exact integer models of the balancing argument. The simulated log weights are chosen to force long runs of nearly equal choices. They do not represent actual solutions of either congruence. The proof is analytic and independent of these finite checks.

OpenAI Codex assisted with mathematical derivations, verification, code and manuscript preparation. Independent human review and formal verification remain outstanding. No priority claim is made.
