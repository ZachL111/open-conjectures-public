# Four conjectures of Guo and Wang

**[Paper](guo-wang.pdf)** · [LaTeX](main.tex) · [Derivations and sources](attempts.md) · [Checks](verify.sh)

December 15, 2026. **Candidate proofs and counterexamples, pending independent review.** We use [Guo and Wang, arXiv:1701.07016v2, Section 6](https://arxiv.org/pdf/1701.07016v2#page=8). Priority is uncertain, including possible overlap with [Li and Wang (2026)](https://doi.org/10.1007/s13398-026-01867-9), whose public preview reports a partial divisibility result.

| Question | Result in the draft |
|---|---|
| 6.1 | Laurent integrality for all integer exponents. The proposed positivity fails already at $m=n=2,s=1,t=2,r=j=0$. It holds for $s=t=1$. |
| 6.2 | Both assertions via two Vandermonde convolutions with a shared normalization. |
| 6.3 | Both assertions, including an extra divisor $[n_m]$ for positive moment index. |
| 6.4 | False at $(n_1,n_2)=(3,1)$ with $r=j=0$, giving $10/3$ at one and a pole at a primitive cube root. Both assertions hold for equal endpoints. Theorem 5 determines the exact reduced denominator for arbitrary cyclic lists. |

## Exact pole classification

In Conjecture 6.4 the reduced denominator, ignoring powers of $q$, is a product of distinct cyclotomic factors $\Phi_d$. It is independent of $r$ and $j$.

- The order $3$ occurs precisely when the residues start with $0$, all are $0$ or $1$, and consecutive zeros do not occur even across the closing edge.
- An order $d\ge4$ occurs precisely when the length is even and the residues modulo $d$ alternate $0,-2,0,-2,\ldots,0,-2$.

For instance $(12,10)$ has orders $3,4,6,12$, and $(3,1,1)$ has order $3$. The [denominator test](denominators.py) independently divides the original sum and checks minimality. It matched all [6,953 cases](denominators.log), including 458 with poles. Section 6 also gives a positive multiple for every list in the conjectured range of $j$. Whether the minimal clearing factor always gives nonnegative coefficients remains open here.

## Reproduction

Run **./verify.sh** here with Python 3.9 or later and assertions enabled. The scripts compare exact Laurent coefficients, test the counterexamples, and compare the transfer expansion with the defining sums. These are supplementary finite checks. The proofs in the draft are algebraic. See [attempts.md](attempts.md) for the derivations, discarded approaches, provenance and search limits.
