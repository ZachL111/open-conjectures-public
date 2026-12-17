# Three prime pairs in the Erdős–Moser equation

The completion identity, common-divisor congruence, polynomial identity, invariance under shear and a three-minor identity. The number theoretic estimates are written proofs.

[ThreePairs](ThreePairs.lean) · [Recorded output](checked.txt) · [Paper](../erdos-moser-three-pairs.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
