# Small prime factors of cyclotomic values at primes in an arbitrary set

Lean checks a finite weighted second moment and absorption under explicit assumptions. It does not establish the analytic inputs or the threshold.

[Overlap](Overlap.lean) · [Recorded output](checked.txt) · [Paper](../cyclotomic-prime-factors.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
