# Odd weird multiples of 815634435

**Candidate result, 15 December 2026.** An odd weird multiple of 815634435 must have at least five further distinct primes, hence at least eleven distinct primes in total. All exponents are unrestricted. [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.

[Paper](cluster.pdf) · [LaTeX](main.tex)

The argument shows that a hypothetical four-prime extension has its first three primes among four explicit offsets from a common integer. This reduces a search over a very large set of triples to 220361 cases. The calculation uses exponent ranges and integer inequalities for the final prime power.

## Reproduction

Run in this folder with Bash and Python 3.9 or later, with assertions enabled. Both programs import elementary integer routines from [the companion search](../nine/search.py).

```bash
set -eo pipefail
python3 -B cluster.py | diff -u cluster.txt -
python3 -B toy.py | diff -u toy.txt -
```

The first program verifies the numerical bounds, sieves the four progressions and excludes the surviving triples. The second directly adds divisor layers for the smaller examples 315 and 1155, testing the four-offset implication under the same inequalities. It checks 227135 triples and finds eleven gaps, all consistent with the implication. These smaller tests are diagnostics. They do not establish the lemma at 815634435.

## Sources and derivation on 15 December 2026

- [Amato, Hasler, Melfi and Parton, §5](https://www.sci.unich.it/~amato/papers/matparma16.pdf) suggest this specific base for odd weird numbers. [OEIS A087485](https://oeis.org/A087485) records its deficiency. Searches for the number and four additional primes found no matching exclusion. Priority remains uncertain.
- The [cutoff of Yu](https://doi.org/10.5281/zenodo.24701743) and [companion interval arguments](../nine/main.tex) handle small initial primes and reduce the excess to the lower end. The former three-prime reciprocal estimate fails at four. The new step uses the third prime to cover the remaining holes unless all three primes are close. Isolating the parity of these holes gives the four offsets.
- The [grp06 last-power test](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/excess630) inspired the two exact inequalities in the companion. Here they apply to each offset triple with its own target.

The result needs independent review. The next step is to combine this exceptional-prefix exclusion with the independent search at 1155.
