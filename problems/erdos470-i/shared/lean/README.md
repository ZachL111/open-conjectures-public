# Extra divisibility in the determinant

This companion to [the preprint](../shared.pdf) uses Lean 4.33.1 and Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake exe cache get` followed by `lake env sh verify.sh` in this directory. [Shared.lean](Shared.lean) prints the axiom dependencies of the results. Only the usual Lean axioms are used.

| Theorems | Scope |
|---|---|
| `geometric_dvd` | A geometric sum of length $a$ divides one with the same base and length a multiple of $a$. |
| `remove_base` | The product of local sums of common lengths times the exclusive product divides the first full product. |
| `extra_factor` | Any common divisor of the two exclusive products supplies additional divisibility in the signed determinant. No coprimality assumption on that extra factor is needed. |
| `shared_charge`, `exclusive_charge` | The local cost inequalities for shared and exclusive exponents. |

The products are indexed by a finite set of natural numbers with two functions specifying exponents. The application to actual divisor sums uses multiplicativity on prime powers. That application, the existence of a large common factor, prime-distribution estimates and the final asymptotic theorems are outside the Lean proof.
