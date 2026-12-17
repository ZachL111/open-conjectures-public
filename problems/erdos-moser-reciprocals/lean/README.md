# Reciprocal squares and primes missing from the Erdős–Moser exponent

The full bound m ≥ p² + 2p + 4 directly from the equation for positive m and k, p an odd prime and p−1 dividing k. The additional residue conditions, shift bounds and analytic estimates remain on paper.

[Denominator](Denominator.lean) · [Reciprocal](Reciprocal.lean) · [Endpoint](Endpoint.lean) · [Sharp](Sharp.lean) · [Recorded output](checked.txt) · [Paper](../erdos-moser-reciprocals.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
