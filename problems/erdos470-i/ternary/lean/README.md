# Three-prime certificate

Run `lake update` and `lake exe cache get` here, followed by `lake env sh verify.sh`. The project uses Lean 4.33.1 and pins Mathlib in `lakefile.toml`.

`ThreePrimeGap.certificate` proves the integer certificate, including Mathlib's definition of `Nat.Weird` and `Nat.Deficient` on every proper divisor. Its additional hypotheses are positivity of the base, three primes with the successive coprimality conditions, three cutoffs at most the base, the formula for the excess and the strict gap inequalities. It does not assert that any primes meet the test, or that a suitable odd base exists. The proof reports only `propext`, `Classical.choice` and `Quot.sound` as axioms.
