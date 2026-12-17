# The three largest prime factors of an odd weird number

[Preprint](largest.pdf) · [LaTeX source](main.tex) · [C++ verifier](verify.cpp) · [Transcript](verify.txt)

**17 December 2026 · Proposed necessary conditions for [Erdős 470(i)](https://www.erdosproblems.com/470).** If an odd weird number exists, its three largest distinct prime factors, in decreasing order, are at least 89, 61 and 31. The bounds apply simultaneously. No bound on the number itself or on the exponents is imposed.

| Cutoff | Number of distinct primes above the cutoff in this search | Consequence using earlier rows |
|---:|---:|---|
| 83 | 0 | At least one prime is at least 89 |
| 59 | 1 | At least two primes are at least 61 |
| 29 | 2 | At least three primes are at least 31 |

The argument passes to a least nondeficient divisor. Along an exponent search, a certificate for a central interval of divisor sums can fail at a large prime. In that case the preceding divisor must have a small positive deficiency. A common factor of that divisor and its divisor sum restricts both this deficiency and the alternative of small final excess.

## Reproduction

Run `sh verify.sh` in this directory with a C++17 compiler supporting undefined behavior checks, a 64-bit long and the GMP and GMPXX development libraries. Both runs use the same source and proof. They vary the branching thresholds, interval construction and prime filters. The second omits a Jacobi symbol test. Primality filters are used only to reject composites. Variations in the composites retained by different GMP versions could affect the diagnostic counts. A resource limit, assertion failure or unresolved endpoint invalidates that run. The published parameters are the six rows in `verify.txt`.

The proof builds on the [six-prime](../arithmetic/) and [seven-prime](../arithmetic/seven/) papers. [Nawaf's earlier work](https://github.com/Epiqplayz/erdos-470-odd-weird-smoothness) excludes odd weird numbers whose prime factors are at most 43. This AI-assisted preprint relies on a written reduction and finite computations. Independent peer review, formal verification and a full priority check remain outstanding.
