# The three largest prime factors of an odd weird number

[Preprint](largest.pdf) · [LaTeX source](main.tex) · [C++ verifier](verify.cpp) · [Transcript](verify.txt) · [Lean project](lean/)

**Version 2 · 17 December 2026 · Proposed necessary conditions for [Erdős 470(i)](https://www.erdosproblems.com/470).** If an odd weird number exists, its three largest distinct prime factors, in decreasing order, are at least 101, 67 and 31. The bounds apply simultaneously. No bound on the number itself or on the exponents is imposed.

| Cutoff | Number of distinct primes above the cutoff in this search | Consequence using earlier rows |
|---:|---:|---|
| 97 | 0 | At least one prime is at least 101 |
| 61 | 1 | At least two primes are at least 67 |
| 29 | 2 | At least three primes are at least 31 |

The argument passes to a least nondeficient divisor. Along an exponent search, a certificate for a central interval of divisor sums can fail at a large prime. In that case the preceding divisor must have a small positive deficiency. A common factor of that divisor and its divisor sum restricts both this deficiency and the alternative of small final excess.

Version 1 gave lower bounds of 89, 61 and 31. Version 2 adds a shorter certificate test and a formalization of the divisor decomposition, interval transfer, gap estimates and small-deficiency implication. The finite search remains outside Lean.

## If the third largest prime is 31

There are just two possibilities for the primes through 31. In both cases the second largest prime $q$ and largest prime $r$ satisfy $100000<q<500000000$ and $q<r$.

| Primes through 31 | Consequence |
|---|---|
| 3, 11, 13, 23, 29, 31 | For a minimal example either the excess is 6 or 18, or removing the entire power of $r$ leaves deficiency at most 10. |
| 5, 7, 11, 13, 17, 19, 29, 31 | The number must be minimal with excess 10. The exponents at 5, 11, 17 and 31 must be 1, 4, 2 and 1. |

A minimal example with third prime 31 has a common factor with its divisor sum. In particular every odd solution of $\sigma(n)=2n+2$ has third largest prime at least **37**.

The supplementary searches have four parts. Parts 1 and 4 perform the initial split by the least prime. Part 2 excludes the first list through $q=100000$. Part 3 excludes its coprime case in the remaining range allowed by the prime powers. The [rational verifier](ratio.py) checks the ratio bounds and two interval certificates.

## Reproduction

Run `sh verify.sh` in this directory with Python 3.10 or later, a C++17 compiler supporting undefined behavior checks, a 64-bit long and the GMP and GMPXX development libraries. Both runs use the same source and proof. They vary the branching thresholds, interval construction and prime filters. The second omits a Jacobi symbol test. Primality filters are used only to reject composites. Variations in the composites retained by different GMP versions could affect the diagnostic counts. A resource limit, assertion failure or unresolved endpoint invalidates that run. The published parameters are the fourteen search rows in `verify.txt`.

The proof builds on the [six-prime](../arithmetic/) and [seven-prime](../arithmetic/seven/) papers. [Nawaf's earlier work](https://github.com/Epiqplayz/erdos-470-odd-weird-smoothness) excludes odd weird numbers whose prime factors are at most 43. [Andrew Regnier](https://github.com/AndrewRegnier/erdos-470/blob/main/research/erdos470/pilot/densitygrid.md) also reports a 61-smooth exclusion. This AI-assisted preprint relies on a written reduction and finite computations. Independent peer review, full formal verification and a full priority check remain outstanding.
