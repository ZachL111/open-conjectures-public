# Three primes above the cutoff

**Candidate result, 15 December 2026.** Let m be odd and deficient with m at least 315, deficiency a multiple of six, proper divisor sum s at least 0.96m, and every integer from 3 to s−3 a sum of distinct proper divisors. Then every odd weird multiple mt with coprime factors requires at least four distinct primes in t. Consequently an odd weird multiple of 1365 with an even exponent of 13 has at least twelve distinct prime factors.

The [paper](three.pdf) ([LaTeX](main.tex)) and code await independent review. This leaves [Erdős 470(i)](https://www.erdosproblems.com/470) open.

## Reproduction

Use Bash and Python 3.9 or later with assertions enabled. The general theorem has a direct algebraic proof. The first calculation is an optional cross-check. The corollary uses the depth-three extension of the companion calculation as well as earlier results.

```bash
set -eo pipefail
python3 -B polynomials.py | diff -u polynomials.txt -
PYTHONPATH=../nine python3 -B -c 'from deficiency import certify; certify(105,101,3,6,True)' | diff -u depth3.txt -
```

To repeat all earlier computations cited by the corollary, also run `bash ../nine/verify.sh`.

## Research record for 15 December 2026

[Yu’s cutoff](https://doi.org/10.5281/zenodo.24701743) and the [first companion](../main.tex) force any remaining three primes above the cutoff into a short interval when the deficiency is six. The [ten-prime note](../nine/main.tex) used trial division there for one exceptional prefix. Here the starting number varies, so primality tests alone do not work.

The key step compares a geometric upper bound with excess at exponents one and two. All nine possible offsets suffice. Translation by 315 gives a coefficient sign check over all larger bases. In a second derivation, shifting to $x=m-2$ removes the constant term from the leading coefficient of the upper comparison. Its sign is then governed by the sum of three offsets, and the zero case is controlled by their sum of squares. This removes the enumeration from the proof of the general theorem. The [interval argument for 815634435](../cluster/main.tex) then represents every surviving excess. Searches for odd weird numbers, the three-prime cutoff, deficiency six and the base 1365 returned no matching theorem. Priority is uncertain.

The next experiment is to extend the small positive deficiency calculation to four free prime bases after the power of 13.
