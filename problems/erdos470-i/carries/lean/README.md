# Lean verification of prime-power stabilization

[Paper](../carries.pdf) · [Carry argument](Carries.lean) · [Excess five](Five.lean) · [Axiom audit](axioms.txt)

Use Lean 4.33.1 and Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`. Keep [the companion squares project](../../squares/lean/) at its relative path in the repository. This directory's script recompiles both shared modules from their sources.

~~~sh
lake update
lake exe cache get
lake env sh verify.sh
~~~

The script checks four modules in a temporary directory with warnings treated as errors, then compares its axiom audit with [axioms.txt](axioms.txt). The only dependencies reported are propositional extensionality, classical choice and quotient soundness.

## Scope

All declarations are in the namespace `WeirdSquares`. The variables range over natural numbers. The hypotheses include positivity of the base and primality of the new factor wherever required.

| Statement | Lean declaration |
|---|---|
| Equivalence between a divisor representation and one carry step with a shorter residual representation | `residual_succ` |
| Invariance of the finite carry range | `cap_closed` |
| Bound on the length of a shortest successful path | `first_le_cap` |
| Representation at any exponent forces representation at the cap | `rep_at_cap` |
| Abundance anywhere forces nondeficiency at the cap | `nondeficient_at_cap` |
| Eventual constancy of weirdness for every positive base and fresh prime | `stabilization` |
| Tests for excesses 7, 11 and 15 with the specified small primes | `two_target_test` in [PrimePowers.lean](../../squares/lean/PrimePowers.lean) |
| Two-stage test for excess 5 at multiples of 7 | `five_test` |
| Example of a change at exponent two with base 10 and prime 7 | `switch_at_two` |

No search results or unproven classification of odd weird numbers are assumed. The claims concerning odd weird numbers are implications, and no example is produced. OpenAI Codex assisted with the proofs and verification.
