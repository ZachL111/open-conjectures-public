# Lean verification of odd weird squares

[Manuscript](../squares.pdf) · [Main source](WeirdSquares.lean) · [Prime powers](PrimePowers.lean) · [Axiom audit](axioms.txt)

This companion project uses Lean 4.33.1 and Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`. The definitions use the finite sets `Nat.divisors` and `Nat.properDivisors`. The divisor sum is the sum of all positive divisors. A representation is a subset of distinct proper divisors.

## Scope

| Declaration in namespace `WeirdSquares` | Kernel-checked result |
|---|---|
| `rep_iff_excess` | Complementation trades a representation of the number for one of its excess. |
| `excess_two_primitive` | Every odd integer with divisor sum twice itself plus two is primitive weird. |
| `gap_of_weird_divisor` | If an odd number has a proper weird divisor, its excess is at least 3 and at least $1+5(\omega(n)-1)$. |
| `rows_weird_square` | Any odd number in one of the four rows is a weird square. This direction has no support restriction. |
| `rows_primitive_square` | With at least four distinct primes the same rows also imply primitivity. |
| `rows_of_candidates` | Under the stated small-prime and excess alternatives, weirdness forces the remaining prime exclusions. |
| `eight_prime_equivalence` | The equivalence on eight primes, with the earlier reduction supplied explicitly as the hypothesis `search`. |
| `deficiency_one` | The equivalence in Proposition 3, for each positive exponent. |
| `almost_perfect_plus_two` | If $c>1$ is odd and almost perfect, and $c+2$ is prime, all $c(c+2)^a$ for positive $a$ are weird. |

The reduction to `Candidates` uses the manuscript's interval arguments, signed searches and treatment of exceptional extensions. These steps remain outside Lean. The four-row sufficiency, parity proof, gap bound and Proposition 3 use no search assumption. No existence claim is made.

The module `PrimePowers` also contains the general `extension_criterion` and the `two_target_test` used in [the companion paper on carries](../../carries/).

## Reproduction

Run from this directory with Elan and Lake installed.

~~~sh
lake update
lake exe cache get
lake env sh verify.sh
~~~

The script compiles both source files into a temporary directory with warnings treated as errors. It prints the axiom dependencies of the audited declarations and compares the output with [axioms.txt](axioms.txt). Only propositional extensionality, classical choice and quotient soundness occur. OpenAI Codex assisted with the Lean formalization and checks.
