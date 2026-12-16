# A lower bound from a common divisor

**Candidate result, 15 December 2026.** Suppose m is odd, at least 315, with proper divisor sum s between 0.96m and m exclusive of m. Suppose m−s is divisible by six and every integer from 3 to s−3 is a sum of distinct proper divisors. For an odd weird multiple mt with coprime factors, t has strictly more than gcd(m, σ(m)/2) distinct prime divisors.

[Paper](gcd.pdf) · [LaTeX](main.tex)

The argument gives a stronger estimate at the first cutoff failure and a multiplicative bound along chains of primes dividing earlier divisor sums. Among the conditional examples, an odd weird multiple of 1365 and 30941 whose exponent of 13 is 4 modulo 10 would have at least 92830 distinct prime factors. This does not establish that any such number exists.

Run `python3 -B check.py` and compare with [the small arithmetic transcript](check.txt). The program checks the residue count, four rows of integer offsets, one rational inequality and both example primes. The remainder of the proof requires independent mathematical review.

## Sources and derivation on 15 December 2026

- [Erdős 470(i)](https://www.erdosproblems.com/470) supplies the question. [Yu](https://doi.org/10.5281/zenodo.24701743) supplies the cutoff. The [starting families](../main.tex) and [three-prime argument](../three/main.tex) are companion results.
- The common divisor divides the half-deficiency at every subsequent prefix. The strict estimate follows by using coprime residues modulo 210 and keeping the quadratic term of the logarithm. The interval forces divisibility by 105, which restricts the offsets even for small half-deficiencies.
- [Brent and Cohen, p. 432](https://maths-people.anu.edu.au/brent/pd/rpb100.pdf) discuss factor chains for odd perfect numbers. Here each prime in a chain already belongs to the hypothetical weird multiple. It can be introduced early enough to preserve the interval and contributes to the common divisor. Searches for odd weird numbers, prime-power divisor sums and factor chains found no matching theorem. Priority is uncertain.

The next step is to test whether the estimate can be strengthened when no primes divide earlier divisor sums.
