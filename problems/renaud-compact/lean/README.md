# Extremal union-closed families need not be compact

Universal lower bounds on maximum frequency at sizes five and six in the respective conventions, both witnesses and the order-embedding obstruction. The asymptotic results are written proofs.

[Compact](Compact.lean) · [Recorded output](checked.txt) · [Paper](../renaud-compact.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
