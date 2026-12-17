# Primes in the Bernoulli denominator for the Erdős–Moser equation

The denominator bound and the gap up to the first admissible value above equality, directly from the power sum. The growth and spacing estimates remain written arguments.

[Denominator](Denominator.lean) · [Recorded output](checked.txt) · [Paper](../erdos-moser-denominator.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
