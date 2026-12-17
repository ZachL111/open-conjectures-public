# Height bounds for odd weird squares of excess seven or eleven

Zachary J. Lewis · 17 December 2026

[Preprint](height.pdf) · [LaTeX](main.tex) · [Verification transcript](verify.txt)

This computer-assisted preprint concerns [Erdős problem 470(i)](https://www.erdosproblems.com/470). Write the excess as the divisor sum minus twice the number. Together with [the square reduction](../squares/), [the excess-five exclusion](../five/) and [the companion excess-fifteen exclusion](../fifteen/), the result gives two remaining equations for odd weird squares with at most eight distinct prime divisors.

Each row requires exactly eight distinct primes beginning with 3 and 5. The listed forbidden primes must be absent.

| Excess | Forbidden primes | Necessary size |
|---:|---|---:|
| 7 | 7 | Greater than 10^90 |
| 11 | 7, 11 | Greater than 10^80 |

The converse uses only the prime count, first two primes, forbidden primes and excess. The bounds are consequences of the search. Neither row is known here to have a solution. Larger supports and nonsquares remain open.

## What was checked

The seven-prime runs impose no size bound. They repeat the two excess cases needed from [Regnier's seven-prime exclusion](https://github.com/AndrewRegnier/erdos-470/blob/main/research/erdos470/constructive/squareclosure.md) and the two initial supports needed from [Shnoudi's stronger almost-perfect result](https://ai.vixra.org/pdf/2610.0070v1.pdf). These external computations are credited in the paper and are not prerequisites for the theorem.

At eight primes, the search separates intervals for the sixth prime with large upper endpoints. It checks 142,917 complete five-prime tuples at excess seven and 162,745 at excess eleven. Of these, 41 and 7 respectively return to the direct pair search. The other tuples are excluded by a nonresidue or by checking the possible square roots of the remaining factor. A product and remainder tree handles millions of lifts in batches.

## Reproduction

From this directory run

```sh
sh verify.sh
```

Use 64-bit Linux with an AVX-512F processor, Bash or a POSIX shell, GNU C++17 supporting unsigned 128-bit arithmetic, strict binary64 arithmetic with rounding to nearest, GMP with its C++ interface and Python 3.9 or later. Use the supplied compiler flags. Leave all assertions enabled. Several gigabytes of free RAM and tens of minutes of CPU time are advisable. The script builds in a temporary directory and compares the complete output with `verify.txt`. An assertion failure, a resource limit or an incomplete traversal gives no certificate.

- `pairs.cpp` searches the prime and exponent ranges. Height parameter zero selects seven primes and no upper bound. A positive parameter selects eight primes with that power of ten as ceiling. Supplying a residual file revisits the listed tuples with deferral disabled.
- `roots.txt` provides local negative Jacobi witnesses, checked on input. `moduli.txt` supplies selected prime factors of geometric sums. `cert.txt` supplies recursive primality witnesses. None of the factor lists must be complete.
- `batch.cpp` checks the witnesses, reconstructs roots modulo full prime powers, checks all the necessary lifts and writes the residual file.
- `audit.py` reconstructs the exact five-prime tuples and bounds using separate integer arithmetic and reports file digests. `checks.py` verifies the small numerical claims in Section 6.
- `controls.cpp` and `batch_controls.cpp` exercise the two filters on constructed inputs. These checks are supplementary.

The transcript combines the component runs. The verifier combines the seven-prime and eight-prime entry points in one executable. Both approaches use the same search logic for each row. The proof and programs are unrefereed and have not undergone full formal verification.
