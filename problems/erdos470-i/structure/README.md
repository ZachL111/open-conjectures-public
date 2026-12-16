# Three divisibility restrictions on odd weird numbers

**2026-12-15 · Candidate computer-assisted partial result.** [Paper](structure.pdf) · [LaTeX](main.tex) · [Proof calculation](check.py) · [Recorded output](check.txt)

An odd weird multiple of any of $315$, $1155$ and $1365$ must have at least nine distinct prime divisors. For a multiple of $1365$ with an odd exponent at $13$, the lower bound is twenty-five. The exponents and the total size of the number are unrestricted. This leaves the existence question in [Erdős Problem 470(i)](https://www.erdosproblems.com/470) open.

## Dated derivation and sources

All searches and calculations here were on 15 December 2026.

1. I consulted the [problem list](https://www.erdosproblems.com/470), [Benkoski and Erdős](https://www.renyi.hu/~p_erdos/1974-24.pdf) for the original question, [Fang, arXiv:2207.12906v1](https://arxiv.org/abs/2207.12906v1) for the ordered prime search and size exclusions, and the [aiXiv index](https://aixiv.online/problems/erdos-470) for recent preprints. I used the 1 December 2026 Zenodo records and source files of Yi Yu, [block criterion](https://doi.org/10.5281/zenodo.24701743) and [prime-power cutoff](https://doi.org/10.5281/zenodo.24701729). The interval at three and the initial cutoff argument are due to that work for $1155$.
2. A first attempt to propagate the gap bound by adding all layers of divisors in increasing order ran into gaps at intermediate composite multiples. I instead used the first two large primes simultaneously. The subset sums from three layers contain a central interval by a short quotient and remainder argument. Proper divisors in the fourth layer, with both new primes present, have consecutive sums at distance at most twice the product of those primes. This is enough to join the translates. A complete set of residues modulo either prime then allows arbitrary increases to its exponent.
3. For the subsequent primes it suffices to propagate a wider central interval while keeping all gaps bounded by six. I used divisibility of the prefix deficiency to reduce the exceptional case to a final prime with deficiency six. The remaining possible small excesses are checked by bit vectors and a recursion that splits unbounded exponent ranges only when needed. The treatment of $1365$ uses the exact formula at powers of $13$ and divisibility by $42$ at odd exponents.
4. Searches for the three specific bases, support bounds, deficient cores and small excesses included the [ProofAtlas summary](https://www.proofatlas.ai/collaboration/odd-weird-numbers/), which discusses the two-hole example $315$ and an excess-$630$ equation. I found no earlier proof of the stated support bounds. Priority remains uncertain. The project’s separate arithmetic investigation also uses subset intervals and exponent boxes. The calculations and the two-large-prime argument here were developed independently.

## Reproduction

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The proof depends on the computation. It tests 2,433 exponent boxes for the auxiliary deficiency-six equation and 2,845 pairs of first large primes. It terminates after 496,577 recursive calls in the excess exclusions. The parameters are fixed in the file and no external data or third-party modules are used. The arithmetic is integral throughout. No independent code review or complete machine formalization is claimed.

The interval endpoints for a repeated prime and the transition to exponent one at a large last prime were checked again during integration. The next step is to improve the bound by controlling the additional small-deficiency cases.
