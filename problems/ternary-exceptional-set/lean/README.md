# An exceptional set for a ternary quadratic form over primes

The algebraic changes of variables, collision and local identities, and the two choices in Corollary 2. The prime estimates and exceptional set theorem are written proofs.

[ExceptionalSet](ExceptionalSet.lean) · [Recorded output](checked.txt) · [Paper](../ternary-exceptional-set.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
