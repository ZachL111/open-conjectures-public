# Finite arguments for the excess of a weird number

This companion to [the preprint](../pressure.pdf) uses Lean 4.33.1 with Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`.

Run `lake exe cache get` followed by `lake env sh verify.sh` in this directory. [Pressure.lean](Pressure.lean) prints the axiom dependencies of the theorems. Only the usual Lean axioms are used.

| Theorems | Scope |
|---|---|
| `paid_tail`, `subtract_cut` | A representation of the integer immediately below $w/s$ by distinct proper divisors gives the required lower bound on the reciprocal divisor tail. Subtracting this from an assumed upper bound leaves at most $2/w$. |
| `geom_odd`, `marked_even` | The geometric sum at an odd exponent contains $q+1$ as a factor. Under the stated divisibility hypotheses the exponent must be even. |
| `local_cost`, `prime_cost` | The termwise and finite summed cost inequality with nonnegative weights, a fixed cutoff and an allowance for small positive even exponents. The terms outside the cutoff can be placed in the finite set with marking disabled. |
| `density_threshold` | The implication $a>11/20$ from the limiting covariance and mass inequalities, assuming $2/11<c\le1/4$. |

The representation and upper bound at the cut are hypotheses. The construction of the prefix, the application of multiplicativity, the distribution of prime factors of the shifted primes, all limiting estimates, the independent numerical input for $0.5606$ and the final theorem are outside this formalization.
